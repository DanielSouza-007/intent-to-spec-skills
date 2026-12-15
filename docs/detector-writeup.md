# Missing-information detector: what we found

Note added 2026-12-10: this describes v0. The `SKILL.md` named below now holds a later version.

Increment 2, 2026-10-28. Skill: `skills/missing-info-detector/SKILL.md` (v0, not tuned). Numbers and detail: `evals/results/2026-10-28-detector-log.md`. Plan and rules: `intent/02-detector/plan.md`.

## The question
Plain Claude can already list gaps in a requirement, but it lists too many. Can a skill give a person the few gaps that matter, ranked, and say honestly what it did not check?

## What was built
A markdown skill that reads one requirement document and returns at most 6 ranked questions, each with a location, type and severity. It adds a statement of what it checked and did not check. It says "no major gaps" when it finds none. When a person is present it first asks them to write down what they expect is missing.

## How it was tested
- 7 fictional refund documents (6 with 36 planted flaws, 1 control). Same model and clean-run setup as the baselines.
- 3 runs per document. Only the first 6 flags were scored. A flag matched a planted flaw by location and type, or by location alone (never for the catch-all `DOC`).
- The skill was compared with a strong prompt that names the flaw types (B2), flaw by flaw, with intervals from resampling documents.
- The pass bar was set before the skill was written: at least +10 points of recall over B2 with an interval excluding zero, no more flags than B2, 4 or fewer flags on the control, a coverage statement in every run, and no loss on high-severity flaws.

## Result
| | Strong prompt (B2) | Skill v0 |
|---|---|---|
| Recall at 6 flags | 0.713 | 0.731 |
| Paired difference | | +0.019, interval -0.019 to +0.046 |
| High-severity recall | 1.000 | 0.967 |
| Flags on the control | 6 | 6 |
| Coverage statement present | not applicable | 21 of 21 |

The skill did not meet the bar. It is level with the strong prompt on recall, marginally lower on high-severity flaws, and it did not cut the flag count on the control.

## What this means
- On short synthetic documents, a strong prompt already finds about 71% of the planted flaws in its first six flags. The skill finds about 73%. Prompt-level ranking and filtering changed little, because both pick about the same six gaps.
- Both miss the same kind of flaw: a document that never says how success will be measured. Ranking by cost of a wrong guess pushes it below other gaps.
- What the skill adds, the coverage statement and the human-first step, is real but is not what this measure scores. The coverage statement was present in every run. The human-first step was not tested, because the test has no person.
- This does not support the idea that AI is weak at finding gaps in short, tidy documents. It is consistent with the research caveat that small synthetic tests overstate how well AI does on real, long, messy ones.

## Changes made after seeing results (disclosed)
1. The 6-flag budget and the location fallback were chosen after the baselines showed the 10-flag measure was near its ceiling.
2. The first skill run was void, because the test prompt did not tell the model no person was present. A preamble was added to the test input. The skill text was not changed.
3. A first draft of the location fallback was too generous for `DOC` anchors. This was fixed and the earlier exploratory figures were corrected in the log.

## What was not done
- No tuning round was used (0 of 3). The result is for skill v0 exactly as first written.
- Held-out cases were not written. They exist to catch overfitting from tuning, and nothing was tuned, so the development cases act as a fair test.
- Only two runs were read in full. The misses in the other runs were not read.
- No video was recorded. Skill triggering, real documents, long or messy documents, and the human-first step with real people are untested.

## What would change the conclusion
- Harder cases: longer documents, subtler flaws, realistic noise.
- A human comparison: people checking a document with and without the skill, and what they catch.
- A skill built around something prompt wording cannot do, such as the human-first step.
