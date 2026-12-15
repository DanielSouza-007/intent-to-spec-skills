import json
import tempfile
import unittest
from pathlib import Path

from trigger_test import install, skill_calls


class InstallTest(unittest.TestCase):
    def make_skill(self, root, name):
        folder = Path(root) / "src" / name
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text(f"---\nname: {name}\n---\n", encoding="utf-8")
        return folder

    def test_installs_every_skill(self):
        with tempfile.TemporaryDirectory() as root:
            skills = [self.make_skill(root, "a"), self.make_skill(root, "b")]
            target = Path(root) / "project"
            self.assertEqual(install(target, skills), ["a", "b"])
            for name in ("a", "b"):
                self.assertTrue((target / ".claude" / "skills" / name / "SKILL.md").exists())

    def test_refuses_duplicate_names(self):
        with tempfile.TemporaryDirectory() as root:
            skill = self.make_skill(root, "a")
            with self.assertRaises(SystemExit):
                install(Path(root) / "project", [skill, skill])


def event(*blocks):
    return json.dumps({"type": "assistant", "message": {"content": list(blocks)}})


class SkillCallsTest(unittest.TestCase):
    def test_finds_skill_call(self):
        text = "\n".join([
            json.dumps({"type": "system", "subtype": "init"}),
            event({"type": "tool_use", "name": "Skill", "input": {"skill": "missing-info-detector"}}),
        ])
        self.assertEqual(skill_calls(text), ["missing-info-detector"])

    def test_ignores_other_tools_text_and_bad_lines(self):
        text = "\n".join([
            "not json",
            event({"type": "text", "text": "Skill missing-info-detector"}),
            event({"type": "tool_use", "name": "Read", "input": {"skill": "missing-info-detector"}}),
        ])
        self.assertEqual(skill_calls(text), [])


if __name__ == "__main__":
    unittest.main()
