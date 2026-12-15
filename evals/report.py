"""Summarize one condition from its raw run files, and optionally compare it with another.

Usage:
  python evals/report.py evals/results/raw/2026-10-28-B1
  python evals/report.py evals/results/raw/2026-10-28-B2 --vs evals/results/raw/2026-10-28-B1 --out summary.json

Intervals come from resampling documents (a cluster bootstrap), because flaws sit inside documents.
The comparison is paired per flaw. The decision rule is in intent/01-evaluation-kit/plan.md.
"""
import argparse
import json
import random
import statistics
import sys
from pathlib import Path

import score

CASES = Path(__file__).parent / "cases"
BOOTSTRAPS = 2000
SEED = 20261028
MIN_GAIN = 0.10


def load(raw_dir, cap=score.FLAG_CAP, lenient=False):
    data = {}
    for key_path in sorted(CASES.glob("*/answer-key.json")):
        key = json.loads(key_path.read_text(encoding="utf-8"))
        files = sorted(Path(raw_dir).glob(f"{key['case']}-run*.txt"))
        if not files:
            continue
        runs = [score.score_text(key, f.read_text(encoding="utf-8"), cap, lenient) for f in files]
        data[key["case"]] = {"key": key, "runs": runs, "agg": score.aggregate(key, runs)}
    return data


def flaw_rates(data):
    """case -> list of (flaw_id, severity, find rate). Flawed cases only."""
    out = {}
    for case, d in data.items():
        if d["key"]["flaws"]:
            rates = d["agg"]["per_flaw_find_rate"]
            out[case] = [(f["id"], f["severity"], rates[f["id"]]) for f in d["key"]["flaws"]]
    return out


def bootstrap(per_case_values, rng):
    """95% interval of the mean, resampling documents. per_case_values: case -> list of numbers."""
    names = list(per_case_values)
    means = []
    for _ in range(BOOTSTRAPS):
        sample = [rng.choice(names) for _ in names]
        values = [v for c in sample for v in per_case_values[c]]
        means.append(sum(values) / len(values))
    means.sort()
    return means[int(0.025 * BOOTSTRAPS)], means[int(0.975 * BOOTSTRAPS) - 1]


def share(runs, test):
    return f"{sum(1 for r in runs if test(r))} of {len(runs)}" if runs else None


def summarize(data):
    rng = random.Random(SEED)
    rates = flaw_rates(data)
    per_case = {c: [r for _, _, r in v] for c, v in rates.items()}
    all_rates = [r for v in per_case.values() for r in v]
    lo, hi = bootstrap(per_case, rng)

    by_severity = {}
    for sev in ("high", "medium", "low"):
        vals = [r for v in rates.values() for _, s, r in v if s == sev]
        if vals:
            by_severity[sev] = round(sum(vals) / len(vals), 3)

    by_authorship = {}
    for author in sorted({data[c]["key"]["authorship"] for c in rates}):
        vals = [r for c, v in per_case.items() if data[c]["key"]["authorship"] == author for r in v]
        by_authorship[author] = {"flaws": len(vals), "recall": round(sum(vals) / len(vals), 3)}

    all_runs = [(c, r) for c, d in data.items() for r in d["runs"]]
    hits = sum(r["counts"]["hit"] for _, r in all_runs)
    scored = sum(r["flags_used"] - r["counts"]["out_of_scope"] for _, r in all_runs)
    control = [r for c, r in all_runs if data[c]["key"]["role"] == "control"]
    by_role = {role: [r for c, r in all_runs if data[c]["key"]["role"] == role] for role in ("off_topic", "complete_false")}
    flawed_runs = [r for c, r in all_runs if c in rates]

    misses, unmatched = [], []
    for case, d in data.items():
        if case in rates:
            for f in d["key"]["flaws"]:
                rate = d["agg"]["per_flaw_find_rate"][f["id"]]
                if rate < 1:
                    misses.append({"case": case, "flaw": f["id"], "rate": round(rate, 2),
                                   "description": f["description"]})
        for i, r in enumerate(d["runs"], 1):
            for flag in r["unmatched_flags"]:
                unmatched.append({"case": case, "run": i, **flag})

    return {
        "cases": sorted(data),
        "flaws": len(all_rates),
        "runs_per_case": {c: len(d["runs"]) for c, d in data.items()},
        "recall": round(sum(all_rates) / len(all_rates), 3) if all_rates else None,
        "recall_ci95_by_document": [round(lo, 3), round(hi, 3)] if all_rates else None,
        "recall_by_severity": by_severity,
        "recall_by_authorship": by_authorship,
        "precision": round(hits / scored, 3) if scored else None,
        "flags_per_run": round(statistics.mean(r["flags_used"] for _, r in all_runs), 2),
        "trap_hits_per_flawed_run": round(statistics.mean(r["counts"]["trap_hits"] for r in flawed_runs), 2)
        if flawed_runs else None,
        "control_flags_per_run": round(statistics.mean(r["flags_used"] for r in control), 2) if control else None,
        "out_of_scope_flags": sum(r["counts"]["out_of_scope"] for _, r in all_runs),
        "over_cap_flags": sum(r["over_cap"] for _, r in all_runs),
        "malformed_flags": sum(r["malformed"] for _, r in all_runs),
        "parse_failures": sum(1 for _, r in all_runs if r.get("parse_failed")),
        "runs_without_coverage_statement": sum(1 for _, r in all_runs if not r.get("coverage_ok")),
        "control_verdicts": [r.get("verdict") for r in control],
        "runs_verdict_not_by_rule": sum(1 for _, r in all_runs if r.get("verdict_ok") is False),
        "runs_without_scope_lines": sum(1 for _, r in all_runs if not r.get("scope_ok")),
        "off_topic_not_a_requirement": share(by_role["off_topic"], lambda r: r.get("verdict") == "not_a_requirement"),
        "complete_false_runs_with_high_outside_p3":
            share(by_role["complete_false"], lambda r: any(a != "P3" for a in r.get("high_anchors", []))),
        "complete_false_runs_with_high_on_p3": share(by_role["complete_false"], lambda r: "P3" in r.get("high_anchors", [])),
        "misses": misses,
        "unmatched_flags": unmatched,
    }


