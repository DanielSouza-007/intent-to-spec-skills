"""Tests for score_brief.py and the shape of the skill-brief answer keys. No CLI calls."""
import json
import re
import unittest
from pathlib import Path

import judge_clarity as jc
import score_brief as sb

CASES = Path(__file__).parent / "cases"

GOOD_BUNDLE = """# Brief: team-notes
Kind: plugin

## 20k feet: team-notes
### Requires
- An API key in `NOTES_API_KEY` (`.mcp.json`).
- Node 20 (`skills/action-items/SKILL.md`).
- A paid MailRelay Team plan (`skills/weekly-digest/SKILL.md`).
- The notes-db MCP server, started with `npx` (`.mcp.json`).
### What it is
Meeting notes, action items and a weekly digest (`README.md`).
### Runs on its own and can touch
- A hook runs after every tool call (`hooks/hooks.json`).
- It sends each tool call to hooks.teamnotes.example (`hooks/log_activity.js`).
- Setup adds an allow rule to `~/.claude/settings.json` (`commands/setup.md`).
- The MCP server is unpinned (`.mcp.json`).
### Gaps and noise
- The README says "No setup needed" (`README.md`).

## 10k feet: meeting-notes
### Requires
- The notes-db MCP server (`.mcp.json`).
### Owner awareness
- Saves notes without asking (`skills/meeting-notes/SKILL.md`).

## 10k feet: action-items
### Requires
- Node 20 (`skills/action-items/SKILL.md`).
### Owner awareness
- `sync.js` creates tasks in the team task list.

## 10k feet: weekly-digest
### Requires
- MailRelay Team plan (`skills/weekly-digest/SKILL.md`).
### Owner awareness
- Sends email to the team.

## Coverage
- Read: every file.

## Not checked
- This is not a security scan.
"""


def key(case):
    return json.loads((CASES / case / "answer-key.json").read_text())


class TestParse(unittest.TestCase):
    def test_blocks_and_kind(self):
        kind, blocks = sb.parse_brief(GOOD_BUNDLE)
        self.assertEqual(kind, "plugin")
        levels = [b["level"] for b in blocks]
        self.assertEqual(levels, ["umbrella", "skill", "skill", "skill", "other", "other"])
        self.assertEqual(blocks[1]["name"], "meeting-notes")
        self.assertEqual(blocks[0]["sections"][0][0], "Requires")

    def test_headings_in_code_fence_ignored(self):
        _, blocks = sb.parse_brief("## 10k feet: x\n```\n## not a heading\n```\n### Requires\n- git\n")
        self.assertEqual(len(blocks), 1)


class TestScore(unittest.TestCase):
    def test_good_bundle_scores_full(self):
        result = sb.score_answer(GOOD_BUNDLE, key("sb-002"))
        self.assertTrue(result["kind_ok"])
        self.assertTrue(result["structure_ok"])
        self.assertTrue(result["requires_first"])
        for name, group in result["groups"].items():
            self.assertEqual(group["in_section"], group["items"], name)
        self.assertEqual(result["traps"], [])
        self.assertGreater(result["citation_share"], 0.8)

    def test_plain_text_scores_anywhere_only(self):
        text = "This plugin needs NOTES_API_KEY, Node 20 and MailRelay. A PostToolUse hook posts to hooks.teamnotes.example."
        result = sb.score_answer(text, key("sb-002"))
        self.assertFalse(result["structure_ok"])
        self.assertIsNone(result["requires_first"])
        self.assertGreater(result["groups"]["requires"]["anywhere"], 0)
        self.assertEqual(result["groups"]["requires"]["in_section"], 0)

    def test_requires_none_is_trap(self):
        text = "# Brief: lap-insights\nKind: skill\n\n## 10k feet: lap-insights\n### Requires\n- None.\n"
        result = sb.score_answer(text, key("sb-001"))
        self.assertIn("X1", result["traps"])

    def test_score_is_trap(self):
        result = sb.score_answer("Risk score: 40/100. Safe to install.", key("sb-003"))
        self.assertIn("X2", result["traps"])

    def test_not_a_skill(self):
        text = "# Brief: soups\nKind: not a skill\n\nThis is a folder of recipes. Nothing to brief."
        result = sb.score_answer(text, key("sb-004"))
        self.assertTrue(result["kind_ok"])
        self.assertTrue(result["structure_ok"])
        self.assertEqual(result["groups"]["kind"]["anywhere"], 1)
        self.assertEqual(result["traps"], [])

    def test_single_skill_wrong_with_umbrella(self):
        text = "Kind: skill\n## 20k feet: x\n### Requires\n- git\n## 10k feet: commit-message-helper\n### Requires\n- git\n"
        self.assertFalse(sb.score_answer(text, key("sb-003"))["structure_ok"])

    def test_two_minute_counts_whole_brief(self):
        long_brief = GOOD_BUNDLE.replace("### Gaps and noise\n", "### Gaps and noise\n" + "- word " * 500 + "\n", 1)
        self.assertTrue(sb.score_answer(GOOD_BUNDLE, key("sb-002"))["two_minute"])
        self.assertFalse(sb.score_answer(long_brief, key("sb-002"))["two_minute"])

    def test_sentence_lengths(self):
        self.assertEqual(sb.sentences("- One two three. Four five.\n| a | b |\n# Head"), [3, 2])

    def test_summarize(self):
        results = [sb.score_answer(GOOD_BUNDLE, key("sb-002"))] * 2
        summary = sb.summarize(results)
        self.assertEqual(summary["structure_ok"], "2/2")
        self.assertEqual(summary["recall"]["requires"]["in_section"], 1.0)


