# Increment 1 plan: evaluation kit and runner

Status: APPROVED 2026-10-28 by Daniel, version 2, after a stress test by a second Claude session. Daniel can overrule any decision. Changes after this date are logged at the bottom.
Intent: `intent/01-evaluation-kit/intent.md`. Tickets: #2, #13.

## Closing note (2026-10-28): increment 1 finished at reduced scope
Done: steps 1 to 8 and 10 (short form). 7 cases (6 flawed, 36 planted flaws, and 1 control), scorer with tests, runner, validator, report script, B1 and B2 baselines (21 runs each) scored under the pre-set rule. Results and findings: `evals/results/2026-10-28-baseline-log.md`.
Parked on purpose (Daniel, 2026-10-28: do not build more tests before it is clear what is being built): the two held-out cases and their hashes (step 9), a human-authored case, and the choice of primary metric for the skill comparison. The baselines showed that the pre-set measure (10 flags, strict type matching) is near its ceiling and that a smaller flag budget may discriminate better. That decision belongs in the detector's plan, where the goal of the skill sets the metric. It is disclosed there as a change made after seeing the baselines.
Skipped: the increment 1 demo video. One video will show the detector against the baseline.

## Approach in one paragraph
Write the answer keys first, then the documents. Build the smallest runner that runs one document N times in a clean folder and saves the output. Score deterministically by matching each flag to a planted flaw. Run two baselines (a plain prompt and a strong prompt) and record the scores with their uncertainty. Set the decision rule before the first run. Nothing is tuned against the results.

