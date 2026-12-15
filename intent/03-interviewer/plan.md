# Increment 3 plan: intent interviewer

Status: APPROVED 2026-10-31 by Daniel (plan mode). The open questions in the intent are settled as below. Daniel can overrule any decision. Vertical slice rule applies.
Intent: `intent/03-interviewer/intent.md`. Ticket: #4.

## Context
Intent accepted 2026-10-31 (`intent/03-interviewer/intent.md`). The interviewer starts from any input, works from gaps against a coverage model, asks one open question at a time (at most 10) and writes `intent.md` in `intent/TEMPLATE.md` format. The evaluation kit scores single documents, not conversations, so this increment needs its own test. This plan settles the three open questions and sets the pass bar before the skill is written. On approval, this plan is copied to `intent/03-interviewer/plan.md`.

## Decisions (Daniel can overrule any)
1. **Scoring: simulated person with a hidden brief.** Reuse the six flawed cases. Each planted flaw is a gap. A new `brief.json` per case gives the true answer to each gap, plus one "lead" fact the simulated person hints at once, unprompted. A good interviewer follows the hint; a scripted one does not.
2. **Cap: 10 questions.** The interview may stop earlier when no high-severity gap remains.
3. **Coverage model: Claude drafts, Daniel edits and owns it.** It lists what a complete intent must answer and why. No fixed questions. Faster for Daniel; ownership comes from his edits.

## Test design
- **Starting inputs (8):** the six draft documents `rf-001` to `rf-006`, plus a one-sentence idea for `rf-001` and `rf-004` that shares their brief.
- **Loop:** `interviewer turn -> simulated person turn`, repeated until the interviewer writes `intent.md` or hits the cap. Each turn is a fresh CLI call with the full transcript (no session state). The simulated person answers only what is asked, from the brief, and says "I don't know" outside it.
- **Judge per gap:** a third call classifies each gap in the final `intent.md` as `recovered` (correct fact from the brief), `open` (recorded as an open question), `invented` (a fact not in the input or transcript) or `missing`. Every `recovered` and `invented` label must carry a quote. A script checks that the quote really appears in `intent.md`. If it does not, the label becomes `missing`.
- **Conditions:** B0 writes `intent.md` from the input with no questions (one call, a floor). B3 is plain Claude with the template and the same 10-question rule (the fair baseline). S is the skill.
- **Runs:** 2 per input per condition. About 40 interviews, roughly 450 to 900 CLI calls on the subscription. Several hours of run time, spread over sessions. Free, but it uses quota.

## Pass bar (set before the skill is written)
- Recovered-gap share: the skill beats B3 by 10 points or more, with a 95% interval (resampling cases) that excludes zero.
- Invented facts: no more than B3.
- Questions: within the cap in every run.
- Every `intent.md` has the template's required sections (a script checks this).
- Reported, not decided on: lead-fact capture, `open` share, questions used, time per interview.
- A null or negative result goes in the write-up.

## Build steps
1. Copy this plan to `intent/03-interviewer/plan.md`.
2. Write the briefs `evals/interviews/<case>/brief.json` and the two one-sentence inputs. Daniel approves the briefs. Extend the answer-key hook so it also freezes `brief.json`.
3. `evals/interview_runner.py`: the loop. Reuses `find_cli`, `run_once` and `cli_version` from `evals/runner.py`. Saves the transcript and the final `intent.md` per run, plus metadata as `runner.py` does.
4. `evals/interview_score.py`: judge call, quote check, section check, summary. Reuses `bootstrap` from `evals/report.py`. Unit tests for the quote check and the section check. Add both to `evals/check.py`.
5. Prompts `evals/prompts/interview-B0.md`, `interview-B3.md`, `simulated-person.md`, `judge.md`. Frozen once the baselines run.
6. Failing case first (routine step 3): run B3 on 2 inputs to pilot the loop and record its numbers as the target.
7. Write the coverage model `skills/intent-interviewer/coverage-model.md` (Claude drafts, Daniel edits) and `SKILL.md` + README.
8. Run all conditions. At most 1 tuning round on 4 inputs, disclosed. The final score is on all 8.
9. Results log, one-page write-up, video, playbook metric (time to committed `intent.md`).

