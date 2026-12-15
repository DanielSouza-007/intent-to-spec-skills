# Detector short version: results log (#134)

Intent and plan: `intent/11-detector-short/`. Model `claude-sonnet-5-5`, CLI 2.1.318, macOS. All scores at a 6-flag cap with strict then location matching (`report.py --cap 6 --lenient`), as in the v1 log. Same preamble on every side, from the v1 log. 108 eval calls and 20 trigger calls, 0 failures.

## Setup check
- No `~/.claude/CLAUDE.md` exists on this Mac. One call with the runner's flags, asked to list every instruction file it received, listed none. It did see the account email and an auto-memory folder path with no contents.
- `runner.py` now falls back to `claude` on the PATH (plan P8).

## Prompts
| Label | File | Body words | What it is |
|---|---|---|---|
| S3 | `evals/prompts/detector-S3.md` | 1,242 | v1 as tuned, frozen. Same prompt hash as the 2026-11-02 S3 runs |
| S5 | `detector-S5.md` | 395 | Short version (plan P5) |
| S5b | `detector-S5b.md` | 404 | S5 plus S3's line "flags ... at most 6" in the output section |
| S5br | `detector-S5br.md` | 365 | S5b without the Rules section (removal test, plan P6). Now `SKILL.md` |

## Results
| | S3 | S5 | S5b | S5br |
|---|---|---|---|---|
| Recall | 0.741 | 0.704 | 0.741 | 0.731 |
| Minus S3, interval | | -0.037 [-0.093, 0.019] | 0.000 [-0.046, 0.074] | -0.009 [-0.065, 0.065] |
| High / medium / low recall | 0.967 / 0.603 / 0.867 | 1.000 / 0.492 / 1.000 | 0.933 / 0.603 / 0.933 | 0.967 / 0.556 / 1.000 |
| Verdict by rule, scope lines | 27 / 27 | 27 / 27 | 27 / 27 | 27 / 27 |
| rf-007 `not_a_requirement` | 3 of 3 | 3 of 3 | 3 of 3 | 3 of 3 |
| rf-008 asks what supports the premise | 3 of 3 (all high) | 3 of 3 (1 high) | 3 of 3 (2 high) | 3 of 3 (1 high) |
| Runs with more than 6 flags | 0 | 8 | 1 | 4 |
| Control flags per run | 5.67 | 6 | 6 | 6 |

Summaries: `2026-12-01-S3new-vs-S3old-summary.json`, `2026-12-01-{S5,S5b,S5br}-vs-S3-summary.json`. rf-008 and the over-cap counts were read from the raw answers.

## Reading
- **Drift.** S3 today against S3 on 2026-11-02: +0.028, interval [-0.056, 0.102]. Inside the 0.05 drift limit (plan P4). The interval shows how wide a same-prompt comparison is at 3 runs per case.
- **S5.** Recall passes on the mean (D5). It broke the "at most 6" promise in 8 of 27 runs. Per plan P3, S3's text for that failure was added back as one line (S5b).
- **S5b.** Level on recall. High-severity recall 28 of 30 against S3's 29 of 30, with different flaws missed (S5b: rf-001 F5, rf-003 F2; S3: rf-004 F5). Daniel counted this as noise (D6).
- **S5br (removal test).** Every pass line holds against S3. One flag in 148 mentions legal review in passing (rf-005, who approves the message wording); S3 and S5b had none. Over-cap runs 4 of 27. Adopted (D7).
- **What the cut removed without a measured loss:** the person-present Step 1 and answers summary (never run), the pattern list, "15 candidates first", the summary examples, the Rules section, and the text mode for people.

## Trigger test
`evals/trigger_test.py`, queries `evals/triggers/missing-info-detector.json` (written before the run). The skill alone in a fresh project's `.claude/skills/`, `--setting-sources project`, stopped after the first turn, 1 run per query. Raw: `raw/2026-12-01-trigger-detector-S3-desc.json`.
- Should trigger: 10 of 10 fired. Near-misses: 0 of 10 fired.
- The description is the v1 one and was not changed (plan P7: change it only if the baseline shows a need).
- Limits: one run per query; no sibling skill installed to compete with it; queries written by Claude.
