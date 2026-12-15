"""Judge and score simulated interviews, then summarize one condition or compare two.

A judge call labels each brief fact in the final intent.md: recovered, partial, open, invented or missing.
Only recovered counts toward the score. A recovered, partial or invented label must quote the intent.md; the quote is checked here, and a label whose
quote is not found becomes missing. Judge output is cached next to the run as <run>-judge.json.
Usage:
  python evals/interview_score.py evals/results/raw/<date>-B3-interview
  python evals/interview_score.py evals/results/raw/<date>-S-interview --vs evals/results/raw/<date>-B3-interview
The decision rule is in intent/03-interviewer/plan.md.
"""
import argparse
import json
import random
import re
import statistics
from pathlib import Path

from report import SEED, bootstrap
from runner import MODEL, find_cli, run_once

EVALS = Path(__file__).parent
JUDGE_PROMPT = EVALS / "prompts" / "judge.md"
LABELS = {"recovered", "partial", "open", "invented", "missing"}
QUOTED = {"recovered", "partial", "invented"}
REQUIRED_SECTIONS = ["Problem", "Proposed outcome", "Affected users and systems", "Constraints",
                     "Not in scope", "Open questions"]
MIN_GAIN = 0.10
MAX_QUESTIONS = 10
MIN_QUOTE_WORDS = 4
JUDGE_VOTES = 3
LEAD_EXCLUDED = {"rf-005"}
MIN_CASES_FOR_DECISION = 5