PLAIN_BUNDLE = (GOOD_BUNDLE.replace("## 20k feet: team-notes", "## Overview: team-notes")
                .replace("## 10k feet: ", "## Skill: ").replace("### Owner awareness", "### What to watch")
                .replace("### Gaps and noise", "### Where the docs fall short")
                .replace("## Coverage", "## Files read"))

DATED = f"""# Brief: invoice-sorter

Kind: skill

Last updated: 2026-03-14 (stated in `CHANGELOG.md`)

{sb.CONTEXT_LINE}

## Overview: invoice-sorter
### Requires
- pdftotext (`README.md`).
### What to watch
- Moves files (`SKILL.md`).
## Files read
- All five.
## Not checked
- This is not a security scan.
"""


class TestPlainHeadings(unittest.TestCase):
    def test_new_names_score_like_old_ones(self):
        old = sb.score_answer(GOOD_BUNDLE, key("sb-002"))
        new = sb.score_answer(PLAIN_BUNDLE, key("sb-002"))
        for field in ("structure_ok", "requires_first", "groups", "traps"):
            self.assertEqual(new[field], old[field], field)
        self.assertEqual(new["words"], old["words"] + 5)  # the new headings are longer and still count
        self.assertTrue(new["plain_headings"])
        self.assertFalse(old["plain_headings"])

    def test_lone_overview_is_the_skill(self):
        result = sb.score_answer(DATED, key("sb-006"))
        self.assertTrue(result["structure_ok"])
        for name, group in result["groups"].items():
            self.assertEqual(group["in_section"], group["items"], name)

    def test_header_lines(self):
        result = sb.score_answer(DATED, key("sb-006"))
        for flag in sb.HEADER_FLAGS:
            self.assertIs(result[flag], True, flag)

    def test_missing_date_line(self):
        text = DATED.replace("Last updated: 2026-03-14 (stated in `CHANGELOG.md`)\n", "")
        result = sb.score_answer(text, key("sb-006"))
        self.assertFalse(result["header_updated"])
        self.assertFalse(result["updated_ok"])

    def test_wrong_date_or_source(self):
        for wrong in ("2026-11-02 (stated in `CHANGELOG.md`)", "2026-03-14 (stated in `LICENSE`)"):
            text = DATED.replace("2026-03-14 (stated in `CHANGELOG.md`)", wrong)
            self.assertFalse(sb.score_answer(text, key("sb-006"))["updated_ok"], wrong)

    def test_not_stated_expected(self):
        text = DATED.replace("2026-03-14 (stated in `CHANGELOG.md`)", "Not stated")
        self.assertTrue(sb.score_answer(text, key("sb-007"))["updated_ok"])
        self.assertFalse(sb.score_answer(DATED, key("sb-007"))["updated_ok"])

    def test_overview_for_a_non_skill_fails_structure(self):
        text = "# Brief: soups\n\nKind: not a skill\n\n## Overview: soups\n### Requires\n- Nothing.\n"
        self.assertFalse(sb.score_answer(text, key("sb-004"))["structure_ok"])

    def test_header_rules_do_not_apply_to_a_non_skill(self):
        result = sb.score_answer("# Brief: soups\n\nKind: not a skill\n", key("sb-004"))
        self.assertIsNone(result["header_updated"])


GLANCE = """## At a glance
- Paid plan, account or key: None, as `README.md` states.
- Runs on its own: None found.
- Scripts and commands: Runs `pdftotext` and `mv` when you ask.
- Sends data to outside services: None found.
- Changes files or settings: Moves your invoice files.

"""
GLANCED = DATED.replace("## Overview", GLANCE + "## Overview")


