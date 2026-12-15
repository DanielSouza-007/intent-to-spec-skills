"""Check every case folder for consistency: anchors exist, types and severities are valid.

Usage: python evals/validate_cases.py
Exit code 1 if any problem is found.
"""
import json
import re
import sys
from pathlib import Path

TYPES = {
    "missing_actor", "undefined_edge_case", "ambiguous_term", "untestable_criterion",
    "missing_success_measure", "contradiction", "hidden_assumption",
}
SEVERITIES = {"high", "medium", "low"}
CASES = Path(__file__).parent / "cases"


def check_case(folder):
    problems = []
    doc = (folder / "document.md").read_text(encoding="utf-8")
    key = json.loads((folder / "answer-key.json").read_text(encoding="utf-8"))
    paragraphs = set(re.findall(r"\*\*(P\d+)\.", doc))
    valid_anchors = paragraphs | {"DOC"}
    ids = [f["id"] for f in key["flaws"]]
    if len(ids) != len(set(ids)):
        problems.append("duplicate flaw IDs")
    for f in key["flaws"]:
        for a in f["anchors"]:
            if a not in valid_anchors:
                problems.append(f"{f['id']}: anchor {a} not in document")
        for t in f["types"]:
            if t not in TYPES:
                problems.append(f"{f['id']}: unknown type {t}")
        if f["severity"] not in SEVERITIES:
            problems.append(f"{f['id']}: bad severity {f['severity']}")
    for trap in key.get("clean_traps", []):
        if trap not in paragraphs:
            problems.append(f"clean trap {trap} not in document")
    if key["role"] in ("control", "off_topic", "complete_false") and key["flaws"]:
        problems.append(f"{key['role']} case has planted flaws")
    return problems, len(key["flaws"])


def main():
    bad = False
    total = 0
    for folder in sorted(p for p in CASES.iterdir() if p.is_dir()):
        problems, n = check_case(folder)
        total += n
        status = "ok" if not problems else "PROBLEMS"
        print(f"{folder.name}: {n} flaws, {status}")
        for p in problems:
            print(f"  - {p}")
            bad = True
    print(f"total planted flaws: {total}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