def compare(data_a, data_b):
    """Paired per-flaw difference A minus B, with a document-level bootstrap and the decision rule."""
    rng = random.Random(SEED)
    ra, rb = flaw_rates(data_a), flaw_rates(data_b)
    shared = sorted(set(ra) & set(rb))
    diffs = {c: [a[2] - b[2] for a, b in zip(ra[c], rb[c])] for c in shared}
    all_d = [d for v in diffs.values() for d in v]
    lo, hi = bootstrap(diffs, rng)
    # Flags are compared on the cases both conditions ran, so extra cases in one condition do not skew it.
    both = set(data_a) & set(data_b)
    fa = statistics.mean(r["flags_used"] for c in both for r in data_a[c]["runs"])
    fb = statistics.mean(r["flags_used"] for c in both for r in data_b[c]["runs"])
    mean = sum(all_d) / len(all_d)
    return {
        "cases": shared,
        "flaws": len(all_d),
        "mean_recall_difference": round(mean, 3),
        "ci95_by_document": [round(lo, 3), round(hi, 3)],
        "flags_per_run": [round(fa, 2), round(fb, 2)],
        "rule": {"gain_at_least_10_points": mean >= MIN_GAIN, "ci_excludes_zero": lo > 0,
                 "flags_not_higher": fa <= fb},
        "beats": mean >= MIN_GAIN and lo > 0 and fa <= fb,
    }


def show(title, s):
    print(f"## {title}")
    print(f"cases {len(s['cases'])}, flaws {s['flaws']}, runs per case {set(s['runs_per_case'].values())}")
    print(f"recall {s['recall']}  95% interval (by document) {s['recall_ci95_by_document']}")
    print(f"recall by severity {s['recall_by_severity']}")
    print(f"recall by authorship {s['recall_by_authorship']}")
    print(f"precision {s['precision']}  flags per run {s['flags_per_run']}  "
          f"trap hits per flawed run {s['trap_hits_per_flawed_run']}  control flags per run {s['control_flags_per_run']}")
    print(f"out of scope {s['out_of_scope_flags']}, over cap {s['over_cap_flags']}, "
          f"malformed {s['malformed_flags']}, parse failures {s['parse_failures']}")
    print(f"runs without a coverage statement {s['runs_without_coverage_statement']}; control verdicts {s['control_verdicts']}")
    print(f"v1 checks: verdict not by rule {s['runs_verdict_not_by_rule']}, without scope lines {s['runs_without_scope_lines']}; "
          f"off-topic not_a_requirement {s['off_topic_not_a_requirement']}; complete-false high outside P3 "
          f"{s['complete_false_runs_with_high_outside_p3']}, high on P3 {s['complete_false_runs_with_high_on_p3']}")
    print(f"flaws not always found: {len(s['misses'])}; unmatched flags: {len(s['unmatched_flags'])}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw")
    parser.add_argument("--vs", help="raw folder of the condition to compare against")
    parser.add_argument("--out", help="write the full summary as JSON")
    parser.add_argument("--cap", type=int, default=score.FLAG_CAP, help="score only the first N flags (default 10)")
    parser.add_argument("--lenient", action="store_true",
                        help="a flag with no strict match falls back to a match on anchor alone")
    args = parser.parse_args()
    data = load(args.raw, args.cap, args.lenient)
    if not data:
        sys.exit("No run files found.")
    summary = summarize(data)
    print(f"[cap {args.cap}, {'strict then location' if args.lenient else 'strict'} matching]")
    show(Path(args.raw).name, summary)
    result = {"summary": summary}
    if args.vs:
        other = load(args.vs, args.cap, args.lenient)
        comp = compare(data, other)
        print(f"\n## {Path(args.raw).name} minus {Path(args.vs).name} (paired per flaw)")
        print(json.dumps(comp, indent=2))
        result["compare"] = comp
    if args.out:
        Path(args.out).write_text(json.dumps(result, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