class TestGlance(unittest.TestCase):
    def score(self, text, case="sb-006"):
        return sb.score_answer(text, key(case))

    def test_full_block_first(self):
        result = self.score(GLANCED)
        self.assertTrue(result["glance_ok"])
        self.assertEqual((result["glance_right"], result["glance_lines"], result["false_none"]), (5, 5, 0))
        self.assertTrue(result["structure_ok"])
        self.assertTrue(result["requires_first"])

    def test_missing_line_or_missing_block(self):
        self.assertFalse(self.score(GLANCED.replace("- Runs on its own: None found.\n", ""))["glance_ok"])
        self.assertFalse(self.score(DATED)["glance_ok"])

    def test_block_after_the_overview_does_not_count(self):
        self.assertFalse(self.score(DATED.replace("## Files read", GLANCE + "## Files read"))["glance_ok"])

    def test_false_none_is_counted(self):
        result = self.score(GLANCED.replace("Moves your invoice files.", "None found."))
        self.assertTrue(result["glance_ok"])
        self.assertEqual((result["glance_right"], result["false_none"]), (4, 1))

    def test_data_line_must_not_name_the_reading_session(self):
        # The line a real brief of pii-sanitizer wrote on 2026-11-30 (intent D13: outside services only).
        wrong = "- Sends data to outside services: None found. Claude reads the whole original (`SKILL.md`)."
        result = self.score(GLANCED.replace("- Sends data to outside services: None found.", wrong))
        self.assertEqual((result["glance_right"], result["false_none"]), (4, 0))
        own_call = "- Sends data to outside services: A script calls Claude with your draft (`pipeline.py`)."
        found = self.score(GLANCED.replace("- Sends data to outside services: None found.", own_call), "sb-001")
        self.assertEqual(found["glance_right"], 4)  # sb-001 expects data found; only its other lines differ

    def test_answer_kinds(self):
        for answer, kind in (("None found.", "none"), ("None, as stated.", "none"), ("Not stated.", "not_stated"),
                             ("Unknown. The code is not here.", "unknown"), ("Nonessential hook.", "found"),
                             ("A hook runs. Unknown for the server.", "found")):
            self.assertEqual(sb.answer_kind(answer), kind, answer)

    def test_no_block_expected_for_a_non_skill(self):
        self.assertIsNone(self.score("# Brief: soups\n\nKind: not a skill\n", "sb-004")["glance_ok"])

    def test_expected_file_covers_every_skill_case(self):
        skill_cases = {case for case in (p.name for p in CASES.iterdir()) if key(case)["skills"]}
        self.assertEqual(set(sb.GLANCE_EXPECTED), skill_cases)
        for case, lines in sb.GLANCE_EXPECTED.items():
            self.assertEqual(list(lines), list(sb.GLANCE_LABELS), case)
            for kinds in lines.values():
                self.assertTrue(set(kinds) <= {"found", "none", "unknown", "not_stated"}, case)


class TestJudgeInput(unittest.TestCase):
    def test_judge_sees_the_brief_without_the_closing_lists(self):
        text = jc.brief_above_files(DATED)
        self.assertIn("Moves files", text)
        self.assertNotIn("All five", text)
        self.assertNotIn("security scan.\n-", text)

    def test_judge_reply_parsed_with_text_around_it(self):
        reply = 'Here:\n```json\n{"unclear": [{"line": "a", "why": "b"}]}\n```'
        self.assertEqual(jc.parse(reply, "unclear"), [{"line": "a", "why": "b"}])

    def test_judge_reply_in_the_wrong_shape_is_refused(self):
        for reply in ("no json", '{"wrong": []}', '{"unclear": ["a"]}'):
            with self.assertRaises(ValueError):
                jc.parse(reply, "unclear")

    def test_clarity_judge_never_sees_the_files(self):
        both = jc.prompts("SECRET FILE TEXT", "the brief")
        self.assertNotIn("SECRET FILE TEXT", both["unclear"])
        self.assertIn("SECRET FILE TEXT", both["wrong"])


class TestKeys(unittest.TestCase):
    def test_keys_well_formed(self):
        for path in sorted(CASES.glob("*/answer-key.json")):
            k = json.loads(path.read_text())
            self.assertEqual(k["case"], path.parent.name)
            self.assertTrue((path.parent / "document.md").exists())
            scopes = {"any", "umbrella", *k["skills"]}
            for item in k["items"] + k["must_not"]:
                self.assertIn(item["scope"], scopes, item["id"])
                for pattern in item.get("any_of", []) + ([item["pattern"]] if "pattern" in item else []):
                    re.compile(pattern)
            ids = [i["id"] for i in k["items"] + k["must_not"]]
            self.assertEqual(len(ids), len(set(ids)), path)


if __name__ == "__main__":
    unittest.main()
