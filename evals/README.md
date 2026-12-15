# Evaluation kit

Written 2026-10-28 (increment 1). Later cases `rf-007` (off-topic) and `rf-008` (false premise) are described in `intent/04-detector-v1/plan.md`.
Plan: `intent/01-evaluation-kit/plan.md`. Tickets: #2, #13.

The kit scores skills that check a document. Each case is a fictional online-store refund-request document with flaws planted on purpose, plus an answer key. Scores show ability on planted flaws, not proven business value.

## Flaw types
| Type ID | Meaning |
|---|---|
| `missing_actor` | A person, role or system that must act or decide is not named |
| `undefined_edge_case` | A situation the text must handle is not covered (for example a partial refund) |
| `ambiguous_term` | A word or rule can be read two or more ways |
| `untestable_criterion` | A requirement that no one could check as pass or fail |
| `missing_success_measure` | No way is given to tell whether the outcome was reached |
| `contradiction` | Two statements cannot both be true |
| `hidden_assumption` | The text relies on something it never states |

## Severity scale
- `high`: an agent would build the wrong thing, or a core rule cannot be known from the text.
- `medium`: an agent must guess, and a wrong guess is likely and costs rework.
- `low`: a clarity problem with little rework risk.

## Anchors
- A document has numbered paragraphs (P1, P2, ...).
- A flaw inside a paragraph is anchored to that paragraph.
- An omission (something that should be there and is not) is anchored to the paragraph where it belongs, plus `DOC` for a document-level flag.
- Each flaw in the answer key lists all accepted anchors and all accepted types.

## Flag format the skills must output
```json
{"flags": [{"anchor": "P3", "type": "ambiguous_term", "question": "What counts as 'a reasonable time'?"}]}
```
At most 10 flags per document. Scoring rules, baselines and the decision rule are in the plan.

## Answer key format (`answer-key.json`)
```json
{"case": "rf-001", "authorship": "human", "flaws": [
  {"id": "F1", "anchors": ["P2", "DOC"], "types": ["missing_actor"], "severity": "high",
   "description": "Nobody is named who approves refunds over the limit."}
], "clean_traps": ["P5"]}
```
`authorship` is `human` or `ai-drafted`. Keys are written before the first run and are not changed to improve a score. Any change is logged with the reason.

A hook (`.claude/hooks/protect_answer_keys.py`) enforces this for Claude: edits to an existing key are blocked, and a new case's key can be written once. Shell commands are checked by pattern, so a deliberate workaround can get past it. The hook does not apply to edits made by hand.

## Out of scope
Legal and compliance flags. No such flaw is planted. Such flags are listed separately and not counted as hits.

## How to use it
```
python evals/validate_cases.py                      # check every key against its document
python -m unittest discover -s evals                # scorer tests
python evals/runner.py --case rf-001 --prompt evals/prompts/baseline-plain.md --condition B1 --runs 3
python evals/report.py evals/results/raw/<date>-B2 --vs evals/results/raw/<date>-B1 --out summary.json
```
- `score.py` matches flags to flaws. `report.py` summarizes a condition, with intervals from resampling documents, and compares two conditions on the same flaws.
- Current cases: `rf-000` (control, no planted flaws) and `rf-001` to `rf-006` (6 planted flaws each, 36 in total). `rf-003` was written by another model; the rest were drafted by Claude from flaw lists Daniel approved. No case is human-authored.
- Decision rule for "a skill beats a baseline" is in `intent/01-evaluation-kit/plan.md`.
- Results and findings so far: `evals/results/2026-10-28-baseline-log.md`.
- Not built yet (parked): held-out cases, a human-authored case.

## Run facts (checked 2026-10-28, CLI 2.1.312)
- Clean run: fresh empty temp folder, `--tools ""`, `--setting-sources project`, `--no-session-persistence`, `--model claude-sonnet-5-5`.
- `--bare` does not work with a subscription login ("Not logged in"). Do not use it.
- `--output-format json` and `stream-json` returned plain text in this build. The runner parses the structured block from the answer text.
- With tools off, project skills are not visible. The skill condition therefore puts the skill text in the prompt. This tests the skill's instructions, not whether it triggers. Known limit.
- `--append-system-prompt` was not reliably applied in one test. Do not depend on it.
- The model ID cannot be confirmed as a fixed snapshot. Record the CLI version, the model string and the run date with every result.
