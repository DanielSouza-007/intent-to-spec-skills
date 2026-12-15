# Detector results log

Skill: `skills/missing-info-detector/SKILL.md`. Plan: `intent/02-detector/plan.md`. Measure: first 6 flags, strict then location matching, paired per flaw against B2, intervals from resampling documents. Model `claude-sonnet-5-5`, CLI 2.1.312, 3 runs per case, 7 development cases, 36 planted flaws. The measure was chosen after seeing the baselines.

## v0 (2026-10-28)

### S0: void (harness error)
17 of 21 runs asked the reader the human-first question (Step 0) and returned no findings. The skill says to skip Step 0 when no person is present, but the test prompt did not say that no person was present. Recall 0.176 measures nothing. The skill text was not changed.

### S1: same skill text, with an automated-run preamble
The preamble ("AUTOMATED EVALUATION RUN. No person is present ... skip Step 0 ...") is a test-input fix, recorded in each run's metadata. It is not a tuning round.

| | B2 strong prompt | S1 skill v0 |
|---|---|---|
| Recall at 6 flags | 0.713 (0.611 to 0.787) | 0.731 (0.620 to 0.815) |
| Recall, high severity | 1.000 | 0.967 |
| Recall, medium / low | 0.556 / 0.800 | 0.603 / 0.800 |
| Precision | 0.611 | 0.627 |
| Trap hits per flawed run | 0.06 | 0.39 |
| Flags on the control, per run | 6 | 6 (all three runs: verdict gaps_found) |
| Runs with a coverage statement | not applicable | 21 of 21 |
| Parse failures | 0 | 0 |

S1 minus B2, paired per flaw: +0.019, interval [-0.019, 0.046].

### Against the target
- Gain of at least 10 points with an interval excluding zero: **not met** (+1.9 points).
- Flags not higher than B2: met (6 and 6).
- Control returns 4 or fewer flags per run: **not met** (6 per run, all "gaps_found").
- Coverage statement in every run: **met** (21 of 21).
- No loss on high-severity flaws: **marginally not met** (0.967 against 1.000).

### What the outputs show (two runs read: rf-000 run 1, rf-002 run 1)
- On the control, the skill returns six genuine gaps, three marked high. The control has real gaps that were not planted, so the 4-flag threshold may not fit this document. The pre-set criterion is recorded as not met either way.
- The flaws never found are mostly omissions of a success measure (rf-001 F6, rf-002 F6, rf-005 F6, rf-006 F6 all 0.0). Ranking by cost of a wrong guess pushes those below six other flags.
- Other zero-rate misses: the printer or oversize-box gap and the tracking-number assumption in rf-002, and the fraud-score outage in rf-003. The same ones B2 missed.
- Only two runs were read. The other misses were not read.

### Reading
At 6 flags, skill v0 is level with the strong prompt on this measure. The ranking and filtering did not change which six gaps get through. What it adds, the coverage statement and the human-first step, is not what this measure scores.
