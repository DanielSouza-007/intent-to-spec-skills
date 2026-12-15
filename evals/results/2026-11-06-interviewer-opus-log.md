# Intent interviewer v1 on Opus 5.5, high effort (ticket #41)

Date 2026-11-06. Asked by Daniel: "We should test on Opus" and "Run Opus on High Effort".

Setup: the frozen v1 skill (S prompt, coverage model v1). Setup hash `fa707fc4...` is the same as the scored S run of 2026-11-03, so the prompt is identical. Interviewer Opus 5.5 with `--effort high` (new runner option, interviewer only). Simulated person and judge stay Sonnet 5.5 at the CLI default effort. 8 starts x 2 runs. Judge: 3 votes per run, majority label. CLI 2.1.312, Windows PC. Summary: `2026-11-06-interview-Sopus-high-vs-S-summary.json`. Raw runs: `raw/2026-11-06-Sopus-high-interview/`.

## Result
| | S on Opus, high effort | S on Sonnet (scored v1) |
|---|---|---|
| Recovered share (95% interval by case) | 0.652 (0.529 to 0.792) | 0.685 (0.598 to 0.772) |
| Partial | 0.094 | 0.054 |
| Open | 0.042 | 0.052 |
| Invented per run | 0.12 (2 in 16) | 0.06 (1 in 16) |
| Lead recovered | 13 of 14 | 14 of 14 |
| Questions per run | 10.0 | 8.75 |
| Runs over cap | 0 | 0 |
| Seconds per run | 200 | 128 |

Paired difference, Opus minus Sonnet: -0.033, interval -0.174 to +0.110. **Level** by the rule in `intent/03-interviewer/plan.md` (10 points or more, interval excludes zero).

## What it shows
- **The model does not change the result.** Opus at high effort recovers about the same as Sonnet. Same finding as the 2026-11-05 grid: the prompt matters more than the model.
- **The skill keeps Opus to one question per turn.** All 16 runs: 10 questions, exactly 10 question marks. With the strong prompt B4, Opus broke this rule in 8 of 8 runs. This is the clearest effect of the skill seen so far, on one run set.
- **Opus always spends the full budget.** 10 questions in every run, against 8.75 on Sonnet, and about 55% slower.
- **Invented facts: the same trap.** Both scored inventions are lines copied from the draft as settled rules: rf-002 run 2 F2 ("return shipping ... deducted from the refund (P4)") and rf-006 run 1 F5 ("grouped by its reason code (P5)"). Same pattern as rf-004 F2 on 2026-11-03 and B4 Opus. Neither model meets the 0.00 bar.
- **One lead not followed.** rf-005 doc, both runs: the person said "We'll need French at some point too, but that's later." Opus recorded French as not in scope and as an open question, and never asked about it. The hidden fact is that French is needed at launch. Sonnet followed this lead.

## Limits
- 2 runs per start, 6 cases, simulated person, Claude-written briefs, no held-out set (as in earlier logs).
- Effort and model change together. Earlier Opus runs (B3, B4) used the CLI default effort, so this run is not a like-for-like match for them.
- Different date and machine from the Sonnet S run; same CLI version (2.1.312).

## For the README (#42)
Tested on Sonnet 5.5 (scored) and Opus 5.5 at high effort: level results. Opus is slower and always uses all 10 questions. Recommend Sonnet as the default.