## Files
New: `intent/03-interviewer/plan.md`, `evals/interviews/*`, `evals/interview_runner.py`, `evals/interview_score.py`, `evals/test_interview_score.py`, four prompts, `skills/intent-interviewer/*`, results log, `docs/interviewer-writeup.md`.
Changed: `.claude/hooks/protect_answer_keys.py` (+ tests), `evals/check.py`, `CLAUDE.md` Commands.

## Risks
- **The simulated person is not a real person.** Too helpful or too passive. Mitigation: one fixed prompt, the same model for every role, limit stated in the write-up.
- **Judge bias.** Mitigation: the quote check, plus Daniel reads a sample of 6 judged runs.
- **The briefs are written after the cases.** The gaps are known, so the skill could be tuned to them. Mitigation: the coverage model is written from the template, not from the briefs; tuning is limited and disclosed.
- **Quota and run time.** Mitigation: pilot on 2 inputs first; the run count can drop to 1 per input if needed (disclosed).

## Budget (estimate)
Briefs 3 h, runner and scorer with tests 8 h, prompts and pilot 3 h, coverage model and skill 6 h, runs and analysis 5 h, write-up and video 5 h. About 30 hours, matching the ticket.

## Verification
- `python evals/check.py` passes, including the new scorer tests.
- Pilot: one full B3 interview saved with transcript, `intent.md`, judge labels and quotes. Daniel reads it.
- The hook blocks an edit to an existing `brief.json`.

## Changes after the pilot (2026-10-31, disclosed)
Pilot: B3 on `rf-001-doc` and `rf-004-idea`, 1 run each. Raw output in `evals/results/raw/2026-10-31-B3-pilot*` (not in git).
1. Judge prompt: it labelled "sale items cannot be swapped or refunded" as invented against "final sale items cannot be exchanged or refunded". Now judges meaning, not wording, and "invented" needs a contradiction.
2. Judge labels: added `partial` (some key details right, none wrong). Only `recovered` counts toward the score; `partial` is reported.
3. Simulated person: it volunteered a fact it was not asked about. The rule is now stricter. A small leak remains in pilot 2. It helps every condition equally, so it narrows differences. Stated as a limit.
4. Order: briefs were frozen after Daniel's approval, not before, so his edits could go in.
Pilot results are not used for the decision. The prompts are frozen from the full baseline run onward.

## Changes after the baseline audit (2026-10-31, disclosed)
Run 1 of the baselines (B3 0.208) was checked by a second judging, an agent audit of all 16 judgements and an agent code review. Changes, then both baselines rerun from scratch (run 2, B3 0.293):
1. Judge: "partial" needs a fact-specific detail, not just the topic. 3 votes per run, majority label; no majority counts as missing.
2. Scoring: idea starts leave out gaps that are draft contradictions (answer-key type `contradiction` only). rf-005's lead is excluded, because its frozen hint contradicts its fact. Briefs not changed.
3. Rule: both conditions must cover the same starts and run counts with all runs finished; at least 5 cases; the cap counts question marks and retries.
4. Code: a failed judge call is never cached; quote check needs 4 or more words and ignores bullets; section check accepts numbered, colon and `###` headings; reply markers count only at line start; one hash covers the filled prompts.
5. Hook: more write patterns caught. Known false positive: a shell command that reads a brief and writes any other file is blocked; run such scripts from a file.
Target for the skill now comes from run 2: recovered 0.393 or higher, invented 0.00.

## Change after the read of three runs (2026-11-02, disclosed)
A judge vote that leaves out a fact or gives it an unknown label is now a failed call and is retried, instead of counting that fact as missing. Approved by Daniel. The 3 affected baseline votes were judged again. Recovered share unchanged (B3 0.293); B3 lead 13 of 14, open 0.265. Detail in the baseline log.

## Decisions before the skill (2026-10-31)
Daniel accepted all six decisions in docs/interviewer-readiness.md (not published) ("All six: keep"): target 0.393, invented no higher than 0.00, 3-way judge split counts as missing, the two exclusions, Claude drafts the coverage model and Daniel edits it, one tuning round on 4 inputs with no held-out cases (disclosed).

