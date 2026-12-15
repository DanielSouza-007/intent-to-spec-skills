# Missing-information detector v1: what we found

Increment 4, 2026-11-02. Ticket #30. Skill: `skills/missing-info-detector/SKILL.md`. Numbers: `evals/results/2026-11-02-detector-v1-log.md`. Plan and change log: `intent/04-detector-v1/plan.md`.

## The question
v0 was level with a strong prompt. Daniel set a harder goal: the skill should do better than both a strong prompt and a fixed bank of questions. It should also give a dry verdict up front, and be honest about what it cannot judge.

## What changed from v0
- An input check: text that is not a requirement, intent or spec gets "Not a requirement", and the skill stops.
- A verdict from a fixed rule (not ready, ready with questions, ready), a short dry summary, and three fixed "not checked" lines: truth, numbers, whether it is the right thing to build.
- List up to 15 candidate gaps first, then rank and keep 6.
- With a person present: up to three confirmations first, and an answers summary afterwards. These were not tested.
- One tuning round: a gap with a sensible default is medium, not high; ask what supports an unsupported claim.

## How it was tested
- 9 fictional cases: 6 with 36 planted flaws, 1 control, 1 philosophy essay (off-topic), and 1 complete document resting on a false physical claim. 3 runs each.
- Rivals: the strong prompt (B2) and a bank of 26 fixed questions (B4) that shares the skill's text outside the method.
- Pass bar set before the skill was written: +10 points recall at 6 flags over both rivals, plus guards.
- Daniel also tried two of his own texts and judged the output on his own app's README.

## Result
| | Strong prompt | Bank | v1 tuned |
|---|---|---|---|
| Recall at 6 flags | 0.713 | 0.750 | 0.713 |
| High-severity recall | 1.000 | 0.933 | 1.000 |
| Essay named "not a requirement" | 0 of 3 | 3 of 3 | 3 of 3 |
| Verdict follows the rule / scope lines present | n/a | 27 of 27 | 27 of 27 |
| Control flags per run | 6 | 6 | 6 |

The main bar was not met, before or after tuning. On recall, the skill is level with the strong prompt and slightly, but not significantly, below the bank.

## What this means
- On short, tidy synthetic documents, how the questions are produced barely matters. A strong prompt, a fixed bank and a written method all find about 71 to 75% of the planted flaws. This is the second increment with the same finding.
- The gains are real but are not recall gains:
  - the input check (essay and history text rejected; v0 flagged both);
  - the verdict that always matches the flags;
  - the honest scope lines;
  - after tuning, asking what supports a false claim.

  The bank got the first three too, because they live in the shared text, not in the method.
- First human check (Daniel, on his own app's README, opinion of one person): the gaps are reasonable and flagging them is right, but severity ran too high. Tuning reduced high ratings; the control still gets 6 flags.
- Known weak spots:
  - The input check cannot tell a description of an existing system from a requirement.
  - Summaries read poorly when the document has no paragraph IDs.
  - Nothing tests whether a real requirement is wrongly rejected.

## Limits
- All test documents are fictional, short and written by Claude, except one case written by another model. There are no held-out cases. Tuning was done on the scored cases (1 round, disclosed).
- The bank was written by the same model that wrote the skill, and Daniel approved it.
- Person-present features and skill triggering are untested.

## What would change the conclusion
Harder, longer, messier documents (#25), a human-authored case, a case that is a real requirement without paragraph IDs, and people using the skill with and without it.
