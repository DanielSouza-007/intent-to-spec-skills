"""Score a skill's flags against an answer key.

Rules are in evals/README.md and intent/01-evaluation-kit/plan.md.
Usage: python evals/score.py evals/cases/rf-001/answer-key.json run1.txt run2.txt run3.txt
Each run file holds the model's answer text. The flags are read from the first JSON
object that has a "flags" list.
"""
import argparse
import json
import sys

FLAG_CAP = 10
OUT_OF_SCOPE_TYPES = {"legal", "compliance", "legal_compliance"}
V0_VERDICTS = {"gaps_found", "no_major_gaps"}
V1_VERDICTS = {"not_ready", "ready_with_questions", "ready", "not_a_requirement"}
# Detector v1 must put these exact lines in not_checked (intent/04-detector-v1/plan.md).
SCOPE_LINES = ["Whether the claims are true.", "Whether the numbers add up.",
               "Whether this is the right thing to build."]


def extract_flags(text):
    """Return the flag list from answer text, or None if no flags object is found."""
    obj = extract_object(text)
    return obj["flags"] if obj else None


def extract_object(text):
    """Return the first JSON object in the text that has a "flags" list, or None."""
    decoder = json.JSONDecoder()
    pos = 0
    while True:
        start = text.find("{", pos)
        if start == -1:
            return None
        try:
            obj, _ = decoder.raw_decode(text, start)
        except json.JSONDecodeError:
            pos = start + 1
            continue
        if isinstance(obj, dict) and isinstance(obj.get("flags"), list):
            return obj
        pos = start + 1


def _valid(flag):
    return (
        isinstance(flag, dict)
        and isinstance(flag.get("anchor"), str)
        and isinstance(flag.get("type"), str)
    )


def score_run(key, flags, cap=FLAG_CAP, lenient=False):
    """Score one run. Each flag lands in exactly one bucket:
    hit, duplicate, out_of_scope or unmatched (trap_hits is a subset of unmatched).
    Only the first `cap` flags are scored. With lenient=True a flag that has no strict match
    (accepted anchor and type) falls back to a match on the accepted anchor alone, except for the
    catch-all anchor DOC, where the type must match."""
    flaws = key["flaws"]
    traps = set(key.get("clean_traps", []))
    valid = [f for f in flags if _valid(f)]
    malformed = len(flags) - len(valid)
    used = valid[:cap]
    over_cap = len(valid) - len(used)

    found = set()
    unmatched_flags = []
    counts = {"hit": 0, "duplicate": 0, "out_of_scope": 0, "unmatched": 0, "trap_hits": 0}
    for flag in used:
        anchor, ftype = flag["anchor"], flag["type"]
        if ftype in OUT_OF_SCOPE_TYPES:
            counts["out_of_scope"] += 1
            continue
        strict = [f for f in flaws if anchor in f["anchors"] and ftype in f["types"]]
        # DOC is a catch-all anchor, so it never falls back to location alone; its type must match.
        loose = [f for f in flaws if anchor in f["anchors"]] if lenient and anchor != "DOC" else strict
        fresh = [f for f in strict if f["id"] not in found] or [f for f in loose if f["id"] not in found]
        if fresh:
            found.add(fresh[0]["id"])
            counts["hit"] += 1
        elif loose:
            counts["duplicate"] += 1
        else:
            counts["unmatched"] += 1
            unmatched_flags.append(flag)
            if anchor in traps:
                counts["trap_hits"] += 1

    scored = len(used) - counts["out_of_scope"]
    by_severity = {}
    for sev in ("high", "medium", "low"):
        ids = [f["id"] for f in flaws if f["severity"] == sev]
        if ids:
            by_severity[sev] = sum(1 for i in ids if i in found) / len(ids)
    return {
        "found": sorted(found),
        "counts": counts,
        "unmatched_flags": unmatched_flags,
        "flags_used": len(used),
        "over_cap": over_cap,
        "malformed": malformed,
        "recall": len(found) / len(flaws) if flaws else None,
        "precision": counts["hit"] / scored if scored else None,
        "recall_by_severity": by_severity,
    }


def aggregate(key, runs):
    """Combine runs of one case. Recall is the mean over flaws of the share of runs that found it."""
    flaw_ids = [f["id"] for f in key["flaws"]]
    n = len(runs)
    rate = {i: sum(1 for r in runs if i in r["found"]) / n for i in flaw_ids}
    precisions = [r["precision"] for r in runs if r["precision"] is not None]
    return {
        "runs": n,
        "recall": sum(rate.values()) / len(flaw_ids) if flaw_ids else None,
        "per_flaw_find_rate": rate,
        "precision_mean": sum(precisions) / len(precisions) if precisions else None,
        "flags_per_run_mean": sum(r["flags_used"] for r in runs) / n,
        "trap_hits_per_run_mean": sum(r["counts"]["trap_hits"] for r in runs) / n,
        "out_of_scope_per_run_mean": sum(r["counts"]["out_of_scope"] for r in runs) / n,
        "over_cap_total": sum(r["over_cap"] for r in runs),
        "malformed_total": sum(r["malformed"] for r in runs),
        "parse_failures": sum(1 for r in runs if r.get("parse_failed")),
    }


def score_text(key, text, cap=FLAG_CAP, lenient=False):
    obj = extract_object(text)
    flags = obj["flags"] if obj else None
    result = score_run(key, flags or [], cap=cap, lenient=lenient)
    result["parse_failed"] = flags is None
    result["coverage_ok"] = bool(
        obj and obj.get("verdict") in V0_VERDICTS | V1_VERDICTS
        and obj.get("checked") and obj.get("not_checked")
    )
    result["verdict"] = obj.get("verdict") if obj else None
    result["verdict_ok"] = verdict_ok(obj) if obj else None
    result["scope_ok"] = scope_ok(obj) if obj else False
    result["high_anchors"] = [f["anchor"] for f in (flags or [])
                              if _valid(f) and f.get("severity") == "high"][:cap]
    return result


def verdict_ok(obj):
    """Does a v1 verdict follow the fixed rule from the flag severities? None for v0 verdicts."""
    verdict = obj.get("verdict")
    if verdict not in V1_VERDICTS:
        return None
    severities = {f.get("severity") for f in obj["flags"] if isinstance(f, dict)}
    if verdict == "not_a_requirement":
        return not obj["flags"]
    expected = "not_ready" if "high" in severities else "ready_with_questions" if "medium" in severities else "ready"
    return verdict == expected


def scope_ok(obj):
    """All fixed scope lines are in not_checked (case and outer spaces ignored)."""
    lines = {s.strip().lower() for s in obj.get("not_checked") or [] if isinstance(s, str)}
    return all(s.lower() in lines for s in SCOPE_LINES)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("key")
    parser.add_argument("runs", nargs="+")
    args = parser.parse_args()
    with open(args.key, encoding="utf-8") as fh:
        key = json.load(fh)
    results = []
    for path in args.runs:
        with open(path, encoding="utf-8") as fh:
            results.append(score_text(key, fh.read()))
    json.dump({"case": key["case"], "aggregate": aggregate(key, results), "runs": results},
              sys.stdout, indent=2)
    print()


if __name__ == "__main__":
    main()