## Decisions (2026-10-28)
1. **Model:** pin one explicit model ID for all runs: `claude-sonnet-5-5`. Step 3 checks whether it is a fixed snapshot or a moving alias. If it is an alias, record the date of every run and treat a model change as a new baseline.
2. **Repeats:** 3 runs per case per condition. About 21 calls per condition. Raise only if usage allows and a decision needs a narrower interval.
3. **Judge model:** none in this increment. Deterministic matching only.
4. **Results storage:** summaries committed under `evals/results/`. Raw run output is ignored under `evals/results/raw/`.
5. **Case set:** 6 development cases with at least 30 planted flaws, 1 clean control, 2 held-out cases (about 10 flaws).
6. **Cut line B stands.** The kit scores checker-shaped skills. The interviewer (#4), the criteria writer (#5) and the human half of the gate (#6) need their own evaluation methods, designed in their own increments. Their hours are added then.

## Case format
One folder per case under `evals/cases/<id>/`:
- `document.md`: a fictional online-store refund-request document with numbered paragraphs (P1, P2, ...).
- `answer-key.json`: for each planted flaw: an ID, a list of accepted anchors, a list of accepted types, a severity, and a one-line description of what a valid flag says.
- Flaw types (start list): missing actor, undefined edge case, ambiguous term, untestable criterion, missing success measure, contradiction, hidden assumption.
- Accepted anchors: for a flaw inside a paragraph, that paragraph. For an omission (something that should be there and is not), the paragraph where it belongs plus `DOC` for a document-level flag.
- "Clean traps": paragraphs that look odd but are fine.
- Legal and compliance flags are out of scope. No flaw is planted for them. Such flags are listed separately and not counted as hits.
- Authorship: Daniel chose not to write a case himself (2026-10-28). `rf-003` was written by Claude Opus 5.5 in a separate session, from a fixed prompt, with no access to the other cases. That is weaker than human authorship, and the same model family as the tested model, though a different model from the one that drafted the other cases. No case is human-authored yet. A human-written held-out case stays a candidate. Scores are reported split by authorship (`ai-drafted` and `ai-other-model`).

## Held-out cases
- Documents and answer keys live outside the repo, in a private folder. Only their SHA-256 hashes are committed, in evals/heldout.sha256 (not published).
- They are not opened while a skill is being built. They are run once, at the end of the detector increment, against both baselines and the skill.
- With about 10 flaws, the interval is about plus or minus 31 points. They are a sanity check against overfitting, not a confirmation.

## Matching and scoring
- The prompt asks for at most 10 flags per document, in a fixed format: an anchor (paragraph ID or `DOC`), a type and a question. The same cap applies to every condition.
- A flag matches a flaw if its anchor is in the flaw's accepted anchors and its type is in the accepted types. One flag matches at most one flaw. A flaw counts as found if any flag matches it.
- Every flag that matches no flaw is counted. Reported per condition: recall, precision over all flags, flags per document, false alarms on clean traps and the control, recall by flaw severity, and spread across runs. (Flags carry no severity, so "severity match" became "recall by severity".)
- Aggregation across runs: per flaw, the share of its 3 runs where it was found. Overall recall is the mean over flaws.
- Adjudication: for a sample of documents, read the unmatched flags. A true problem that was not planted is logged as a "valid extra" and reported separately. The answer key is not changed afterward to raise a score.
- Uncertainty: flaws are clustered in documents, so intervals come from resampling documents (a cluster bootstrap), not from a simple formula. With 6 documents they will be wide. Report them as they are.
- Comparison of two conditions on the same flaws is paired, per flaw.

## Decision rule (set before the first run)
A skill beats a baseline only if all hold, at the same flag cap: the paired recall difference is at least 10 points, the 95% interval of the difference excludes zero, and flags per document are not higher than the baseline's. If the rule fails, we report that. A null result goes into the write-up.

## Baselines
- **B1, plain:** "List what is missing, unclear or contradictory in this document", plus the output format and the flag cap.
- **B2, strong:** the same output format and cap, plus the flaw-type list, plus the instruction to use `DOC` for omissions. This is a strong prompt with no skill.
- Both prompts name the seven flaw types, because scoring needs them. B2 adds one-line definitions of each type, guidance on where to anchor omissions and contradictions, and "do not flag clear paragraphs". So the B2 minus B1 gap shows what definitions and anchoring guidance buy.
- A skill is judged against B2. The gap between B2 and B1 shows how much the flaw-type list alone buys.
- Both prompts are committed before the first run and not edited afterward.

## Run protocol
- Each run starts in a fresh empty temp folder, so no repository hooks or files load.
- Model and CLI version are written into every result.
- Tools are switched off, so the model only reads the document text.
- Raw output is saved per run. A retry is recorded, never silent.

## Steps, in order
1. Fix the flaw-type list, severity scale and anchor rules (short note in `evals/README.md`).
2. Confirm the CLI facts: whether the model ID is a snapshot or an alias, what output shape the runner can parse, and how a skill would load under the clean-run flags. Record any difference from real use as a known limit.
3. Write the matcher and scorer. Pilot them by hand on one case: write its key, run it, check by eye that every hit and miss is scored right. Fix the rules before writing the other cases.
4. Write the answer keys and clean traps for the other development cases and the control, then the document text. Claude (Sonnet 5.5) proposes flaw lists and drafts most documents; Daniel approves the lists. `rf-003` came from another model (see Case format).
5. Write the runner: find the CLI by pattern, run one document N times in a temp folder, save JSON.
6. Commit the failing state: keys and scorer, no results. Check the scorer on a hand-made perfect output (recall 1.0) and an empty output (recall 0.0).
7. Run B1 and B2 on the development cases and the control. Record the scores and a short log.
8. Read the transcripts of a sample of misses and unmatched flags. Log what the baselines miss and why.
9. Write and hash the 2 held-out cases. Move them outside the repo.
10. Write `evals/README.md`: format, scoring, decision rule, limits.
11. Record a short demo video.

## Files created
`evals/README.md`, `evals/cases/<id>/document.md`, `evals/cases/<id>/answer-key.json`, `evals/runner.py`, `evals/score.py`, `evals/prompts/baseline-plain.md`, `evals/prompts/baseline-strong.md`, evals/heldout.sha256 (not published), `evals/results/` (summaries committed, `raw/` ignored).

## Risks
- Planted flaws look artificial and are easy to find. Mitigation: mix subtle and obvious flaws, mix authorship, report that the score is for planted flaws only.
- Claude-written documents may be easier for Claude. Mitigation: human-authored cases and split reporting.
- The matcher penalizes correct flags with an unlisted anchor. Mitigation: the pilot, the adjudication log and transcript sampling.
- Case authoring takes longer than expected. This is the main cost.
- Usage limits may cap repeat runs.

## Budget (my estimate, not measured)
| Item | Hours |
|---|---|
| CLI checks, runner | 6 |
| Matcher, scorer and pilot | 6 |
| Cases and keys (8 documents) | 18 |
| Baseline runs, adjudication and miss analysis | 5 |
| README | 2 |
| Video | 3 |
| Total | about 40 (range 35 to 50) |

## Done when
- At least 6 development cases, 1 control and 2 held-out cases exist with frozen keys, and the held-out files are outside the repo with hashes committed.
- The scorer passes the perfect-output and empty-output checks.
- B1 and B2 are scored over 3 runs with recall, precision, flags per document, cluster-bootstrap intervals and a log of what they miss.
- `evals/README.md` documents the format, scoring, decision rule and limits.
- A demo video exists.
- Tickets #2 and #13 are updated and closed.

## Progress (2026-10-28)
- Step 4 partly done: dev cases `rf-001` (pilot), `rf-002`, `rf-004`, `rf-005`, `rf-006` and the control `rf-000` are written and validated (`python evals/validate_cases.py`): 30 planted flaws, 6 flaws per case. Flaw lists were proposed by Claude and approved by Daniel, which is less independent than Daniel writing them; the human-authored cases offset that.
- `rf-003` received from Claude Opus 5.5 (separate session). Added with 6 flaws and one trap, for 36 planted flaws across 6 flawed development cases. Daniel approved its flaw list on 2026-10-28. Review notes: the key is sound; P9 (store credit swapped in with no customer consent and no named decider) is an unplanned problem to log as a valid extra if flagged. Still to write: the two held-out cases at step 9.
- Step 5 done: `evals/runner.py` runs a prompt plus a document N times in fresh temp folders with the clean-run flags, saves raw answers and a metadata file (model, CLI version, date, prompt hash). A throwaway smoke test passed end to end, including scoring. No development case has been run yet.
- Baseline prompts written: `evals/prompts/baseline-plain.md` (B1) and `baseline-strong.md` (B2). They freeze when committed, before the first baseline run.
- Next: write `rf-003` (Daniel), then step 6 (commit the failing state and run the scorer checks), then step 7 (baseline runs).

## CLI findings (checked 2026-10-28, step 2 done)
- Clean-run flags: fresh temp folder, `--tools ""`, `--setting-sources project`, `--no-session-persistence`, `--model claude-sonnet-5-5`. A test call with these returned the expected reply.
- `--bare` fails with "Not logged in" under a subscription login. Not used.
- `--output-format json` and `stream-json` returned plain text. The runner asks for a JSON block in the answer and parses it from the text.
- Project skills are not visible with tools off. The skill condition puts the skill text in the prompt. Known limit: it tests the instructions, not triggering.
- The model ID cannot be confirmed as a fixed snapshot. Every result records the CLI version, model string and run date.
- No user-level hooks exist in `~/.claude/settings.json`.

## Change log
- 2026-10-28 step 2: CLI facts checked. Rules and flaw types written in `evals/README.md` (step 1).
- 2026-10-28 step 3 done: pilot case `rf-001` (6 planted flaws, 1 clean trap) drafted from Daniel's approved flaw list. Matcher and scorer in `evals/score.py`, with 9 hand-checked tests in `evals/test_score.py` (perfect output 1.0, empty output 0.0, mixed, cap, wrong anchor, aggregation, extraction). All pass. Still to build: cluster bootstrap and paired comparison (need several cases, step 7). Known limit: a flag that could match two flaws takes the first unfound one, in key order. An empty or unparseable run has no precision and is left out of the precision mean; parse failures are counted separately.
- 2026-10-28 v2: added omission anchors, all-flag counting and a flag cap, two baselines, a decision rule, held-out files outside the repo, mixed authorship, cluster-bootstrap intervals, a matcher pilot, CLI checks and a line-by-line budget. Source: stress test review.
