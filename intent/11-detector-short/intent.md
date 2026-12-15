---
id: 11-detector-short
status: accepted
owner: Daniel
template: v1
---
# Intent: missing-info-detector, a short version against the current one

History: Drafted by Claude on 2026-12-01 from ticket #134, its proposal comment, the audit docs/research/skill-audit-2026-11-30.md (not published) and Daniel's words in the session. No interview. Changed 2026-12-01: Q1 to Q4 settled by Daniel in the plan review (D1 to D4). Status corrected 2026-12-10: Daniel accepted the plan and adopted the result on 2026-12-01 (D1 to D7); the file still said draft.
Ticket: #134. Follows: `intent/04-detector-v1/` (v1, tuned as S3), the "Keeping skills lean" rules in `CLAUDE.md`.

## Problem
Daniel: "We worked on several skills recently and we drifted in many of them." The detector is about 1,300 words. Its own tests show it is level with a strong prompt and with a fixed bank on finding gaps. Its gains are the input check, the verdict rule and the scope lines, which are short rules, not the method. Text that no run has shown to help still loads on every run: the person-present Step 1, the answers summary and the long list of gap patterns. Nobody has checked whether the description makes the skill fire on its own.

## Evidence
- Recall at 6 flags: skill (S3) 0.713, strong prompt 0.713, bank 0.750, difference not significant. Verified primary, `evals/results/2026-11-02-detector-v1-log.md`.
- Essay rejected 3 of 3 (strong prompt 0 of 3), verdict by the rule and scope lines 27 of 27, premise questioned on rf-008 3 of 3 after tuning. Verified primary, same log.
- Listing up to 15 candidates first did not change which 6 gaps survive. Verified primary, one comparison (S2), same log.
- Step 1 and the answers summary were never run. Verified primary (no run exists).
- That a short version keeps the gains: forecast (Claude). The bank prompt got them from the shared text alone.

## Proposed outcome
- O1: A short `SKILL.md` of at most 400 words, or a written reason why the current one stays.
- O2: Both versions run side by side on the 9 existing cases, 3 runs each, same model, same preamble, same CLI. The README shows the result against the pass rule set before the runs.
- O3: At least one removal test: a section deleted, rerun, kept out if the score holds.
- O4: A decision on Step 1 and the answers summary, recorded with its reason.
- O5: A trigger test of the description: about 20 queries, half near-misses, with the skill installed, not pasted in. Result in the README.
- O6: The README shows the word count and scores before and after.

## Affected users and systems
- Users: Daniel, and anyone who installs the skill.
- Systems: `skills/missing-info-detector/`, `evals/runner.py`, `evals/report.py`, `evals/score.py`, cases rf-000 to rf-008, the Claude CLI on Daniel's subscription.

## Constraints
- C1: Free. Runs use the subscription only. About 110 CLI calls in total.
- C2: The 9 cases and their keys stay as they are (hook, repo rule).
- C3: A rule that stays in the short version names the run it fixes (CLAUDE.md, "Keeping skills lean").
- C4: Sonnet 5.5 at the CLI default effort, as in v1, so the result compares with the old log.
- C5: No global instruction file reaches the eval calls. Checked 2026-12-01 on this Mac: none exists, and a call with the runner's flags received none.

## Not in scope
- N1: New cases, longer or real documents (goes to: #25).
- N2: Raising recall above the strong prompt. This is a cut, not a new method.
- N3: Testing the person-present mode, if Q1 keeps it (goes to: a later ticket).

## Open questions
- Q1: Step 1 and the answers summary: cut them, or keep them and test them? Settled: D1.
- Q2: Pass rule for keeping the short version. Settled: D2.
- Q3: The trigger test needs a small new script. Build it here, or in a ticket of its own that #130 and #132 then reuse? Settled: D3.
- Q4: The repo routine asks for a failing eval case before a fix. This is a cut, not a fix, so no new case is planned; the "failing" measure is the word count and the untested text. Agree? Settled: D4.

## Decisions so far
- D1: 2026-12-01: cut Step 1 and the answers summary from the skill; the README says they were removed untested (Daniel, "Cut").
- D2: 2026-12-01: pass rule as in plan P3 (Daniel, "Accept as drafted").
- D3: 2026-12-01: build the trigger test script inside this ticket (Daniel, "Inside #134").
- D4: 2026-12-01: no new eval case; the 9 existing cases with an S3 rerun as baseline (Daniel, "Agree, no new case").
- D5: 2026-12-01: the recall line of the pass rule (plan P3) reads on the mean: S5 minus S3 at least -0.05. The interval is reported, not a gate. Reason: S3 rerun against its own 2026-11-02 runs gave an interval of [-0.056, +0.102], so at 3 runs per case a lower-bound gate can fail an identical prompt (Daniel, "Mean must be ≥ -0.05").
- D6: 2026-12-01: S5b's high-severity recall, 28 of 30 against S3's 29 of 30 (different flaws missed, and S5 got 30 of 30), counts as noise. S5b passes plan P3; the README records it as a strict miss (Daniel, "Count it as noise, pass").
- D7: 2026-12-01: S5br (S5b without the Rules section, 365 words) becomes `SKILL.md`. The removal held on every line of plan P3; its over-cap rate (4 of 27 runs with more than 6 flags, S5b 1, S3 0) is listed as a known limit (Daniel, "S5br, 365 words").
