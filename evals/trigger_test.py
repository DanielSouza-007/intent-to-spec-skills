"""Trigger test: does a skill fire from its description alone?

Installs one skill in a fresh temp project (.claude/skills/<name>/), sends each query
with `claude -p` and only project settings, stops after the first turn, and records
whether the model called the Skill tool for that skill. Uses subscription quota:
one CLI call per query per run.

  python evals/trigger_test.py --skill skills/missing-info-detector --queries evals/triggers/missing-info-detector.json --label S3-desc
"""
import argparse
import datetime
import json
import shutil
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from runner import MODEL, EVALS, cli_version, find_cli


def skill_calls(stream_text):
    """Names of skills the model called, from stream-json output."""
    names = []
    for line in stream_text.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") != "assistant":
            continue
        for block in event.get("message", {}).get("content", []):
            if block.get("type") == "tool_use" and block.get("name") == "Skill":
                names.append((block.get("input") or {}).get("skill"))
    return names


def install(folder, skill_dirs):
    """Copy each skill folder into <folder>/.claude/skills/<name>/. Names must be unique."""
    names = [d.name for d in skill_dirs]
    if len(set(names)) != len(names):
        raise SystemExit(f"Two skills share a folder name: {names}")
    for skill_dir in skill_dirs:
        shutil.copytree(skill_dir, Path(folder) / ".claude" / "skills" / skill_dir.name)
    return names


def run_query(cli, skill_dirs, query, model, timeout, restricted=False):
    with tempfile.TemporaryDirectory(prefix="trigger-") as folder:
        install(folder, skill_dirs)
        cmd = [str(cli), "-p", "--model", model, "--setting-sources", "project",
               "--no-session-persistence", "--output-format", "stream-json", "--verbose",
               "--max-turns", "1", "--permission-mode", "default"]
        if restricted:
            cmd.append("--restricted")
        start = time.time()
        try:
            done = subprocess.run(cmd, input=query, capture_output=True, text=True,
                                  encoding="utf-8", cwd=folder, timeout=timeout)
            return done.stdout, done.returncode, time.time() - start
        except subprocess.TimeoutExpired:
            return "", -1, time.time() - start


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--skill", required=True, help="skill folder, for example skills/missing-info-detector")
    parser.add_argument("--queries", required=True, help="JSON file with a queries list")
    parser.add_argument("--label", required=True, help="label for this run, for example S3-desc")
    parser.add_argument("--runs", type=int, default=1)
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--parallel", type=int, default=3)
    parser.add_argument("--out", help="output JSON (default evals/results/raw/<date>-trigger-<label>.json)")
    parser.add_argument("--with", dest="siblings", action="append", default=[],
                        help="another skill folder to install next to it, so near-misses compete; repeatable")
    parser.add_argument("--restricted", action="store_true",
                        help="pass the CLI's --restricted, so the global CLAUDE.md stays out")
    args = parser.parse_args()

    skill_dir = Path(args.skill)
    installed = [skill_dir] + [Path(s) for s in args.siblings]
    spec = json.loads(Path(args.queries).read_text(encoding="utf-8"))
    name = spec["skill"]
    cli = find_cli()
    jobs = [(q, n) for q in spec["queries"] for n in range(1, args.runs + 1)]

    def one(job):
        q, n = job
        stdout, code, seconds = run_query(cli, installed, q["query"], args.model, args.timeout,
                                          restricted=args.restricted)
        called = skill_calls(stdout)
        fired = name in called
        ok = fired == q["should_trigger"]
        print(f"{q['id']} run {n}: {'fired' if fired else 'quiet'} ({'ok' if ok else 'MISS'}, {seconds:.0f}s)")
        return {"id": q["id"], "run": n, "should_trigger": q["should_trigger"], "fired": fired,
                "skills_called": called, "returncode": code, "seconds": round(seconds, 1)}

    with ThreadPoolExecutor(max_workers=args.parallel) as pool:
        results = list(pool.map(one, jobs))

    should = [r for r in results if r["should_trigger"]]
    near = [r for r in results if not r["should_trigger"]]
    summary = {
        "skill": name, "label": args.label, "model": args.model, "cli_version": cli_version(cli),
        "date": datetime.date.today().isoformat(), "queries_file": args.queries,
        "installed": [d.name for d in installed], "restricted": args.restricted,
        "description": next((l[len("description:"):].strip() for l in
                             (skill_dir / "SKILL.md").read_text(encoding="utf-8").splitlines()
                             if l.startswith("description:")), None),
        "should_trigger_fired": f"{sum(r['fired'] for r in should)} of {len(should)}",
        "near_miss_fired": f"{sum(r['fired'] for r in near)} of {len(near)}",
        "results": results,
    }
    today = datetime.date.today().isoformat()
    out = Path(args.out) if args.out else EVALS / "results" / "raw" / f"{today}-trigger-{args.label}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"should trigger: {summary['should_trigger_fired']} fired; near-misses: {summary['near_miss_fired']} fired")


if __name__ == "__main__":
    main()
