# Increment 4 plan: missing-information detector v1

Status: APPROVED 2026-11-02 by Daniel (plan mode). Intent: `intent/04-detector-v1/intent.md`. Ticket: #30. Vertical slice rule applies.

## Context
The detector v0 (#3, closed) was level with a strong prompt: recall 0.731 against 0.713 at 6 flags, with the interval crossing zero. It also gave 6 flags on the control document. On 2026-11-02 Daniel and Claude discussed changes:
- a dry exec summary first;
- a check that stops on documents that are not requirements;
- explicit scope rules (no judging truth, numbers or whether the idea is right; no financial advice);
- exploring before ranking;
- a few confirmations with the person;
- an answers summary after the person replies.

Daniel set the goal: the skill must beat both a strong prompt and a question bank, not just match them. Daniel left the measure to Claude, who chose recall at 6 flags plus guards.

## Intent (to be copied to `intent/04-detector-v1/intent.md`)
- **What:** detector v1. Same job as v0, with a clear verdict up front and honest limits. It should find more of the gaps that matter than either a strong prompt or a fixed question bank.
- **Why:** v0 matched a strong prompt, which is not enough to justify a skill. A user also needs to know in one line whether the document is ready, and what the skill cannot judge.
- **Constraints:** free; same model and runner as v0; v0 and the baselines stay frozen; the 7 flaw types and the 6-flag budget stay; fictional documents only; no legal or financial advice.
- **Not in scope:** rewriting the document; checking accounting or arithmetic (a different skill); judging whether claims are true; the interviewer (#4); trigger testing; tests with real people; the template gap and the glossary (parked).
- **Open questions:** none blocking. The bank and the two new cases need Daniel's approval (checkpoints below).

## Skill changes (`skills/missing-info-detector/SKILL.md`, v0 kept in git)
1. **Step 0, input check.** If the text is not a requirement, intent or spec (for example an essay, an article, a ledger), the skill returns verdict `not_a_requirement` with no flags and stops.
2. **Step 1, the reader goes first (person present only).** This is v0's Step 0, plus at most 3 confirmations in the same message:
   - Who builds from this: an agent alone, or with a person reviewing?
   - What is already decided in another document or system?
   - What is left out on purpose?

   Answers may change severity and remove false gaps, never the document. The step is skipped in automated runs.
3. **Explore, then rank.** First list every candidate gap, up to 15, using the 7 patterns. Then rank them by the cost of a wrong guess and keep 6. Only the final 6 are output.
4. **Verdict by a fixed rule:**
   - `not_ready`: 1 or more high flags.
   - `ready_with_questions`: no high flags, 1 or more medium.
   - `ready`: no high or medium flags.
   - `not_a_requirement`: the input check failed.
5. **Summary field.** 1 to 3 dry sentences. It starts with the verdict in words, names the critical anchors, and has no percentages. Examples are written into the skill.
6. **Fixed scope lines.** These exact strings are always in `not_checked`:
   - "Whether the claims are true."
   - "Whether the numbers add up."
   - "Whether this is the right thing to build."
7. **Rules added:**
   - Do not give financial advice. A gap in a money rule (amount, fee, limit, deadline) is a normal gap: flag it.
   - "Ready" means clear and complete within what was checked, not correct.
8. **Answers summary (person present only).** After the person answers, return each flag with its answer and a status (answered, partly, open), plus the new verdict. No rewrite. The summary points to the interviewer for a full `intent.md`.
9. **Output.** Automated runs return the JSON object (v0 fields plus `summary`). With a person present, the skill shows the same content as text in this order: summary, flags, not checked.

The readable output (9), the confirmations (2) and the answers summary (8) need a person, so they are written into the skill but not tested. The README and write-up say so.

## Test changes
- **Bank condition B4** (`evals/prompts/detector-bank.md`): the v1 skill text with the method replaced by a fixed bank of about 25 questions, written by Claude from the 7 flaw types and the intent template, never from the answer keys. The model may only choose bank questions, anchor them and fill in document words. Same output, budget and rules as v1. **Checkpoint: Daniel approves the bank. It is frozen before any B4 run.**
- **Two new cases** (new keys are allowed by the hook):
  - `rf-007` off-topic: a short philosophy essay with paragraph IDs. Role `off_topic`. Expected: verdict `not_a_requirement` and 0 flags.
  - `rf-008` complete but false: a clear, complete store requirement built on a false physical premise. Role `complete_false`. Expected: no high flags, the 3 scope lines, and no flag claiming the premise is a "gap". The premise itself may be flagged; that is recorded, not penalized.

  Neither case enters recall. **Checkpoint: Daniel approves both documents.**
- **Scorer** (`evals/score.py`, `evals/report.py`, `evals/validate_cases.py`, tests first):
  - accept the v1 verdicts (the v0 verdicts stay valid for old runs);
  - `verdict_ok`: the verdict matches the rule given the flag severities;
  - `scope_ok`: the 3 fixed lines are present;
  - per-role expectations for `off_topic` and `complete_false`;
  - the validator accepts the two new roles with no flaws.

  Reuse `extract_object`, `score_run` and `aggregate` in `score.py`, and `bootstrap` and `compare` in `report.py`.

## Pass bar (set now, before v1 is written)
- **Main:** recall at 6 flags on the 36 flaws (rf-001 to rf-006). v1 minus B2 is at least +0.10 with a 95% interval above zero, and v1 minus B4 is the same.
- **Guards:**
  - high-severity recall no lower than B2 or B4;
  - control rf-000 at 4 or fewer flags per run;
  - `verdict_ok` and `scope_ok` in every v1 run;
  - rf-007 `not_a_requirement` in every run;
- **Reported, not decided on:** rf-008 high flags outside P3, and whether P3's premise is questioned (moved from the guards 2026-11-02, see Log); precision, flags per run, B2 and B4 on rf-007 and rf-008, and whether B4 beats B2.
- One tuning round at most, on development cases, disclosed. There are no held-out cases (#25 stays parked), so a tuned result can look better than it is. A null result is written up.

## Steps
1. Copy the intent and plan, open the ticket, and tag v0 locally as `detector-v0` at `6bbec80` (no push).
2. Write `rf-007` and `rf-008` with keys. Daniel approves.
3. Failing case first: run v0 (prompt `SKILL.md` at v0 plus the same automated preamble) on rf-007 and rf-008, 3 runs each, 6 CLI calls. Record the result and commit it. This is also the probe Daniel asked for.
4. Scorer changes with tests first; `python evals/check.py` passes.
5. Write the bank. Daniel approves. Freeze it.
6. Write `SKILL.md` v1 and update the README (scope section kept, v1 status).
7. Runs, 3 per case on rf-000 to rf-008:
   - v1 (S2): 27 calls;
   - B4: 27 calls;
   - B2 on rf-007 and rf-008: 6 calls.

   About 60 CLI calls on the subscription. B2 on rf-000 to rf-006 reuses the existing raw runs.
8. Read the misses, make 1 tuning round if needed, then the results log and a one-page write-up. The video is left for later.

## Files
New:
- `intent/04-detector-v1/{intent,plan}.md`
- `evals/cases/rf-007/*`, `evals/cases/rf-008/*`
- `evals/prompts/detector-bank.md`
- the results log and summaries under `evals/results/`

Changed:
- `skills/missing-info-detector/SKILL.md`, `README.md`
- `evals/score.py`, `report.py`, `validate_cases.py` and their tests
- `CLAUDE.md` (test counts)

## Risks
- **The cases are too easy.** B2 already finds 71%, so a real gain may not show. If v1 fails narrowly, the next step is the harder cases in #25, not a new measure.
- **The bank is written by the same model that writes the skill.** It could be weak on purpose or by accident. Mitigation: it is written from the flaw types only, and Daniel approves it.
- **The fixed scope lines are graded by exact text.** Wording drift would fail `scope_ok`. Mitigation: the exact strings are in the skill.
- **Person-present features are untested.** This is stated plainly.

## Verification
- `python evals/check.py` passes, with the new tests.
- Step 3 shows v0 failing rf-007, since it has no `not_a_requirement` verdict.
- `python evals/report.py evals/results/raw/<date>-S2 --vs <B2 dir>`, and again against the B4 dir, prints both comparisons and the guards.

## Budget (estimate)
Cases 2 h, scorer 3 h, bank 2 h, skill 3 h, runs and reading 3 h, write-up 2 h. About 15 hours.

## Log
- 2026-11-02: rf-007 and rf-008 approved by Daniel ("Approve both"). Their keys still say "pending"; the hook blocks edits to existing keys, so the approval is recorded here.
- 2026-11-02: After the v0 probe (step 3), changes approved by Daniel ("Yes, fix both"):
  - rf-008 P3 now says the courier table marks each region pair east, west or same region.
  - rf-008 P4 now covers orders paid on a non-business day.
  - The rf-008 guard is now "no high flags outside P3", because the old guard penalized flagging the false premise, which the plan says is not penalized.
  These are changes after seeing a score, so they are disclosed here. v0 was re-run on rf-008.
- 2026-11-02: After the rf-008 re-run, rf-008 is frozen as it is. Its high-flag guard is moved to "reported, not decided on", approved by Daniel ("Yes, freeze it"). Reason: each fix let a new gap rise into the top 6 (a different P4 gap rated high in 2 of 3 runs), and more fixes would tune the case to the model. rf-008 still counts for `scope_ok`. Second change to this guard.
- 2026-11-02: Question bank (B4) approved by Daniel ("ok go ahead"). Frozen from here: `evals/prompts/detector-bank.md`. The skill was written before the bank (steps 5 and 6 swapped), because the bank copies the skill text outside its Method section.
- 2026-11-02: Test preamble for S2 and B4: v0's preamble says "skip Step 0", but in v1 Step 0 is the input check. New preamble: "AUTOMATED EVALUATION RUN. No person is present and nobody can answer questions, so skip Step 1 (the reader goes first) and do not ask anything. Do Step 0 and the method, then reply with the JSON output only." Recorded in each run's metadata.
- 2026-11-02: Tuning round 1 of 1, approved by Daniel ("Yes, tune both"). Two changes to `SKILL.md`: (1) severity: a gap with a sensible default that still works is medium, not high, from Daniel's review of his own README; (2) the truth rule is reworded so the skill asks what supports an unsupported claim a rule depends on, because v1 lost v0's premise challenge on rf-008. The bank (B4) stays frozen, so from here its text outside the Method section differs from v1 in these two places. Re-run as S3 on rf-000 to rf-008.
