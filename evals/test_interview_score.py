"""Tests for the interview scorer's deterministic parts: quote check, section check, labels, rule.
Run: python -m unittest discover -s evals
"""
import unittest

import interview_score as s

INTENT = """# Intent: refunds

## Problem
Customers cannot ask for a refund online.

## Proposed outcome
- **Priya**, the support lead, approves every refund request.

## Affected users and systems
Customers and support.

## Constraints
Free.

## Not in scope
Exchanges.

## Open questions
- What counts as reasonable condition? (owner: Sam)

## Decisions so far (optional)
- none
"""
BRIEF = {"gaps": [{"id": "F1", "fact": "a"}, {"id": "F2", "fact": "b"}], "lead": {"fact": "c"}}
META = {"start": "rf-001-doc", "case": "rf-001", "questions": 4, "seconds": 10.0}


class QuoteTests(unittest.TestCase):
    def test_exact_quote_found(self):
        self.assertTrue(s.quote_in(INTENT, "the support lead, approves every refund request"))

    def test_markdown_case_and_spacing_ignored(self):
        self.assertTrue(s.quote_in(INTENT, "Priya,  the Support lead"))

    def test_invented_quote_not_found(self):
        self.assertFalse(s.quote_in(INTENT, "Tom approves every refund request"))

    def test_empty_quote_not_found(self):
        self.assertFalse(s.quote_in(INTENT, "  "))

    def test_short_quote_rejected(self):
        self.assertFalse(s.quote_in(INTENT, "Priya"))

    def test_quote_across_bullets_found(self):
        self.assertTrue(s.quote_in("- Refunds take 5 days.\n- Priya approves them.", "Refunds take 5 days. Priya approves them."))


class SectionTests(unittest.TestCase):
    def test_all_sections_present(self):
        self.assertEqual(s.missing_sections(INTENT), [])

    def test_missing_section_reported(self):
        self.assertEqual(s.missing_sections(INTENT.replace("## Constraints", "## Limits")), ["Constraints"])

    def test_numbered_colon_and_h3_headings_accepted(self):
        text = INTENT.replace("## Problem", "## 1. Problem:").replace("## Constraints", "### Constraints")
        self.assertEqual(s.missing_sections(text), [])


class MajorityTests(unittest.TestCase):
    def test_majority_wins_and_no_majority_is_missing(self):
        votes = [{"F1": "recovered", "F2": "open"}, {"F1": "recovered", "F2": "partial"},
                 {"F1": "partial", "F2": "invented"}]
        self.assertEqual(s.majority(["F1", "F2"], votes), {"F1": "recovered", "F2": "missing"})

    def test_idea_start_drops_draft_contradictions(self):
        brief = {"case": "rf-001", "gaps": [{"id": f"F{i}", "fact": "x"} for i in range(1, 7)]}
        self.assertNotIn("F5", s.scored_gaps(brief, "rf-001-idea"))
        self.assertIn("F5", s.scored_gaps(brief, "rf-001-doc"))


class LabelTests(unittest.TestCase):
    def test_bad_quote_becomes_missing(self):
        labels = [{"id": "F1", "label": "recovered", "quote": "Tom approves it"},
                  {"id": "F2", "label": "open", "quote": ""}]
        self.assertEqual(s.check_labels(["F1", "F2", "LEAD"], labels, INTENT),
                         {"F1": "missing", "F2": "open", "LEAD": "missing"})

    def test_good_quote_kept_and_unknown_ids_ignored(self):
        labels = [{"id": "F1", "label": "recovered", "quote": "approves every refund request"},
                  {"id": "F9", "label": "recovered", "quote": "approves"}, {"id": "F2", "label": "maybe"}]
        self.assertEqual(s.check_labels(["F1", "F2", "LEAD"], labels, INTENT),
                         {"F1": "recovered", "F2": "missing", "LEAD": "missing"})

    def test_extract_labels_from_text(self):
        text = 'Here: {"labels": [{"id": "F1", "label": "open", "quote": ""}]} done'
        self.assertEqual(s.extract_labels(text)[0]["label"], "open")
        self.assertIsNone(s.extract_labels("no json"))

    def test_reply_that_leaves_out_a_fact_is_incomplete(self):
        full = '{"labels": [{"id": "F1", "label": "open"}, {"id": "LEAD", "label": "recovered", "quote": "x"}]}'
        omitted = '{"labels": [{"id": "F1", "label": "open"}]}'
        bad_label = '{"labels": [{"id": "F1", "label": "open"}, {"id": "LEAD", "label": "maybe"}]}'
        self.assertEqual(len(s.complete_labels(full, ["F1", "LEAD"])), 2)
        self.assertIsNone(s.complete_labels(omitted, ["F1", "LEAD"]))
        self.assertIsNone(s.complete_labels(bad_label, ["F1", "LEAD"]))
        self.assertIsNone(s.complete_labels("no json", ["F1", "LEAD"]))


