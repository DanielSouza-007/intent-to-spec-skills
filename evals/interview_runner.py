"""Run simulated interviews: an interviewer prompt talks to a simulated person who holds a hidden brief.

Each turn is a fresh clean CLI call with the full conversation so far (runner.run_once).
The runner adds the brief's lead hint to the person's first answer, so every interviewer gets it once.
Saves the transcript, the final intent.md and a metadata file per run. Does not score.
Usage:
  python evals/interview_runner.py --start rf-001-doc --prompt evals/prompts/interview-B3.md --condition B3 --runs 2
  python evals/interview_runner.py --start all --prompt evals/prompts/interview-B0.md --condition B0 --no-questions
"""
import argparse
import datetime
import hashlib
import json
import re
import time
from pathlib import Path

from runner import MODEL, cli_version, find_cli, run_once

EVALS = Path(__file__).parent
ROOT = EVALS.parent
STARTS = ["rf-001-doc", "rf-002-doc", "rf-003-doc", "rf-004-doc", "rf-005-doc", "rf-006-doc",
          "rf-001-idea", "rf-004-idea"]
MAX_QUESTIONS = 10
PERSON_PROMPT = EVALS / "prompts" / "simulated-person.md"


def start_paths(start):
    """rf-001-doc -> (case, input path). doc = the draft document, idea = the one-sentence idea."""
    case, kind = start.rsplit("-", 1)
    if kind == "doc":
        return case, EVALS / "cases" / case / "document.md"
    if kind == "idea":
        return case, EVALS / "interviews" / case / "idea.md"
    raise SystemExit(f"Unknown start: {start}")


def fill(text, **values):
    for name, value in values.items():
        text = text.replace("{" + name + "}", value)
    return text


def conversation_text(turns):
    return "\n\n".join(f"{t['role']}: {t['text']}" for t in turns) or "(no questions asked yet)"


def parse_reply(text):
    """Return ("intent", body) or ("question", body). Markers count only at the start of a line, any case.
    A reply with no marker counts as the intent if it starts with a heading, otherwise as a question."""
    final = re.search(r"^\s*INTENT\.MD:\s*$", text, re.IGNORECASE | re.MULTILINE)
    if final:
        return "intent", text[final.end():].strip()
    question = re.search(r"^\s*QUESTION:", text, re.IGNORECASE | re.MULTILINE)
    if question:
        return "question", text[question.end():].strip()
    if text.lstrip().startswith("#"):
        return "intent", text.strip()
    return "question", text.strip()


def interviewer_prompt(base, input_text, turns, asked, cap):
    tail = f"Questions used: {asked} of {cap}."
    if asked >= cap:
        tail += " You have no questions left. Write the intent.md now."
    return (f"{base.rstrip()}\n\n--- PERSON'S INPUT START ---\n{input_text.rstrip()}\n--- PERSON'S INPUT END ---\n\n"
            f"--- CONVERSATION START ---\n{conversation_text(turns)}\n--- CONVERSATION END ---\n\n{tail}\n")


def person_prompt(brief, input_text, turns):
    facts = [g["fact"] for g in brief["gaps"]] + [brief["lead"]["fact"]]
    base = fill(PERSON_PROMPT.read_text(encoding="utf-8"), persona=brief["persona"],
                facts="\n".join(f"- {f}" for f in facts) + f"\n- {brief['unknown_rule']}")
    return (f"{base.rstrip()}\n\nWhat you wrote before the interview:\n{input_text.rstrip()}\n\n"
            f"--- CONVERSATION START ---\n{conversation_text(turns)}\n--- CONVERSATION END ---\n")


