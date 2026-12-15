import json
import unittest

from reply_format import check_both, check_json, check_plain
from score import SCOPE_LINES

TEXT = "\n".join([
    "**Not ready:** P2 and P6 disagree.",
    "",
    "1. P2 (high): Which refund window applies?",
    "2. P3 (medium): Who processes requests?",
    "",
    "Checked:",
    "- Contradictions",
    "Not checked:",
] + [f"- {line}" for line in SCOPE_LINES])

OBJ = json.dumps({"verdict": "not_ready", "flags": [{"anchor": "P2"}, {"anchor": "P3"}]})


class ReplyFormatTests(unittest.TestCase):
    def test_good_replies_pass(self):
        self.assertEqual(check_plain(TEXT), [])
        self.assertEqual(check_json(OBJ + "\n"), [])
        self.assertEqual(check_both(f"{TEXT}\n\n```json\n{OBJ}\n```\n"), [])

    def test_plain_rejects_json(self):
        self.assertEqual(check_plain(OBJ), ["reply holds JSON"])

    def test_plain_needs_verdict_first_and_scope_lines(self):
        problems = check_plain("Here are the gaps.\n1. P2: why?")
        self.assertIn("verdict is not first", problems)
        self.assertIn("3 fixed 'not checked' lines missing", problems)

    def test_plain_flag_cap(self):
        flags = "\n".join(f"{n}. P{n} (low): why?" for n in range(1, 8))
        text = TEXT.replace("1. P2 (high)", flags + "\n1. P2 (high)")
        self.assertIn("more than 6 numbered flags", check_plain(text))

    def test_json_rejects_surrounding_text(self):
        self.assertEqual(check_json("Sure.\n" + OBJ), ["reply is not one JSON object"])

    def test_both_catches_different_order_and_verdict(self):
        other = json.dumps({"verdict": "ready", "flags": [{"anchor": "P3"}, {"anchor": "P2"}]})
        problems = check_both(f"{TEXT}\n{other}")
        self.assertIn("verdict differs between text and JSON", problems)
        self.assertIn("anchors or their order differ", problems)

    def test_both_needs_text_first(self):
        self.assertEqual(check_both(f"{OBJ}\n{TEXT}"), ["no text before the JSON"])


if __name__ == "__main__":
    unittest.main()
