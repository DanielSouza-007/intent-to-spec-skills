"""Check the shape of the detector's replies (#152, plan P4).

Usage: python evals/reply_format.py <raw dir> --mode plain|json|both
Reads every *.txt reply in the folder. Exit code 1 if any reply fails.
"""
import argparse
import json
import re
import sys
from pathlib import Path

from score import SCOPE_LINES, extract_object

MAX_FLAGS = 6
# Longest first, so "ready with questions" is not read as "ready".
VERDICTS = ["ready with questions", "not a requirement", "not ready", "ready"]


def verdict_of(text):
    """The verdict that opens the first line, ignoring markdown marks and a label."""
    for line in text.splitlines():
        clean = re.sub(r"[#*`>]", "", line).strip().lower().replace("_", " ")
        clean = re.sub(r"^(summary|verdict)\b\s*:?\s*", "", clean)
        if clean:
            return next((v for v in VERDICTS if re.match(rf"{v}\b", clean)), None)
    return None


def flag_items(text):
    """Numbered items that come before the "checked" section, each with its following lines."""
    items = []
    for line in text.splitlines():
        clean = re.sub(r"[#*`>_]", "", line).strip().lower()
        if re.match(r"(what (was|i) )?(not )?checked\b", clean):
            break
        if re.match(r"\s*(?:\*\*)?\d+[.)]", line):
            items.append(line)
        elif items:
            items[-1] += "\n" + line
    return items


def check_text(text):
    problems = []
    if verdict_of(text) is None:
        problems.append("verdict is not first")
    if len(flag_items(text)) > MAX_FLAGS:
        problems.append(f"more than {MAX_FLAGS} numbered flags")
    missing = [line for line in SCOPE_LINES if line not in text]
    if missing:
        problems.append(f"{len(missing)} fixed 'not checked' lines missing")
    return problems


def check_plain(reply):
    if extract_object(reply) is not None:
        return ["reply holds JSON"]
    return check_text(reply)


def check_json(reply):
    try:
        obj = json.loads(reply.strip())
    except ValueError:
        return ["reply is not one JSON object"]
    if not isinstance(obj, dict) or not isinstance(obj.get("flags"), list):
        return ["JSON has no flags list"]
    return []


def check_both(reply):
    obj = extract_object(reply)
    if obj is None:
        return ["no JSON object"]
    # The text is everything before the brace that opens the object.
    start = next(i for i, c in enumerate(reply)
                 if c == "{" and extract_object(reply[i:]) == obj)
    text = re.sub(r"```(json)?\s*$", "", reply[:start].rstrip()).rstrip()
    if not text:
        return ["no text before the JSON"]
    problems = check_text(text)
    said = verdict_of(text)
    if said and said != str(obj.get("verdict", "")).replace("_", " "):
        problems.append("verdict differs between text and JSON")
    items = flag_items(text)
    anchors = [str(f.get("anchor", "")) for f in obj["flags"] if isinstance(f, dict)]
    if len(items) != len(anchors):
        problems.append(f"{len(items)} flags in text, {len(anchors)} in JSON")
    elif not all(re.search(rf"(?<!\w){re.escape(a)}(?!\w)", item) for a, item in zip(anchors, items)):
        problems.append("anchors or their order differ")
    return problems


CHECKS = {"plain": check_plain, "json": check_json, "both": check_both}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder")
    parser.add_argument("--mode", required=True, choices=sorted(CHECKS))
    args = parser.parse_args()
    replies = sorted(Path(args.folder).glob("*.txt"))
    if not replies:
        raise SystemExit(f"No replies in {args.folder}")
    passed = 0
    for path in replies:
        reply = path.read_text(encoding="utf-8")
        problems = CHECKS[args.mode](reply) if reply.strip() else ["empty reply"]
        passed += not problems
        print(f"{path.name}: {'pass' if not problems else 'FAIL: ' + '; '.join(problems)}")
    print(f"{args.mode}: {passed} of {len(replies)} pass")
    sys.exit(0 if passed == len(replies) else 1)


if __name__ == "__main__":
    main()
