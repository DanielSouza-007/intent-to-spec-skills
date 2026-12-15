"""Read-only: rescore saved runs, letting a combined anchor such as "P2, P6" count.

Reads the answer keys and saved replies. Writes nothing. Run from the repo root.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, "evals")
from score import extract_object, score_run

RAW = Path("evals/results/raw")
keys = {}
for i in range(9):
    case = f"rf-00{i}"
    keys[case] = json.loads((Path("evals/cases") / case / "answer-key.json").read_text(encoding="utf-8"))


def split_flags(key, flags):
    """A combined anchor counts as the first named paragraph that matches a flaw. Still one flag, one credit."""
    out = []
    for fl in flags:
        ids = re.findall(r"P\d+|DOC", fl["anchor"])
        if len(ids) > 1:
            ok = [i for i in ids if any(i in f["anchors"] and fl["type"] in f["types"] for f in key["flaws"])]
            ok = ok or [i for i in ids if any(i in f["anchors"] for f in key["flaws"])]
            fl = dict(fl, anchor=(ok or ids)[0])
        out.append(fl)
    return out


print(f"{'folder':18} odd recall split  high  split-high")
for f in ["2026-11-02-S3", "2026-12-01-S3", "2026-12-01-S5", "2026-12-01-S5b", "2026-12-01-S5br",
          "2026-12-07-S5br", "2026-12-07-S6", "2026-12-07-S6b", "2026-12-07-S6c", "2026-12-07-S6cr"]:
    a = b = ha = hb = odd = 0
    for case, key in keys.items():
        for n in (1, 2, 3):
            flags = extract_object((RAW / f / f"{case}-run{n}.txt").read_text(encoding="utf-8"))["flags"]
            odd += sum(not re.fullmatch(r"P\d+|DOC", x["anchor"]) for x in flags)
            if not key["flaws"]:
                continue
            high = {x["id"] for x in key["flaws"] if x["severity"] == "high"}
            r1 = set(score_run(key, flags, cap=6, lenient=True)["found"])
            r2 = set(score_run(key, split_flags(key, flags), cap=6, lenient=True)["found"])
            a += len(r1)
            b += len(r2)
            ha += len(high & r1)
            hb += len(high & r2)
    print(f"{f:18} {odd:3} {a/108:.3f}  {b/108:.3f}  {ha/30:.3f} {hb/30:.3f}")
