# Plan: missing-info-detector, short version (#134)

Status: reviewed 2026-12-01. Daniel accepted P3 as drafted and settled Q1 to Q4 (intent D1 to D4). Intent: `intent/11-detector-short/intent.md`. Nothing runs until this plan is reviewed.

## Context
The current skill (S3, 1,317 words) is level with a strong prompt and a bank on recall. Its gains are the input check, the verdict rule and the scope lines. This plan tests whether a version of at most 400 words keeps those gains, then tests the description's triggering.

## Plan choices (for Daniel to confirm, change or drop)
- P1: Labels. S3 is the current skill. S5 is the short version (S4 is skipped so it is not confused with the bank, B4). S5r is S5 with one section removed.
- P2: Both sides get the v1 preamble from `intent/04-detector-v1/plan.md` (log, 2026-11-02), word for word, so the only change is the skill text. If Q1 cuts Step 1, the preamble's "skip Step 1" has nothing to point at. That is harmless and keeps the comparison clean.
- P3: Pass rule, set before S5 is written. S5 replaces S3 if all hold:
  - recall at 6 flags: S5 minus S3 not below -0.05, by the paired interval from `report.py --vs`;
  - high-severity recall: not lower than S3;
  - verdict by the rule and scope lines: 27 of 27;
  - rf-007 (essay) `not_a_requirement`: 3 of 3;
  - rf-008: the premise questioned in at least 2 of 3 runs (S3 got 3 of 3; read by hand).
  If one fails, add back only the S3 text that targets that failure, rerun that part, and say so.
- P4: Rerun S3 now, not only reuse the 2026-11-02 runs. The CLI has changed since (now 2.1.318). The old S3 runs serve as a drift check: if new S3 differs from old S3 by more than 0.05 in recall, say so.
- P5: S5 content, from the ticket's proposal (about 350 words):
  - Step 0, not a requirement, then stop. Why: essay rejected 3 of 3, strong prompt 0 of 3.
  - Find the gaps an agent would most likely guess wrong. At most 6, ranked by the cost of a wrong guess. No pattern list, no "15 candidates first" (S2 showed it changed nothing).
  - The seven types and the severity rule with the sensible-default example, one line each. Why: the scorer reads the type, and the default example cut high ratings in tuning.
  - The truth rule as tuned (ask what supports an unsupported claim). Why: it brought back the rf-008 premise challenge.
  - The verdict rule and the JSON output, with the three fixed "not checked" lines and the reason (they keep "ready" from reading as "correct").
  - Step 1 and the answers summary: out (D1).
- P6: Removal test on S5: delete the Rules section (no rewrite, no legal or financial advice, no invented facts). It is the part with no run behind it. Keep it out if P3 still holds.
- P7: Trigger test. A small script `evals/trigger_test.py`: copies the skill into a temp project's `.claude/skills/`, sends each query with `claude -p --setting-sources project` and tools on, and reads the stream for a Skill call to `missing-info-detector`. 20 queries: 10 should trigger, 10 near-misses (the ticket's three plus intent-interviewer, skill-brief and pii-sanitizer requests). 1 run each at first. Queries in `evals/triggers/missing-info-detector.json`, written before the run. Description rewritten after the first result, not before, so the first result is a baseline.
- P8: `runner.py` looks for the CLI only in the Windows VS Code folder. Add a fallback to `claude` on the PATH. Tiny change, the call flags stay the same.

## Steps
1. Commit intent and plan (after review).
2. P8: CLI fallback in `runner.py`. Run `python evals/check.py`.
3. Snapshot S3 as `evals/prompts/detector-S3.md` (frozen copy, so the skill can change).
4. Run S3: 9 cases x 3 runs = 27 calls. Drift check against the 2026-11-02 S3.
5. Write S5 as `evals/prompts/detector-S5.md`. Run 27 calls. Compare with `report.py --vs`. Read rf-008 by hand.
6. Removal test S5r: 27 calls.
7. Trigger test: 20 calls, more if the description changes.
8. If S5 or S5r passes: it becomes `SKILL.md`. Update README: word counts, evidence table, Step 1 decision, triggering. Log in evals/results/2026-12-xx-detector-short-log.md (not published).

## Budget
About 81 eval calls plus 20 to 40 trigger calls. Free on the subscription.

## Risks
- The CLI sign-in on this Mac ends by 2026-12-03 (warning on every call). Daniel renews with `claude auth login` before step 4.
- Recall at 6 flags is noisy at 3 runs per case. A real loss under 0.05 will not show.
- The cases are short, synthetic and written by Claude. A short skill passing here says nothing about long real documents (#25).
- The trigger test depends on how the CLI exposes skill calls in its output. If it does not, step 7 stops and reports why.

## Verification
- `python evals/check.py` passes after each code change.
- Every run folder has one answer and one metadata file per run.
- The README numbers trace to summary files named in the log.

## Log
- 2026-12-01: S3 rerun, drift +0.028 against 2026-11-02 (P4 holds).
- 2026-12-01: S5 broke the 6-flag cap in 8 of 27 runs. S3's output line "at most 6" added back as S5b (P3, add back only what targets the failure).
- 2026-12-01: recall rule read on the mean (D5); S5b high-severity 28 of 30 counted as noise (D6).
- 2026-12-01: removal test on S5b rather than S5, because S5b was the candidate by then. S5br passed and is now `SKILL.md` (D7).
- 2026-12-01: trigger baseline 10 of 10 and 0 of 10; description unchanged (P7).
- Results: `evals/results/2026-12-01-detector-short-log.md`.