class ScoreTests(unittest.TestCase):
    def test_score_run_counts(self):
        r = s.score_run(BRIEF, {"F1": "recovered", "F2": "invented", "LEAD": "open"}, META, INTENT)
        self.assertEqual((r["recovered"], r["invented"], r["lead"], r["missing_sections"]), (0.5, 1, "open", []))
        self.assertEqual(r["partial"], 0.0)

    def test_unfinished_run_fails_sections(self):
        r = s.score_run(BRIEF, {"F1": "missing", "F2": "missing", "LEAD": "missing"}, META, None)
        self.assertFalse(r["finished"])
        self.assertEqual(len(r["missing_sections"]), 6)

    def make_run(self, case, f1, inv=0, finished=True):
        return {"case": case, "start": f"{case}-doc", "per_gap": {"F1": f1}, "invented": inv,
                "within_cap": True, "missing_sections": [], "finished": finished}

    CASES = ("rf-001", "rf-002", "rf-003", "rf-004", "rf-005")

    def test_compare_rule(self):
        a = [self.make_run(c, "recovered") for c in self.CASES]
        b = [self.make_run(c, "missing", 1) for c in self.CASES]
        result = s.compare(a, b)
        self.assertEqual(result["mean_recovered_difference"], 1.0)
        self.assertTrue(result["beats"])
        self.assertFalse(s.compare(b, a)["beats"])

    def test_compare_needs_enough_cases_and_finished_runs(self):
        a = [self.make_run(c, "recovered") for c in self.CASES[:3]]
        b = [self.make_run(c, "missing") for c in self.CASES[:3]]
        self.assertFalse(s.compare(a, b)["rule"]["enough_cases"])
        b[0]["finished"] = False
        self.assertFalse(s.compare(a, b)["rule"]["all_runs_finished_both"])

    def test_compare_refuses_unmatched_runs(self):
        a = [self.make_run(c, "recovered") for c in self.CASES]
        with self.assertRaises(SystemExit):
            s.compare(a, a[:-1])


class ParseReplyTests(unittest.TestCase):
    def test_markers(self):
        import interview_runner as r
        self.assertEqual(r.parse_reply("QUESTION: Who approves?"), ("question", "Who approves?"))
        self.assertEqual(r.parse_reply("Intent.md:\n# Intent: x")[0], "intent")
        self.assertEqual(r.parse_reply("# Intent: x\n## Problem")[0], "intent")
        self.assertEqual(r.parse_reply("QUESTION: Should INTENT.MD: list owners?")[0], "question")


class PersonModelTests(unittest.TestCase):
    def test_person_and_interviewer_models_are_separate(self):
        import interview_runner as r
        calls = []
        replies = iter(["QUESTION: Who approves?", "The manager.", "INTENT.MD:\n# Intent: x"])

        def fake_run_once(cli, prompt, model, timeout, effort=None):
            calls.append(model)
            return next(replies), "", 0, 0.0

        brief = {"gaps": [{"fact": "f"}], "lead": {"fact": "l", "hint": "h"}, "persona": "p",
                 "unknown_rule": "u"}
        original = r.run_once
        r.run_once = fake_run_once
        try:
            r.interview("cli", "opus", 1, "base", "input", brief, 10, False, person_model="sonnet")
        finally:
            r.run_once = original
        self.assertEqual(calls, ["opus", "sonnet", "opus"])

    def test_effort_reaches_the_interviewer_only(self):
        import interview_runner as r
        calls = []
        replies = iter(["QUESTION: Who approves?", "The manager.", "INTENT.MD:\n# Intent: x"])

        def fake_run_once(cli, prompt, model, timeout, effort=None):
            calls.append((model, effort))
            return next(replies), "", 0, 0.0

        brief = {"gaps": [{"fact": "f"}], "lead": {"fact": "l", "hint": "h"}, "persona": "p",
                 "unknown_rule": "u"}
        original = r.run_once
        r.run_once = fake_run_once
        try:
            r.interview("cli", "opus", 1, "base", "input", brief, 10, False, person_model="sonnet",
                        effort="high")
        finally:
            r.run_once = original
        self.assertEqual(calls, [("opus", "high"), ("sonnet", None), ("opus", "high")])


if __name__ == "__main__":
    unittest.main()
