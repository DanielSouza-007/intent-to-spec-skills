# Interviewer skill results log (increment 3)

Note added 2026-12-10: where this log says raw runs are local only or not in git, they are now in `evals/results/raw/`.

Date 2026-11-03. Model `claude-sonnet-5-5`. Prompt `evals/prompts/interview-S.md`, built from `skills/intent-interviewer/SKILL.md` and the DRAFT `coverage-model.md` (before Daniel's edits). 8 starting inputs, 2 runs each. Judge: 3 votes per run, majority label. Baseline: B3 v2 from `2026-10-31-interviewer-baseline-log.md`. Summary: `2026-11-03-interview-S-vs-B3-summary.json`. Raw runs are not in git.

Smoke test before the run: 1 interview on `rf-004-idea` (raw `2026-11-03-S-smoke`, not scored).

## Result (no tuning)
| | B3 (plain interview) | S (skill, draft coverage model) |
|---|---|---|
| Recovered gaps | 0.293 (0.239 to 0.354) | 0.685 (0.598 to 0.772) |
| Partial | 0.079 | 0.054 |
| Left as open question | 0.265 | 0.052 |
| Invented facts per run | 0.00 | 0.06 (1 in 16 runs) |
| Lead fact recovered | 13 of 14 | 14 of 14 |
| Questions per run | 4.19 | 8.75 |
| Seconds per run | 56.8 | 128.4 |

S minus B3: +0.391, interval [0.341, 0.439].
By gap (S, share recovered): F1 0.62, F2 0.79, F3 0.62, F4 0.69, F5 0.64, F6 0.75. B3 was F3 0.12 and F6 0.19.

## Against the pass bar
- Recovered +10 points over B3, interval above zero: **met** (+39 points).
- Invented no higher than B3 (0.00): **not met**. 1 invented fact in 16 runs.
- All runs finished, within the cap, all required sections, at least 5 cases: met.
- Decision as frozen: **the skill does not pass.**

## The invented fact
`rf-004-doc-run2`, F2, all 3 votes `invented`. The intent.md states "Refunds are issued per order. The refund covers the returned items and the same share of any discount." This is the draft's P5 wording, copied as a settled rule. The brief says refunds are per item; "per order" only means where the refund is shown. The run never asked about P5. In run 1 of the same start, the skill listed the same P2/P5 conflict as an open question.
- It is not made up. It is an ambiguous draft line restated as fact, which misleads an agent the same way.
- The plan defines invented as "a fact not in the input or transcript". The judge prompt defines it as "contradicts the fact". The judge rule is the one frozen into the scoring. Not relabelled.

## What it shows
- The skill keeps asking after "I don't know": 8.75 questions against 4.19, and open questions drop from 0.265 to 0.052.
- It closes the two gaps B3 missed most: edge cases (F3 0.12 to 0.62) and success measures (F6 0.19 to 0.75).
- Cost: each interview takes about 2.3 times as long, from the extra questions.
- Weak spot: draft text is copied into the intent as fact unless the skill asked about it.

## Limits
- Coverage model is Claude's draft. Daniel's edits will change the prompt, so this result is for the draft.
- Claude read this run's transcripts, one brief fact and the judge votes to explain the invented label. Any tuning round after this has seen test material (disclosed).
- Same limits as the baseline: simulated person, Claude-written briefs, 6 cases, no held-out set.
