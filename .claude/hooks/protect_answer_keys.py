"""PreToolUse hook: block Claude from changing an existing answer key or interview brief.

Keys and briefs are written before the first run and are not changed to improve a score
(evals/README.md). Writing the key or brief for a new case is allowed. Shell commands are checked by pattern, so a
determined workaround can still slip through. That limit is known and accepted.
Exit code 2 blocks the tool call and shows the message to Claude.
"""
import json
import re
import sys
from pathlib import Path

KEY_PATH = re.compile(
    r"(^|/)evals/(cases/[^/]+/answer-key|interviews/[^/]+/brief)\.json$", re.IGNORECASE
)
KEY_NAMES = ("answer-key.json", "brief.json")
FILE_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}
SHELL_TOOLS = {"Bash", "PowerShell"}
SHELL_WRITE = re.compile(
    r"(?<![\d&=<-])>>?(?!&)"  # redirect into a file, but not 2>&1 or ->
    r"|\b(sed|perl)\s+(-\S+\s+)*-\w*i|\bsed\s.*--in-place"
    r"|\b(mv|cp|rm|del|erase|tee|truncate|dd)\b"
    r"|\bgit\s+(checkout|restore|mv|rm|apply|stash|reset)\b"
    r"|\b(Set-Content|Add-Content|Out-File|Remove-Item|Move-Item|Copy-Item|Rename-Item|Clear-Content|New-Item)\b"
    r"|WriteAll(Text|Bytes|Lines)"
    r"|write_text|write_bytes|\.write\(|open\(.*['\"][wax]\+?b?['\"]",  # open() for writing only
    re.IGNORECASE,
)
MESSAGE = (
    "Blocked: answer keys (evals/cases/*/answer-key.json) and interview briefs "
    "(evals/interviews/*/brief.json) are frozen once written. "
    "They are not changed to improve a score. If one is wrong, stop and tell Daniel. "
    "Daniel edits it by hand and logs the reason in the change log of "
    "intent/01-evaluation-kit/plan.md."
)


def is_key(path):
    return bool(KEY_PATH.search(path.replace("\\", "/")))


def should_block(payload):
    tool = payload.get("tool_name", "")
    args = payload.get("tool_input", {}) or {}
    if tool in FILE_TOOLS:
        path = args.get("file_path") or args.get("notebook_path") or ""
        if not is_key(path):
            return False
        full = Path(path)
        if not full.is_absolute():
            full = Path(payload.get("cwd", ".")) / full
        # A new case needs its key written once. Only existing keys are frozen.
        return tool != "Write" or full.exists()
    if tool in SHELL_TOOLS:
        command = args.get("command", "")
        named = any(name in command.lower() for name in KEY_NAMES)
        return named and bool(SHELL_WRITE.search(command))
    return False


def main():
    payload = json.loads(sys.stdin.read() or "{}")
    if should_block(payload):
        print(MESSAGE, file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
