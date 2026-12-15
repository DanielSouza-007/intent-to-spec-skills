"""Tests for the answer-key hook.
Run: python -m unittest discover -s .claude/hooks
"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

import protect_answer_keys as hook

ROOT = Path(__file__).resolve().parents[2]
KEY = str(ROOT / "evals" / "cases" / "rf-001" / "answer-key.json")
NEW_KEY = str(ROOT / "evals" / "cases" / "rf-999" / "answer-key.json")


def call(tool, **args):
    return {"tool_name": tool, "tool_input": args, "cwd": str(ROOT)}


class FileToolTests(unittest.TestCase):
    def test_edit_existing_key_blocked(self):
        self.assertTrue(hook.should_block(call("Edit", file_path=KEY)))

    def test_write_existing_key_blocked(self):
        self.assertTrue(hook.should_block(call("Write", file_path=KEY)))

    def test_relative_windows_path_blocked(self):
        self.assertTrue(hook.should_block(call("Edit", file_path="evals\\cases\\rf-001\\answer-key.json")))

    def test_write_new_key_allowed(self):
        self.assertFalse(hook.should_block(call("Write", file_path=NEW_KEY)))

    def test_edit_existing_brief_blocked(self):
        self.assertTrue(hook.should_block(call("Edit", file_path=str(ROOT / "evals/interviews/rf-001/brief.json"))))

    def test_write_new_brief_allowed(self):
        self.assertFalse(hook.should_block(call("Write", file_path=str(ROOT / "evals/interviews/rf-999/brief.json"))))

    def test_document_allowed(self):
        self.assertFalse(hook.should_block(call("Edit", file_path=str(ROOT / "evals/cases/rf-001/document.md"))))


class ShellToolTests(unittest.TestCase):
    def test_writes_blocked(self):
        for cmd in [
            "sed -i 's/high/low/' evals/cases/rf-001/answer-key.json",
            "echo {} > evals/cases/rf-001/answer-key.json",
            "rm evals/cases/rf-001/answer-key.json",
            "git checkout -- evals/cases/rf-001/answer-key.json",
            "Set-Content evals\\cases\\rf-001\\answer-key.json '{}'",
            "python -c \"open('evals/cases/rf-001/answer-key.json','w')\"",
            "sed -i 's/a/b/' evals/interviews/rf-001/brief.json",
            "sed -Ei 's/a/b/' evals/interviews/rf-001/brief.json",
            "perl -pi -e 's/a/b/' evals/cases/rf-001/answer-key.json",
            "del evals\\cases\\rf-001\\answer-key.json",
            "git stash push evals/cases/rf-001/answer-key.json",
            "[IO.File]::WriteAllText('evals/cases/rf-001/answer-key.json', '{}')",
            "python -c \"import os;open(os.path.join('evals','cases','rf-001','answer-key.json'), 'w')\"",
        ]:
            with self.subTest(cmd=cmd):
                self.assertTrue(hook.should_block(call("Bash", command=cmd)))

    def test_reads_allowed(self):
        for cmd in [
            "cat evals/cases/rf-001/answer-key.json",
            "cat evals/cases/rf-001/answer-key.json 2>&1",
            "git diff evals/cases/rf-001/answer-key.json",
            "python evals/validate_cases.py > out.txt",
            "python -c \"import json;json.load(open('evals/cases/rf-001/answer-key.json'))\"",
            "python -c \"open('evals/interviews/rf-001/brief.json', 'r')\"",
        ]:
            with self.subTest(cmd=cmd):
                self.assertFalse(hook.should_block(call("Bash", command=cmd)))


class ExitCodeTests(unittest.TestCase):
    def run_hook(self, payload):
        return subprocess.run(
            [sys.executable, str(Path(hook.__file__))],
            input=json.dumps(payload), capture_output=True, text=True,
        )

    def test_block_exits_2_with_message(self):
        r = self.run_hook(call("Edit", file_path=KEY))
        self.assertEqual(r.returncode, 2)
        self.assertIn("frozen", r.stderr)

    def test_allow_exits_0(self):
        self.assertEqual(self.run_hook(call("Edit", file_path="README.md")).returncode, 0)


if __name__ == "__main__":
    unittest.main()
