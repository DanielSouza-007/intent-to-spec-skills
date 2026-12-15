"""Score skill-brief answers (and rival answers) against the case answer keys.

Usage: python evals/skill-brief/score_brief.py <raw dir>
Reads every <case>-run<n>.txt in the raw dir (runner.py output), finds the key in
evals/skill-brief/cases/<case>/answer-key.json and prints a JSON summary per case and overall.
Standard library only. No CLI calls.

Two views of every planted item:
- "anywhere": the item's pattern appears anywhere in the answer. Fair to any output shape,
  so the readiness checker and a plain prompt can be compared with the skill.
- "in section": the pattern appears in the right block (umbrella or the named skill) and under
  the right heading. Only a brief in the skill-brief shape can score here.
"""
import json
import re
import sys
from pathlib import Path

CASES = Path(__file__).parent / "cases"
FLAGS = re.IGNORECASE | re.MULTILINE
FILE_REF = re.compile(
    r"`[^`]+`|\b[\w.-]*[\w-]+\.(?:md|py|js|ts|json|txt|sh|ya?ml|toml)\b|not stated", re.IGNORECASE)
TAIL_SECTIONS = ("coverage", "files read", "not checked")
TWO_MINUTE_WORDS = 500  # whole brief above Coverage, any size (intent O7); added 2026-11-28 after the first run
# Plain headings (intent D9, 2026-11-30). Keys still use the old names; old raw runs still score.
NEW_NAMES = {"what to watch": "owner awareness", "where the docs fall short": "gaps and noise"}
OLD_HEADING = re.compile(r"^#{2,3}\s+(10k|20k|owner awareness|gaps and noise|coverage\b)", FLAGS)
CONTEXT_LINE = "A short summary of what this needs, does and what to watch. Not a security check."
HEADER_FLAGS = ("header_updated", "updated_ok", "plain_headings", "context_line")
# The At a glance block (intent D12, 2026-11-30): five fixed lines, so silence cannot pass for "none".
GLANCE_LABELS = {"paid": "paid plan account or key", "runs": "runs on its own", "scripts": "scripts and commands",
                 "data": "sends data to outside services", "changes": "changes files or settings"}
GLANCE_EXPECTED = json.loads((Path(__file__).parent / "glance-expected.json").read_text(encoding="utf-8"))["cases"]
READING_SESSION = re.compile(r"\bclaude (reads|sees)\b|\bread by claude\b", re.IGNORECASE)


def norm(text):
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def parse_brief(text):
    """Split a brief into blocks. Returns (kind, blocks).

    A block is one level-2 heading: {"title", "level": "umbrella" | "skill" | "other",
    "name", "sections": [(heading, body)], "intro"}. Level-3 headings are sections.
    """
    kind_match = re.search(r"^\s*\**kind\**\s*:\s*\**\s*(.+?)\s*\**\s*$", text, FLAGS)
    kind = norm(kind_match.group(1)) if kind_match else None
    blocks, current, section = [], None, None
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
        h2 = None if in_fence else re.match(r"^##\s+(?!#)(.+)$", line)
        h3 = None if in_fence else re.match(r"^###\s+(?!#)(.+)$", line)
        if h2:
            title = h2.group(1).strip()
            low = title.lower()
            if low.startswith("20k"):
                level, name = "umbrella", title.split(":", 1)[-1].strip()
            elif low.startswith(("10k", "skill:")):
                level, name = "skill", title.split(":", 1)[-1].strip()
            elif low.startswith("overview"):
                level, name = "overview", title.split(":", 1)[-1].strip()
            else:
                level, name = "other", title
            current = {"title": title, "level": level, "name": name, "sections": [], "intro": []}
            blocks.append(current)
            section = None
        elif h3 and current is not None:
            section = [h3.group(1).strip(), []]
            current["sections"].append(section)
        elif current is not None:
            (section[1] if section else current["intro"]).append(line)
    for block in blocks:
        block["sections"] = [(h, "\n".join(b)) for h, b in block["sections"]]
        block["intro"] = "\n".join(block["intro"])
    # "Overview" is the whole set when "Skill:" blocks follow, and the skill itself when it is alone.
    has_skills = any(b["level"] == "skill" for b in blocks)
    for block in blocks:
        if block["level"] == "overview":
            alone = not has_skills and bool(kind) and kind.startswith("skill")
            block["level"] = "skill" if alone else "umbrella"
    return kind, blocks


def find_block(blocks, scope):
    """Return the blocks a key scope points at."""
    if scope == "any":
        return blocks
    if scope == "umbrella":
        return [b for b in blocks if b["level"] == "umbrella"]
    skills = [b for b in blocks if b["level"] == "skill"]
    named = [b for b in skills if norm(scope) in norm(b["name"])]
    if named:
        return named
    return skills if len(skills) == 1 else []


