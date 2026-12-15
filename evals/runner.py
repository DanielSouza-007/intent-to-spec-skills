"""Run a prompt plus a document through the Claude CLI several times, each in a clean temp folder.

Saves the raw answer and a metadata file for every run. Does not score. Use score.py for that.
Usage:
  python evals/runner.py --case rf-001 --prompt evals/prompts/baseline-plain.md --condition B1 --runs 3
Set CLAUDE_CLI to the CLI path to override the automatic search.
"""
import argparse
import datetime
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

MODEL = "claude-sonnet-5-5"
EVALS = Path(__file__).parent


def _version_key(path):
    match = re.search(r"claude-code-(\d+(?:\.\d+)*)", path)
    return tuple(int(p) for p in match.group(1).split(".")) if match else (0,)


def find_cli():
    env = os.environ.get("CLAUDE_CLI")
    if env and Path(env).exists():
        return Path(env)
    pattern = str(Path.home() / ".vscode" / "extensions" / "anthropic.claude-code-*"
                  / "resources" / "native-binary" / "claude.exe")
    found = glob.glob(pattern)
    if not found:
        on_path = shutil.which("claude")
        if on_path:
            return Path(on_path)
        raise SystemExit("Claude CLI not found. Set CLAUDE_CLI to its path.")
    return Path(max(found, key=_version_key))


def cli_version(cli):
    out = subprocess.run([str(cli), "--version"], capture_output=True, text=True, encoding="utf-8")
    return out.stdout.strip()


def build_prompt(prompt_text, document_text):
    return f"{prompt_text.rstrip()}\n\n--- DOCUMENT START ---\n{document_text.rstrip()}\n--- DOCUMENT END ---\n"


def run_once(cli, prompt, model, timeout, effort=None, restricted=False):
    """One call in a fresh empty folder, with tools off and only project settings.
    effort None leaves the CLI default, as in every run before 2026-11-06.
    restricted adds the CLI's --restricted, which keeps the global CLAUDE.md out (#130)."""
    cmd = [str(cli), "-p", "--model", model, "--tools", "",
           "--setting-sources", "project", "--no-session-persistence"]
    if restricted:
        cmd.append("--restricted")
    if effort:
        cmd += ["--effort", effort]
    with tempfile.TemporaryDirectory(prefix="eval-run-") as folder:
        start = time.time()
        try:
            done = subprocess.run(cmd, input=prompt, capture_output=True, text=True,
                                  encoding="utf-8", cwd=folder, timeout=timeout)
            return done.stdout, done.stderr, done.returncode, time.time() - start
        except subprocess.TimeoutExpired:
            return "", "timeout", -1, time.time() - start


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", help="case ID under evals/cases/, for example rf-001")
    parser.add_argument("--document", help="path to a document (overrides --case)")
    parser.add_argument("--prompt", required=True, help="path to the prompt file")
    parser.add_argument("--condition", required=True, help="label, for example B1, B2 or a skill name")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--out", help="output folder (default evals/results/raw/<date>-<condition>)")
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--timeout", type=int, default=240)
    parser.add_argument("--preamble", help="text placed before the prompt, recorded in the metadata")
    parser.add_argument("--restricted", action="store_true",
                        help="pass the CLI's --restricted, so the global CLAUDE.md stays out")
    args = parser.parse_args()

    if args.document:
        doc_path = Path(args.document)
        case = args.case or doc_path.stem
    elif args.case:
        doc_path = EVALS / "cases" / args.case / "document.md"
        case = args.case
    else:
        raise SystemExit("Give --case or --document.")

    prompt_text = Path(args.prompt).read_text(encoding="utf-8")
    if args.preamble:
        prompt_text = f"{args.preamble.strip()}\n\n{prompt_text}"
    prompt = build_prompt(prompt_text, doc_path.read_text(encoding="utf-8"))
    today = datetime.date.today().isoformat()
    out = Path(args.out) if args.out else EVALS / "results" / "raw" / f"{today}-{args.condition}"
    out.mkdir(parents=True, exist_ok=True)

    cli = find_cli()
    version = cli_version(cli)
    prompt_hash = hashlib.sha256(prompt_text.encode("utf-8")).hexdigest()
    for n in range(1, args.runs + 1):
        stdout, stderr, code, seconds = run_once(cli, prompt, args.model, args.timeout,
                                                 restricted=args.restricted)
        (out / f"{case}-run{n}.txt").write_text(stdout, encoding="utf-8")
        meta = {
            "case": case, "condition": args.condition, "run": n, "model": args.model,
            "cli_version": version, "date": today, "seconds": round(seconds, 1),
            "returncode": code, "stderr": stderr.strip()[:500], "prompt_sha256": prompt_hash,
            "output_chars": len(stdout), "preamble": args.preamble or "",
            "restricted": args.restricted,
        }
        (out / f"{case}-run{n}.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
        status = "ok" if code == 0 and stdout.strip() else "FAILED"
        print(f"{case} run {n}: {status} ({meta['seconds']}s, {len(stdout)} chars)")


if __name__ == "__main__":
    main()