## Added rivals after the first skill score (2026-11-05, disclosed)
Question from Daniel: does the skill beat a strong prompt and a stronger model, not just plain Claude? B3 is a plain 103-word prompt. In the detector increment, a strong prompt closed the gap the skill had over plain Claude. So a prompt x model grid is added after S was scored. Agreed with Daniel 2026-11-05.

| Prompt | Sonnet 5.5 | Opus 5.5 |
|---|---|---|
| B3 plain | have (2 runs) | new, 1 run |
| B4 strong | new, 1 run | new, 1 run |
| S skill | have (2 runs, draft coverage model) | after Daniel's coverage model edit |

- **B4** is `evals/prompts/interview-B4.md`, 265 words, written by Claude from general analyst practice: use the question budget, keep going after "I don't know", a one-line list of areas to check, do not invent. Not drawn from the briefs or the coverage model's wording. Claude had already read S transcripts, so a rule against copying unclear draft lines as fact was left out on purpose. Daniel did not read the text before the run; he reviews it afterwards.
- **Opus cells:** only the interviewer is Opus. The simulated person and the judge stay on Sonnet 5.5. New runner option `--person-model` (default unchanged).
- **1 run per start** to save quota (Daniel, 2026-11-05). New conditions are compared with run 1 only of the 2-run conditions (`interview_score.py --run 1`). The interval samples cases, so it widens only a little: S against B3 on run 1 only is +0.326 [0.255, 0.391], against +0.391 [0.341, 0.439] on both runs.
- **S is held** until Daniel has edited `coverage-model.md`. His edits change the S prompt, so S on both models is then run once on the final version (8 runs each). The three baselines do not use the coverage model, so their results stay valid.
- **Rule for reading the grid, set before the runs:** a prompt adds value over another prompt on the same model if it recovers 10 points or more with a 95% interval (by case) that excludes zero. Otherwise they are level. Invented facts are reported, but with 8 runs a rate is weak evidence either way. The frozen decision for S is still against B3.
- **Limits:** runs on this Mac use CLI 2.1.317; the earlier B3 and S runs used 2.1.312 on the other machine. Not rerun; stated as a limit. These rivals came after S results were seen, so the grid is reported, not used to change the frozen decision.

## Decision on what the skill claims (2026-11-05, Daniel)
After the grid: the skill is level with a strong prompt and clearly above a plain one. Daniel's reading, accepted as the skill's claim: "the skill will probably not go beyond [a strong prompt], but it will deliver good outputs in a more standard way." It packages expert prompting. A person with no time or skill to prepare a prompt gets about the result of one, the same way each time.
- Claimed: same quality as a strong prompt (level by the rule), well above a plain prompt, no prep and no prompt-writing skill needed, a consistent process (one question per turn, unknowns kept as open questions).
- Not claimed: better results than a strong prompt or a skilled prompter; faster interviews (the skill takes about twice as long as a plain prompt, because it asks more).
- Unmeasured: the prep time saved. Stated as an estimate, not a result. No real users have been tested.

## Decision to freeze the score (2026-11-05, Daniel)
Daniel will not edit the coverage model for now. He may revise it once the coding work is done. So no more runs in this increment.
- **Final score:** S on Sonnet, draft coverage model, 2 runs per start: recovered 0.685 against B3 0.293 (+0.391, interval 0.341 to 0.439). The recovered target (0.393) is met.
- **Invented facts:** 0.06 (1 in 16 runs, rf-004 F2). The 0.00 bar is **not met**. The tuning round is not used, so the fail is recorded as is. B4 Opus fell into the same trap on the same gap.
- **Coverage model:** the draft is accepted as v1, unchanged, so the shipped skill is the one that was scored. Its "Open for Daniel" questions stay open for v2.
- **Dropped:** S on Opus, and the rerun of S after an edit. A later edit of the coverage model is a new version with its own score.
- **Kept as they are:** B4 as the strong-prompt rival; over-cap Opus runs in the score, flagged.
- **Still owed on #4:** the write-up, one timed real interview with Daniel for the playbook metric (time from first conversation to committed `intent.md`), and the video (batched, does not block).