def interview(cli, model, timeout, base, input_text, brief, cap, no_questions, person_model=MODEL, effort=None):
    """Return (turns, intent_text or None, calls, notes). The simulated person uses person_model, so a
    different interviewer model can be tested against the same person. effort applies to the interviewer only."""
    turns, calls, notes, asked, retried = [], 0, [], 0, False
    limit = 0 if no_questions else cap
    while True:
        reply, err, code, _ = run_once(cli, interviewer_prompt(base, input_text, turns, asked, limit), model, timeout, effort)
        calls += 1
        if code != 0 or not reply.strip():
            notes.append(f"interviewer call failed: {err.strip()[:200]}")
            return turns, None, calls, notes
        kind, body = parse_reply(reply)
        if not re.search(r"^\s*(INTENT\.MD|QUESTION):", reply, re.IGNORECASE | re.MULTILINE):
            notes.append(f"turn {asked + 1}: no marker, read as {kind}")
        if kind == "intent":
            return turns, body, calls, notes
        if asked >= limit:
            # Over the cap: one retry, then the run fails. The question is never sent to the person.
            notes.append("asked a question with none left")
            if retried:
                return turns, None, calls, notes
            retried = True
            continue
        asked += 1
        turns.append({"role": "Interviewer", "text": body})
        answer, err, code, _ = run_once(cli, person_prompt(brief, input_text, turns), person_model, timeout)
        calls += 1
        if code != 0 or not answer.strip():
            notes.append(f"person call failed: {err.strip()[:200]}")
            return turns, None, calls, notes
        answer = answer.strip()
        if asked == 1:
            answer = f"{answer} {brief['lead']['hint']}"
        turns.append({"role": "Person", "text": answer})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", required=True, help=f"one of {', '.join(STARTS)}, or all")
    parser.add_argument("--prompt", required=True, help="interviewer prompt file")
    parser.add_argument("--condition", required=True, help="label, for example B0, B3 or S")
    parser.add_argument("--runs", type=int, default=2)
    parser.add_argument("--max-questions", type=int, default=MAX_QUESTIONS)
    parser.add_argument("--no-questions", action="store_true", help="one call, no interview (B0)")
    parser.add_argument("--out", help="output folder (default evals/results/raw/<date>-<condition>-interview)")
    parser.add_argument("--model", default=MODEL, help="interviewer model")
    parser.add_argument("--person-model", default=MODEL, help="simulated person model (default the same as before)")
    parser.add_argument("--effort", help="interviewer effort level (default: the CLI default, as before)")
    parser.add_argument("--timeout", type=int, default=300)
    args = parser.parse_args()

    starts = STARTS if args.start == "all" else [args.start]
    template = (ROOT / "intent" / "TEMPLATE.md").read_text(encoding="utf-8")
    raw_prompt = Path(args.prompt).read_text(encoding="utf-8")
    base = fill(raw_prompt, template=template.rstrip(), max_questions=str(args.max_questions))
    left = re.findall(r"\{(template|max_questions|persona|facts)\}", base)
    if left:
        raise SystemExit(f"Unfilled placeholders in the interviewer prompt: {left}")
    # One hash over everything that shapes a run: filled interviewer prompt, person prompt, judge prompt.
    setup_hash = hashlib.sha256("\n".join([base, PERSON_PROMPT.read_text(encoding="utf-8"),
                                           (EVALS / "prompts" / "judge.md").read_text(encoding="utf-8")])
                                .encode("utf-8")).hexdigest()
    today = datetime.date.today().isoformat()
    out = Path(args.out) if args.out else EVALS / "results" / "raw" / f"{today}-{args.condition}-interview"
    out.mkdir(parents=True, exist_ok=True)

    cli = find_cli()
    version = cli_version(cli)
    for start in starts:
        case, input_path = start_paths(start)
        brief = json.loads((EVALS / "interviews" / case / "brief.json").read_text(encoding="utf-8"))
        input_text = input_path.read_text(encoding="utf-8")
        for n in range(1, args.runs + 1):
            began = time.time()
            turns, intent, calls, notes = interview(cli, args.model, args.timeout, base, input_text, brief,
                                                    args.max_questions, args.no_questions, args.person_model, args.effort)
            stem = out / f"{start}-run{n}"
            Path(f"{stem}-transcript.json").write_text(json.dumps(turns, indent=2), encoding="utf-8")
            if intent is not None:
                Path(f"{stem}-intent.md").write_text(intent + "\n", encoding="utf-8")
            meta = {
                "start": start, "case": case, "condition": args.condition, "run": n, "model": args.model,
                "person_model": args.person_model, "effort": args.effort,
                "cli_version": version, "date": today, "seconds": round(time.time() - began, 1),
                "questions": sum(1 for t in turns if t["role"] == "Interviewer"),
                "question_marks": sum(t["text"].count("?") for t in turns if t["role"] == "Interviewer"),
                "calls": calls, "finished": intent is not None, "notes": notes,
                "max_questions": 0 if args.no_questions else args.max_questions,
                "setup_sha256": setup_hash,
            }
            Path(f"{stem}.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
            status = "ok" if intent is not None else "FAILED"
            print(f"{start} run {n}: {status} ({meta['questions']} questions, {meta['seconds']}s)")


if __name__ == "__main__":
    main()
