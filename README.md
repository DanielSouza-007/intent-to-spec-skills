# intent-to-spec skills

[![checks](https://github.com/DanielSouza-007/intent-to-spec-skills/actions/workflows/checks.yml/badge.svg)](https://github.com/DanielSouza-007/intent-to-spec-skills/actions/workflows/checks.yml)

Three Claude Code skills, with the record of how each one was built and tested. Two help before an AI agent builds: they turn an idea into `intent.md` and find what a requirement leaves out. The third, `skill-brief`, tells you what a skill or plugin needs and does before you install it.

## The skills and what the evidence says

No skill passed every line of a pass bar that was set in advance. The results are reported as they came out.

| Skill | What it does | What the evidence says |
|---|---|---|
| [intent-interviewer](skills/intent-interviewer/README.md) | Asks one question at a time and writes `intent.md` | In simulated interviews: recovered much more than a plain request, level with a strong prompt. Did not pass: its target was to invent nothing |
| [missing-info-detector](skills/missing-info-detector/README.md) | Reads one requirement and lists what an agent would have to guess | Level with a strong prompt, so it did not pass its +10 point target. The current version also missed two recall limits |
| [skill-brief](skills/skill-brief/README.md) | Reads a skill or plugin folder and writes a two-minute brief | Draft, no version yet. The longer first version found no more than a plain prompt; its gain was format. The current short version missed two lines of its pass rule |

## Install

You need Claude Code. Run these two commands in it, then restart it:

```
/plugin marketplace add DanielSouza-007/intent-to-spec-skills
/plugin install intent-to-spec@intent-to-spec
```

Then ask in plain words:

- "Interview me about this idea and write intent.md: <one to three sentences>"
- "What is missing in <file>?"
- "What does the plugin in <folder> need, and is it worth installing?"

## How the work was done

1. `intent.md` states what is wanted and why, before anything is built.
2. A plan is reviewed before building.
3. A failing test case comes before the fix. It is not rewritten to make it pass.
4. The skill is compared with a plain or strong prompt that has no skill.
5. The result is logged with how strong the evidence is.

One change from start to end, the reply format of the detector:

- [Intent](intent/14-detector-reply-format/intent.md) and [plan](intent/14-detector-reply-format/plan.md).
- [Results log](evals/results/2026-12-07-detector-format-log.md). Before the change, a plain request got the wanted format in 0 of 9 runs. After it, 9 of 9.
- The adopted version failed two recall lines of its pass rule. It was adopted anyway, on the judgment that the miss was noise, without proof. Decision D4 in the intent records this.

To see what a test looks like, read a [document with planted flaws](evals/cases/rf-001/document.md) and its [answer key](evals/cases/rf-001/answer-key.json). The [evaluation kit](evals/README.md) explains the scoring.

## What is in this repository

- `skills/` the skills
- `intent/` what each increment was for, and its plan
- `evals/` test cases, scorers, rival prompts, result logs and raw runs
- `docs/` write-ups of the results

This repository starts from one clean commit. The working history is private, so the order of work cannot be checked here. Some documents point to files that are not published. These are marked "not published".

## Labels used in the documents

| Label | Meaning |
|---|---|
| B0 to B4 | Rivals the skills were compared with. B1 plain prompt, B2 strong prompt (detector). B0 no questions, B3 plain prompt (interviewer). B4 is a question bank for the detector and a strong prompt for the interviewer |
| S, S1 to S6c | Versions of a skill under test |
| O, C, N, Q, D | In an intent: outcome, constraint, not in scope, open question, decision |
| P1, P2 | A paragraph in a test document, or a numbered choice in a plan |
| rf-000 to rf-008 | Test cases for the detector and the interviewer |
| sb-001 to sb-008 | Test cases for skill-brief |
| SB to SB4, BP, RC | In skill-brief results: the long versions of the skill, a plain prompt, and another skill that is not published |
| B0, B1 to B1dr | In the 2026-12-01 skill-brief results: the long version before the cut, then the short versions |
| #12 | A ticket in a private repository |

## Who did what

Daniel set the goals and made the decisions. Claude wrote much of the code, the text and the test cases. No test case was written by a person, and the skill-brief answer keys were not reviewed.

## Checks

Needs Python 3.13. No model calls.

```
python evals/check.py
```

## License

MIT. See [LICENSE](LICENSE).
