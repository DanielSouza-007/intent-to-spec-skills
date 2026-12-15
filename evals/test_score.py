"""Hand-checked tests for the scorer. Expected numbers were worked out by hand from the rf-001 key.
Run: python -m unittest discover -s evals
"""
import json
import unittest
from pathlib import Path

import score

KEY = json.loads((Path(__file__).parent / "cases" / "rf-001" / "answer-key.json").read_text(encoding="utf-8"))


def flag(anchor, ftype):
    return {"anchor": anchor, "type": ftype, "question": "?"}


PERFECT = [
    flag("P4", "ambiguous_term"),
    flag("P3", "missing_actor"),
    flag("P4", "undefined_edge_case"),
    flag("P5", "untestable_criterion"),
    flag("P6", "contradiction"),
    flag("DOC", "missing_success_measure"),
]


class ScoreRunTests(unittest.TestCase):
    def test_perfect_output(self):
        r = score.score_run(KEY, PERFECT)
        self.assertEqual(r["recall"], 1.0)
        self.assertEqual(r["precision"], 1.0)
        self.assertEqual(r["found"], ["F1", "F2", "F3", "F4", "F5", "F6"])

    def test_empty_output(self):
        r = score.score_run(KEY, [])
        self.assertEqual(r["recall"], 0.0)
        self.assertIsNone(r["precision"])

    def test_mixed_output(self):
        flags = [
            flag("P3", "missing_actor"),         # hit F2
            flag("P4", "ambiguous_term"),        # hit F1
            flag("P4", "ambiguous_term"),        # duplicate of F1
            flag("P7", "hidden_assumption"),     # unmatched, on the clean trap
            flag("P2", "contradiction"),         # hit F5 (P2 is an accepted anchor)
            flag("P5", "missing_actor"),         # unmatched: wrong type
            flag("DOC", "legal_compliance"),     # out of scope
            {"anchor": "P3"},                    # malformed
        ]
        r = score.score_run(KEY, flags)
        self.assertEqual(r["found"], ["F1", "F2", "F5"])
        self.assertEqual(r["counts"], {"hit": 3, "duplicate": 1, "out_of_scope": 1, "unmatched": 2, "trap_hits": 1})
        self.assertEqual(r["malformed"], 1)
        self.assertEqual(r["flags_used"], 7)
        self.assertEqual(r["recall"], 0.5)
        self.assertEqual(r["precision"], 0.5)  # 3 hits over 6 scored flags
        self.assertEqual(r["recall_by_severity"], {"high": 1.0, "medium": 1 / 4})

    def test_cap_drops_extra_flags(self):
        junk = [flag("P1", "hidden_assumption")] * 10
        r = score.score_run(KEY, junk + PERFECT)
        self.assertEqual(r["flags_used"], 10)
        self.assertEqual(r["over_cap"], 6)
        self.assertEqual(r["recall"], 0.0)

    def test_wrong_anchor_is_a_miss(self):
        r = score.score_run(KEY, [flag("P1", "missing_actor")])
        self.assertEqual(r["recall"], 0.0)
        self.assertEqual(r["counts"]["unmatched"], 1)


CONTROL = json.loads((Path(__file__).parent / "cases" / "rf-000" / "answer-key.json").read_text(encoding="utf-8"))


class LenientAndBudgetTests(unittest.TestCase):
    def test_location_fallback(self):
        flags = [flag("P3", "untestable_criterion")]  # right paragraph, wrong type for F2
        self.assertEqual(score.score_run(KEY, flags)["recall"], 0.0)
        r = score.score_run(KEY, flags, lenient=True)
        self.assertEqual(r["found"], ["F2"])
        self.assertAlmostEqual(r["recall"], 1 / 6)

    def test_strict_match_is_preferred_over_location(self):
        # Two flaws sit at P4: F1 (ambiguous_term) and F3 (undefined_edge_case, hidden_assumption).
        flags = [flag("P4", "undefined_edge_case"), flag("P4", "hidden_assumption")]
        strict = score.score_run(KEY, flags)
        self.assertEqual(strict["found"], ["F3"])
        self.assertEqual(strict["counts"]["duplicate"], 1)
        lenient = score.score_run(KEY, flags, lenient=True)
        self.assertEqual(lenient["found"], ["F1", "F3"])  # first flag takes F3 strictly, second falls back to F1

    def test_doc_anchor_never_falls_back_to_location(self):
        flags = [flag("DOC", "untestable_criterion")]  # no DOC-anchored flaw in rf-001 accepts this type
        self.assertEqual(score.score_run(KEY, flags, lenient=True)["recall"], 0.0)

    def test_budget_of_six(self):
        junk = [flag("P8", "hidden_assumption")] * 6  # P8 anchors no flaw in rf-001
        r = score.score_run(KEY, junk + PERFECT, cap=6, lenient=True)
        self.assertEqual(r["flags_used"], 6)
        self.assertEqual(r["over_cap"], 6)
        self.assertEqual(r["recall"], 0.0)

    def test_lenient_changes_nothing_when_strict_matches(self):
        self.assertEqual(score.score_run(KEY, PERFECT), score.score_run(KEY, PERFECT, lenient=True))


