"""Tests for the v1 additions to the report: role summaries and the flag comparison on shared cases.
Run: python -m unittest discover -s evals
"""
import json
import unittest

import report
import score
from test_score import KEY, v1_output

OFF_TOPIC = {"case": "x-off", "role": "off_topic", "authorship": "ai-drafted", "flaws": [], "clean_traps": []}
FALSE = {"case": "x-false", "role": "complete_false", "authorship": "ai-drafted", "flaws": [], "clean_traps": []}


def case(key, texts):
    runs = [score.score_text(key, t) for t in texts]
    return {"key": key, "runs": runs, "agg": score.aggregate(key, runs)}


def with_anchor(text, anchors):
    obj = json.loads(text)
    for f, a in zip(obj["flags"], anchors):
        f["anchor"] = a
    return json.dumps(obj)


class RoleTests(unittest.TestCase):
    def test_off_topic_and_complete_false_summaries(self):
        data = {
            "rf-001": case(KEY, [v1_output("not_ready", ["high"])]),
            "x-off": case(OFF_TOPIC, [v1_output("not_a_requirement", []), v1_output("not_ready", ["high"])]),
            "x-false": case(FALSE, [with_anchor(v1_output("not_ready", ["high", "high"]), ["P3", "P4"]),
                                    with_anchor(v1_output("not_ready", ["high"]), ["P3"])]),
        }
        s = report.summarize(data)
        self.assertEqual(s["off_topic_not_a_requirement"], "1 of 2")
        self.assertEqual(s["complete_false_runs_with_high_outside_p3"], "1 of 2")
        self.assertEqual(s["complete_false_runs_with_high_on_p3"], "2 of 2")
        self.assertEqual(s["runs_verdict_not_by_rule"], 0)
        self.assertEqual(s["runs_without_scope_lines"], 0)

    def test_flag_comparison_uses_shared_cases_only(self):
        a = {"rf-001": case(KEY, [v1_output("not_ready", ["high"] * 6)]),
             "x-off": case(OFF_TOPIC, [v1_output("not_a_requirement", [])])}
        b = {"rf-001": case(KEY, [v1_output("not_ready", ["high"] * 6)])}
        self.assertEqual(report.compare(a, b)["flags_per_run"], [6.0, 6.0])


if __name__ == "__main__":
    unittest.main()