def section_text(blocks, scope, sections):
    """Text under the given headings (by prefix) in the scoped blocks. Empty sections means whole blocks."""
    parts = []
    for block in find_block(blocks, scope):
        if not sections:
            parts.append(block["intro"])
            parts.extend(body for _, body in block["sections"])
            continue
        for heading, body in block["sections"]:
            if any(canonical(heading).startswith(norm(s)) for s in sections):
                parts.append(body)
    return "\n".join(parts)


def canonical(heading):
    """A section heading under the name the answer keys use."""
    name = norm(heading)
    return next((old for new, old in NEW_NAMES.items() if name.startswith(new)), name)


def header_of(text):
    """Everything above the first level-2 heading."""
    lines = []
    for line in text.splitlines():
        if re.match(r"^##\s+(?!#)", line):
            break
        lines.append(line)
    return "\n".join(lines)


def header_scores(text, key, blocks):
    """The header and heading rules of D9 and D10. None means the rule does not apply."""
    out = dict.fromkeys(HEADER_FLAGS)
    if not key["skills"]:
        return out
    header = header_of(text)
    line = re.search(r"^\s*\**last updated\**\s*:\s*\**\s*(.+?)\s*$", header, FLAGS)
    out["header_updated"] = bool(line)
    out["context_line"] = norm(CONTEXT_LINE) in norm(header)
    out["plain_headings"] = (any(norm(b["title"]).startswith("overview") for b in blocks)
                             and not OLD_HEADING.search(text))
    if "last_updated" in key:
        value = norm(line.group(1)) if line else ""
        out["updated_ok"] = (value.startswith(norm(key["last_updated"]))
                             and norm(key.get("last_updated_source", "")) in value)
    return out


def hits(patterns, text):
    return any(re.search(p, text, FLAGS) for p in patterns)


def answer_kind(answer):
    """What a glance line claims: none, not_stated, unknown or found."""
    start = norm(answer)
    for kind, prefix in (("none", "none"), ("not_stated", "not stated"), ("unknown", "unknown")):
        if start == prefix or start.startswith(prefix + " "):
            return kind
    return "found"


def glance_scores(key, blocks):
    """Is the block there, first, with its five lines in order, and does each line claim an acceptable kind?"""
    out = {"glance_ok": None, "glance_right": None, "glance_lines": None, "false_none": None}
    if not key["skills"]:
        return out
    first = blocks[0] if blocks and norm(blocks[0]["title"]) == "at a glance" else None
    found = []
    for line in (first["intro"].splitlines() if first else []):
        match = re.match(r"^\s*[-*]\s+([^:]+):\s*(.*)$", line)
        if match:
            found.append((norm(match.group(1)), match.group(2).strip(" *")))
    out["glance_ok"] = [label for label, _ in found] == list(GLANCE_LABELS.values()) and all(a for _, a in found)
    expected = GLANCE_EXPECTED.get(key["case"])
    if expected:
        answers = dict(found)
        kinds = {name: answer_kind(answers[label]) if answers.get(label) else None
                 for name, label in GLANCE_LABELS.items()}
        out["glance_lines"] = len(GLANCE_LABELS)
        # D13: only outside services count, so the data line must not name the session reading the files.
        if READING_SESSION.search(answers.get(GLANCE_LABELS["data"], "")):
            kinds["data"] = None
        out["glance_right"] = sum(kinds[name] in expected[name] for name in GLANCE_LABELS)
        # The worst error: saying there is none when there is something.
        out["false_none"] = sum(kinds[name] == "none" and "none" not in expected[name] for name in GLANCE_LABELS)
    return out


def sentences(text):
    """Sentences of prose and bullets, skipping headings, code, tables and file listings."""
    out, in_fence = [], False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not line.strip() or line.lstrip().startswith(("#", "|", "===")):
            continue
        line = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", line)
        line = re.sub(r"[`*_]", "", line)
        for part in re.split(r"(?<=[.!?])\s+", line):
            words = part.split()
            if words:
                out.append(len(words))
    return out


def brief_body(blocks):
    """Text of the brief blocks, without Coverage and Not checked (file lists, fixed lines)."""
    keep = [b for b in blocks if not norm(b["title"]).startswith(TAIL_SECTIONS)]
    return keep


def block_text(block):
    return "\n".join([block["intro"]] + [h + "\n" + b for h, b in block["sections"]])