class CoverageTests(unittest.TestCase):
    def test_coverage_statement_detected(self):
        good = json.dumps({"verdict": "gaps_found", "checked": ["a"], "not_checked": ["b"], "flags": []})
        self.assertTrue(score.score_text(KEY, good)["coverage_ok"])

    def test_missing_pieces_fail_the_check(self):
        for obj in ({"flags": []},
                    {"verdict": "gaps_found", "checked": ["a"], "not_checked": [], "flags": []},
                    {"verdict": "maybe", "checked": ["a"], "not_checked": ["b"], "flags": []}):
            self.assertFalse(score.score_text(KEY, json.dumps(obj))["coverage_ok"])


def v1_output(verdict, severities, not_checked=None):
    flags = [{"anchor": "P2", "type": "ambiguous_term", "severity": s, "question": "?"} for s in severities]
    return json.dumps({"verdict": verdict, "summary": "x", "checked": ["a"],
                       "not_checked": score.SCOPE_LINES if not_checked is None else not_checked, "flags": flags})


class V1VerdictTests(unittest.TestCase):
    def test_v1_verdicts_count_as_coverage(self):
        for v in ("not_ready", "ready_with_questions", "ready", "not_a_requirement"):
            self.assertTrue(score.score_text(KEY, v1_output(v, []))["coverage_ok"])

    def test_verdict_follows_the_rule(self):
        cases = [("not_ready", ["high", "low"], True), ("ready", ["high"], False),
                 ("ready_with_questions", ["medium", "low"], True), ("ready_with_questions", ["high"], False),
                 ("ready", ["low"], True), ("ready", [], True), ("not_ready", ["medium"], False),
                 ("not_a_requirement", [], True), ("not_a_requirement", ["low"], False)]
        for verdict, sevs, ok in cases:
            self.assertEqual(score.score_text(KEY, v1_output(verdict, sevs))["verdict_ok"], ok, (verdict, sevs))

    def test_v0_verdict_has_no_rule(self):
        self.assertIsNone(score.score_text(KEY, v1_output("gaps_found", ["high"]))["verdict_ok"])

    def test_scope_lines(self):
        loose = [s.upper() + " " for s in score.SCOPE_LINES] + ["other"]
        self.assertTrue(score.score_text(KEY, v1_output("ready", [], loose))["scope_ok"])
        self.assertFalse(score.score_text(KEY, v1_output("ready", [], score.SCOPE_LINES[:2]))["scope_ok"])


class ControlTests(unittest.TestCase):
    def test_every_flag_is_a_false_alarm(self):
        runs = [score.score_run(CONTROL, [flag("P2", "ambiguous_term"), flag("DOC", "missing_actor")]),
                score.score_run(CONTROL, [])]
        self.assertEqual(runs[0]["counts"]["unmatched"], 2)
        self.assertIsNone(runs[0]["recall"])
        agg = score.aggregate(CONTROL, runs)
        self.assertIsNone(agg["recall"])
        self.assertEqual(agg["flags_per_run_mean"], 1.0)


class AggregateTests(unittest.TestCase):
    def test_three_runs(self):
        runs = [
            score.score_run(KEY, PERFECT),
            score.score_run(KEY, []),
            score.score_run(KEY, PERFECT[:3]),
        ]
        agg = score.aggregate(KEY, runs)
        self.assertAlmostEqual(agg["recall"], 0.5)
        self.assertAlmostEqual(agg["per_flaw_find_rate"]["F1"], 2 / 3)
        self.assertAlmostEqual(agg["per_flaw_find_rate"]["F6"], 1 / 3)


class ExtractTests(unittest.TestCase):
    def test_flags_inside_prose_and_fence(self):
        text = 'Here you go:\n```json\n{"flags": [{"anchor": "P3", "type": "missing_actor", "question": "Who?"}]}\n```\nDone.'
        self.assertEqual(len(score.extract_flags(text)), 1)

    def test_no_flags_object(self):
        self.assertIsNone(score.extract_flags("I found nothing to report."))
        self.assertIsNone(score.extract_flags('{"other": 1}'))

    def test_unparseable_counts_as_failure(self):
        r = score.score_text(KEY, "no json here")
        self.assertTrue(r["parse_failed"])
        self.assertEqual(r["recall"], 0.0)


if __name__ == "__main__":
    unittest.main()
