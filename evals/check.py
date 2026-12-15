"""Run every offline check: case validation, scorer tests and hook tests.

Usage: python evals/check.py
Exit code 1 if any check fails. Needs no network and no Claude CLI.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECKS = [
    ("case validation", [sys.executable, "evals/validate_cases.py"]),
    ("scorer tests", [sys.executable, "-m", "unittest", "discover", "-s", "evals"]),
    ("skill-brief tests", [sys.executable, "-m", "unittest", "discover", "-s", "evals/skill-brief"]),
    ("hook tests", [sys.executable, "-m", "unittest", "discover", "-s", ".claude/hooks"]),
]


def main():
    failed = []
    for name, cmd in CHECKS:
        result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        status = "ok" if result.returncode == 0 else "FAIL"
        print(f"{status:4}  {name}")
        if result.returncode != 0:
            failed.append(name)
            print(result.stdout + result.stderr)
    print("all checks passed" if not failed else f"{len(failed)} check(s) failed: {', '.join(failed)}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