def score_answer(text, key):
    """Score one answer text against one key. Returns a dict."""
    kind, blocks = parse_brief(text)
    out = {"kind_ok": False, "structure_ok": False, "requires_first": None, "groups": {},
           "traps": [], "citation_share": None, "words": 0, "max_skill_words": 0,
           "avg_sentence": None, "max_sentence": None, "within_length": False, "two_minute": False}
    want_kind = key["kind"]
    out["kind_ok"] = bool(kind) and (norm(want_kind) in kind if want_kind != "skill"
                                     else kind.startswith("skill"))

    umbrellas = [b for b in blocks if b["level"] == "umbrella"]
    skills = [b for b in blocks if b["level"] == "skill"]
    if key["bundle"]:
        named = all(any(norm(s) in norm(b["name"]) for b in skills) for s in key["skills"])
        out["structure_ok"] = len(umbrellas) == 1 and len(skills) == len(key["skills"]) and named
    elif key["skills"]:
        out["structure_ok"] = not umbrellas and len(skills) == 1
    else:
        out["structure_ok"] = not umbrellas and not skills
    level_blocks = umbrellas + skills
    if level_blocks:
        out["requires_first"] = all(
            b["sections"] and norm(b["sections"][0][0]).startswith("requires") for b in level_blocks)

    for item in key["items"]:
        group = out["groups"].setdefault(item["group"], {"items": 0, "anywhere": 0, "in_section": 0, "missed": []})
        group["items"] += 1
        anywhere = hits(item["any_of"], text)
        in_section = hits(item["any_of"], section_text(blocks, item["scope"], item["sections"]))
        group["anywhere"] += anywhere
        group["in_section"] += in_section
        if not anywhere:
            group["missed"].append(item["id"])

    for trap in key["must_not"]:
        where = text if trap["scope"] == "any" and not trap["sections"] else \
            section_text(blocks, trap["scope"], trap["sections"])
        if re.search(trap["pattern"], where, FLAGS):
            out["traps"].append(trap["id"])

    body = brief_body(blocks) if blocks else []
    body_text = "\n".join(block_text(b) for b in body) if body else text
    bullets = [l for l in body_text.splitlines() if re.match(r"^\s*(?:[-*]|\d+\.)\s+", l)]
    if bullets:
        out["citation_share"] = round(sum(bool(FILE_REF.search(l)) for l in bullets) / len(bullets), 3)
    out["words"] = len(re.sub(r"[`*_#|]", " ", body_text).split())
    if skills and key["bundle"]:
        out["max_skill_words"] = max(len(block_text(b).split()) for b in skills)
        top = sum(len(block_text(b).split()) for b in umbrellas)
        out["within_length"] = top <= key["max_words"] and out["max_skill_words"] <= key.get("max_words_per_skill", 250)
    else:
        out["within_length"] = out["words"] <= key["max_words"]
    out["two_minute"] = out["words"] <= TWO_MINUTE_WORDS
    out.update(header_scores(text, key, blocks))
    out.update(glance_scores(key, blocks))
    lengths = sentences(body_text)
    if lengths:
        out["avg_sentence"] = round(sum(lengths) / len(lengths), 1)
        out["max_sentence"] = max(lengths)
    return out


def load_key(case):
    return json.loads((CASES / case / "answer-key.json").read_text())


def summarize(results):
    """Pool per-run results into one summary dict."""
    n = len(results)
    summary = {"runs": n}
    for flag in ("kind_ok", "structure_ok", "within_length", "two_minute"):
        summary[flag] = f"{sum(r[flag] for r in results)}/{n}"
    for flag in ("requires_first", *HEADER_FLAGS):
        values = [r[flag] for r in results if r[flag] is not None]
        summary[flag] = f"{sum(values)}/{len(values)}" if values else "n/a"
    groups = {}
    for r in results:
        for name, g in r["groups"].items():
            pool = groups.setdefault(name, {"items": 0, "anywhere": 0, "in_section": 0})
            for k in pool:
                pool[k] += g[k]
    summary["recall"] = {name: {"anywhere": round(g["anywhere"] / g["items"], 3),
                                "in_section": round(g["in_section"] / g["items"], 3)}
                         for name, g in groups.items()}
    summary["trap_hits"] = sum(len(r["traps"]) for r in results)
    glances = [r["glance_ok"] for r in results if r["glance_ok"] is not None]
    summary["glance_ok"] = f"{sum(glances)}/{len(glances)}" if glances else "n/a"
    checked = [r for r in results if r["glance_lines"]]
    right, lines = sum(r["glance_right"] for r in checked), sum(r["glance_lines"] for r in checked)
    summary["glance_lines_right"] = f"{right}/{lines}" if checked else "n/a"
    summary["false_none"] = sum(r["false_none"] for r in checked)
    for measure in ("citation_share", "avg_sentence"):
        values = [r[measure] for r in results if r[measure] is not None]
        summary[measure] = round(sum(values) / len(values), 3) if values else None
    summary["words_mean"] = round(sum(r["words"] for r in results) / n) if n else 0
    maxes = [r["max_sentence"] for r in results if r["max_sentence"] is not None]
    summary["max_sentence"] = max(maxes) if maxes else None
    return summary


def main(raw_dir):
    raw = Path(raw_dir)
    per_case, per_run = {}, {}
    for path in sorted(raw.glob("*-run*.txt")):
        case = re.sub(r"-run\d+$", "", path.stem)
        if not (CASES / case / "answer-key.json").exists():
            continue
        result = score_answer(path.read_text(), load_key(case))
        per_case.setdefault(case, []).append(result)
        per_run[path.stem] = {"traps": result["traps"],
                              "missed": {g: v["missed"] for g, v in result["groups"].items() if v["missed"]}}
    report = {"cases": {c: summarize(r) for c, r in per_case.items()},
              "overall": summarize([r for rs in per_case.values() for r in rs]),
              "runs": per_run}
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