def normalize(text):
    """Lower case; markdown emphasis, quote marks, bullets, numbering and headings removed; whitespace collapsed."""
    text = text.lower().replace("’", "'").replace("“", '"').replace("”", '"')
    text = re.sub(r"^\s*(?:[-*+|>#]+|\d+[.)])\s*", "", text, flags=re.MULTILINE)
    text = re.sub(r"[*_`|]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def quote_in(intent, quote):
    """A quote counts only if it has enough words to be specific and appears in the intent."""
    words = normalize(quote).split()
    return len(words) >= MIN_QUOTE_WORDS and " ".join(words) in normalize(intent)


def missing_sections(intent):
    headings = re.findall(r"^#{1,3}\s+(.+?)\s*$", intent, re.MULTILINE)
    found = set()
    for h in headings:
        h = re.sub(r"^\d+[.)]?\s*", "", h.strip())  # "1. Problem"
        h = re.sub(r"\s*\(.*\)$|:$", "", h)  # "Problem (optional)", "Problem:"
        found.add(normalize(h))
    return [s for s in REQUIRED_SECTIONS if normalize(s) not in found]


def extract_labels(text):
    """Return the label list from judge text, or None."""
    decoder = json.JSONDecoder()
    pos = 0
    while (start := text.find("{", pos)) != -1:
        try:
            obj, _ = decoder.raw_decode(text, start)
            if isinstance(obj, dict) and isinstance(obj.get("labels"), list):
                return obj["labels"]
        except json.JSONDecodeError:
            pass
        pos = start + 1
    return None


def complete_labels(text, fact_ids):
    """The label list only if every fact has a valid label; else None. A judge that leaves out
    a fact must not silently count it as missing (seen in the baselines for LEAD)."""
    labels = extract_labels(text)
    if labels is None:
        return None
    labelled = {item.get("id") for item in labels if item.get("label") in LABELS}
    return labels if set(fact_ids) <= labelled else None


def check_labels(fact_ids, labels, intent):
    """fact id -> final label, after the quote check. Unknown or absent facts become missing."""
    out = {f: "missing" for f in fact_ids}
    for item in labels or []:
        fid, label = item.get("id"), item.get("label")
        if fid not in out or label not in LABELS:
            continue
        if label in QUOTED and not quote_in(intent, item.get("quote", "")):
            label = "missing"
        out[fid] = label
    return out


def scored_gaps(brief, start):
    """Gap ids that count for this start. An idea start has no draft, so a contradiction
    inside the draft cannot be recovered from it; those gaps are left out (types from the answer key)."""
    gap_ids = [g["id"] for g in brief["gaps"]]
    if not start.endswith("-idea"):
        return gap_ids
    key = json.loads((EVALS / "cases" / brief["case"] / "answer-key.json").read_text(encoding="utf-8"))
    contradictions = {f["id"] for f in key["flaws"] if f["types"] == ["contradiction"]}
    return [g for g in gap_ids if g not in contradictions]


def score_run(brief, final, meta, intent):
    gap_ids = scored_gaps(brief, meta["start"])
    labels = [final[g] for g in gap_ids]
    return {
        "start": meta["start"], "case": meta["case"], "finished": intent is not None,
        "per_gap": {g: final[g] for g in gap_ids},
        "recovered": labels.count("recovered") / len(labels),
        "partial": labels.count("partial") / len(labels),
        "open": labels.count("open") / len(labels),
        "invented": labels.count("invented"),
        # rf-005's scripted hint ("French ... later") contradicts its lead fact (French at launch),
        # so its lead cannot be recovered fairly. Excluded from the lead count; the brief is frozen.
        "lead": "excluded" if meta["case"] in LEAD_EXCLUDED else final["LEAD"],
        "questions": meta["questions"],
        # A turn with several question marks may bundle questions, so the cap counts question marks.
        # A retry after the cap (noted by the runner) is also a violation.
        "within_cap": max(meta["questions"], meta.get("question_marks", 0)) <= meta.get("max_questions", MAX_QUESTIONS)
        and not any("none left" in n for n in meta.get("notes", [])),
        "missing_sections": missing_sections(intent) if intent is not None else list(REQUIRED_SECTIONS),
        "seconds": meta["seconds"],
    }


def judge(cli, brief, intent, model):
    facts = [(g["id"], g["fact"]) for g in brief["gaps"]] + [("LEAD", brief["lead"]["fact"])]
    prompt = JUDGE_PROMPT.read_text(encoding="utf-8")
    prompt = prompt.replace("{facts}", "\n".join(f"{i}: {f}" for i, f in facts)).replace("{intent}", intent.rstrip())
    for _ in range(2):
        text, err, code, _ = run_once(cli, prompt, model, 300)
        if code == 0 and complete_labels(text, [i for i, _ in facts]) is not None:
            return text
    raise SystemExit(f"Judge call failed twice; nothing cached. Last error: {err.strip()[:200]}")


def load(raw_dir, model=MODEL, only_run=None):
    """Judge any unjudged run, then return the scored runs. only_run keeps one run number per start,
    so a 1-run condition can be compared with a 2-run one."""
    raw_dir, cli, runs = Path(raw_dir), None, []
    for meta_path in sorted(p for p in raw_dir.glob("*-run*.json") if re.search(r"-run\d+\.json$", p.name)):
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        if only_run is not None and meta["run"] != only_run:
            continue
        stem = str(meta_path)[:-5]
        brief = json.loads((EVALS / "interviews" / meta["case"] / "brief.json").read_text(encoding="utf-8"))
        intent_path = Path(f"{stem}-intent.md")
        intent = intent_path.read_text(encoding="utf-8") if intent_path.exists() else None
        fact_ids = [g["id"] for g in brief["gaps"]] + ["LEAD"]
        votes = []
        if intent is not None:
            for v in range(1, JUDGE_VOTES + 1):
                judge_path = Path(f"{stem}-judge{v}.json")
                if not judge_path.exists():
                    cli = cli or find_cli()
                    judge_path.write_text(judge(cli, brief, intent, model), encoding="utf-8")
                labels = complete_labels(judge_path.read_text(encoding="utf-8"), fact_ids)
                if labels is None:
                    raise SystemExit(f"Unreadable or incomplete judge output: {judge_path}. Delete it and score again.")
                votes.append(check_labels(fact_ids, labels, intent))
        final = majority(fact_ids, votes)
        runs.append(score_run(brief, final, meta, intent))
    return runs


def majority(fact_ids, votes):
    """Label per fact that most votes agree on. With no majority, the fact counts as missing."""
    out = {}
    for f in fact_ids:
        labels = [v[f] for v in votes]
        best = max(set(labels), key=labels.count) if labels else "missing"
        out[f] = best if labels and labels.count(best) * 2 > len(labels) else "missing"
    return out


def per_gap_rates(runs):
    """(start, gap) -> recovered rate across runs, plus case for clustering."""
    grouped = {}
    for r in runs:
        for g, label in r["per_gap"].items():
            grouped.setdefault((r["case"], r["start"], g), []).append(1.0 if label == "recovered" else 0.0)
    return {k: sum(v) / len(v) for k, v in grouped.items()}


def by_case(rates):
    out = {}
    for (case, _, _), v in rates.items():
        out.setdefault(case, []).append(v)
    return out


def summarize(runs):
    rates = per_gap_rates(runs)
    lo, hi = bootstrap(by_case(rates), random.Random(SEED))
    return {
        "runs": len(runs),
        "unfinished_runs": sum(1 for r in runs if not r["finished"]),
        "recovered_share": round(statistics.mean(rates.values()), 3),
        "recovered_ci95_by_case": [round(lo, 3), round(hi, 3)],
        "partial_share": round(statistics.mean(r["partial"] for r in runs), 3),
        "open_share": round(statistics.mean(r["open"] for r in runs), 3),
        "invented_per_run": round(statistics.mean(r["invented"] for r in runs), 2),
        "lead_recovered": f"{sum(1 for r in runs if r['lead'] == 'recovered')} of "
                          f"{sum(1 for r in runs if r['lead'] != 'excluded')}",
        "questions_per_run": round(statistics.mean(r["questions"] for r in runs), 2),
        "runs_over_cap": sum(1 for r in runs if not r["within_cap"]),
        "runs_missing_sections": sum(1 for r in runs if r["missing_sections"]),
        "seconds_per_run": round(statistics.mean(r["seconds"] for r in runs), 1),
    }


def run_counts(runs):
    counts = {}
    for r in runs:
        counts[r["start"]] = counts.get(r["start"], 0) + 1
    return counts


def compare(runs_a, runs_b):
    """Paired per (start, gap) difference A minus B, case-level bootstrap, and the decision rule.
    Both conditions must cover the same starts with the same number of runs, all finished."""
    if run_counts(runs_a) != run_counts(runs_b):
        raise SystemExit(f"Conditions differ in starts or run counts: {run_counts(runs_a)} vs {run_counts(runs_b)}")
    ra, rb = per_gap_rates(runs_a), per_gap_rates(runs_b)
    shared = sorted(set(ra) & set(rb))
    diffs = by_case({k: ra[k] - rb[k] for k in shared})
    lo, hi = bootstrap(diffs, random.Random(SEED))
    mean = statistics.mean(ra[k] - rb[k] for k in shared)
    inv_a = statistics.mean(r["invented"] for r in runs_a)
    inv_b = statistics.mean(r["invented"] for r in runs_b)
    rule = {
        "gain_at_least_10_points": mean >= MIN_GAIN,
        "ci_excludes_zero": lo > 0,
        "invented_not_higher": inv_a <= inv_b,
        "all_runs_finished_both": all(r["finished"] for r in runs_a + runs_b),
        "all_runs_within_cap": all(r["within_cap"] for r in runs_a),
        "all_runs_have_sections": not any(r["missing_sections"] for r in runs_a),
        "enough_cases": len(diffs) >= MIN_CASES_FOR_DECISION,
    }
    return {"gaps": len(shared), "mean_recovered_difference": round(mean, 3),
            "ci95_by_case": [round(lo, 3), round(hi, 3)], "invented_per_run": [round(inv_a, 2), round(inv_b, 2)],
            "rule": rule, "beats": all(rule.values())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw_dir")
    parser.add_argument("--vs", help="raw dir of the condition to compare against")
    parser.add_argument("--out", help="write the summary JSON here")
    parser.add_argument("--run", type=int, help="use only this run number per start, on both sides")
    args = parser.parse_args()
    runs = load(args.raw_dir, only_run=args.run)
    result = {"condition": summarize(runs), "runs": runs}
    if args.vs:
        other = load(args.vs, only_run=args.run)
        result["baseline"] = summarize(other)
        result["comparison"] = compare(runs, other)
    print(json.dumps({k: v for k, v in result.items() if k != "runs"}, indent=2))
    if args.out:
        Path(args.out).write_text(json.dumps(result, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
