# Interviewer prompt x model grid (increment 3, added rivals)

Date 2026-11-05. Design and the rule for reading it: `intent/03-interviewer/plan.md`, section "Added rivals after the first skill score". Set before these runs, after S had been scored.

Setup: 8 starting inputs, 1 run each per new cell. The simulated person and the judge are Sonnet 5.5 in every cell; only the interviewer model changes (`--person-model`). Judge: 3 votes per run, majority label. CLI 2.1.317 on Daniel's Mac. The B3 and S cells on Sonnet are run 1 of the earlier 2-run conditions (CLI 2.1.312, other machine). S uses the DRAFT coverage model. Summaries: `2026-11-05-interview-*-run1-summary.json`. Raw runs: `raw/2026-11-05-{B3opus,B4,B4opus}-interview/`.

## Result (recovered share, 95% interval by case)
| Prompt | Sonnet 5.5 interviewer | Opus 5.5 interviewer |
|---|---|---|
| B3 plain (103 words) | 0.348 (0.261 to 0.463) | 0.500 (0.293 to 0.609) |
| B4 strong (265 words) | 0.630 (0.490 to 0.778) | 0.696 (0.565 to 0.826) |
| S skill (draft coverage model) | 0.674 (0.585 to 0.780) | held for Daniel's edit |

| Cell | Open | Invented per run | Questions | Question marks per run | Runs over cap | Seconds |
|---|---|---|---|---|---|---|
| B3 Sonnet | 0.233 | 0 | 4.25 | – | 0 | 56.5 |
| B3 Opus | 0.221 | 0 | 6.12 | 8.6 | 2 | 92.8 |
| B4 Sonnet | 0.067 | 0.12 (1 in 8) | 8.25 | 8.4 | 1 | 102.5 |
| B4 Opus | 0.083 | 0.12 (1 in 8) | 10.00 | 12.5 | 8 | 143.1 |
| S Sonnet | 0.042 | 0 | 8.88 | – | 0 | 129.5 |

The cap counts question marks (rule 3 of the baseline audit). Over cap means more than 10 question marks in the interview: the interviewer packed two questions into one turn.

## Paired differences (rule: 10 points or more, interval excludes zero)
| A minus B | Difference | Interval | Reading |
|---|---|---|---|
| B3 Opus - B3 Sonnet (model, plain prompt) | +0.152 | 0.000 to 0.268 | level (interval touches zero) |
| B4 Sonnet - B3 Sonnet (prompt, Sonnet) | +0.283 | 0.174 to 0.417 | B4 better |
| B4 Opus - B3 Opus (prompt, Opus) | +0.196 | 0.056 to 0.348 | B4 better |
| B4 Opus - B4 Sonnet (model, strong prompt) | +0.065 | -0.139 to 0.214 | level |
| **S Sonnet - B4 Sonnet (skill vs strong prompt)** | **+0.043** | **-0.056 to 0.121** | **level** |
| S Sonnet - B4 Opus (skill vs strong prompt on a stronger model) | -0.022 | -0.118 to 0.122 | level |

## What it shows
- **The skill is level with a strong prompt.** On Sonnet, B4 recovers 0.630 against the skill's 0.674. Most of the skill's +39 points over B3 comes from what B4 also does: use the question budget, keep going after "I don't know", and a list of areas to check. Same pattern as the detector (second skill, same finding).
- **The prompt matters more than the model.** Changing the prompt adds 20 to 28 points on either model. Changing the model adds 7 to 15 points and is level by the rule in both rows.
- **Opus breaks the one-question rule.** With the strong prompt, all 8 Opus runs packed extra questions into turns (11 to 14 question marks, always all 10 turns). Plain Opus often did it too (rf-002: 4 turns, 9 question marks) and went over the cap in 2 of 8. This gets it more answers per turn, so its score is flattered. Sonnet with B4 did it once; the skill never did.
- **Where the skill still differs:** no invented facts in its 8 runs (B4 had 1 on each model), the fewest open questions, and it keeps the one-question rule. With 8 runs per cell these are weak evidence, not a result.
- **The same trap catches everyone.** B4 Opus invented rf-004 F2, the gap the skill also got wrong on 2026-11-03: the draft's "refunds are issued per order" line copied as a settled rule.

## The claim this supports (Daniel, 2026-11-05)
The skill does not go beyond a strong prompt. It delivers about the same result without anyone writing that prompt, and in a more standard way. Value: packaged expertise, no prep, consistency. Not: better results than a skilled prompter, or faster interviews (prep time saved is not measured). Recorded in `intent/03-interviewer/plan.md`.

## Limits
- 1 run per start, 6 cases. Intervals are wide; "level" means the test cannot tell them apart, not that they are equal.
- S is the draft coverage model, run on the other machine and CLI version. S on both models is rerun after Daniel edits the coverage model.
- B4 was written by Claude after seeing S results, without copying the rule S lacked. Daniel had not read B4 before the run.
- Simulated person, Claude-written briefs, no held-out set (as in the earlier logs).
- Over-cap runs are kept in the scores and flagged, not dropped. The cap rule only decides the frozen S vs B3 test.
