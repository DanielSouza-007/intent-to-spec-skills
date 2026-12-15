# Increment 1 intent: evaluation kit and runner

Status: ACCEPTED 2026-10-28 by Daniel ("Looks right"). Drafted by Claude from Daniel's decisions. The open questions below are settled in the plan review.
Tickets: #2 (evaluation kit), #13 (test runner).
Follows: intent/00-umbrella/intent.md (not published).

## Problem
Every skill in this project must be validated and stress tested (must-have). Today there is no way to score one. Without a score, "the skill works" is an opinion. Lab research also shows that small, run-once, loosely graded tests prove little, and that graders are the weakest part.

## Proposed outcome
A shared kit that can score any skill that checks a document, plus a baseline: how well plain Claude, with no skill, finds the planted problems. The next increment (the detector) has to beat that number.

What done looks like:
- A set of generic refund-request documents. Each has flaws planted on purpose and an answer key.
- A runner that feeds each document to Claude through the CLI, several times, in a clean setting, and saves the results.
- A scoring method that reports how many planted flaws were found, how many false alarms were raised, and how steady the results are across runs.
- A baseline score for plain Claude, recorded in a results log.
- A short demo video showing a flawed document, the flags, and the score. (Skipped 2026-10-28; one video will show the detector against the baseline.)

## Affected users and systems
- User now: Daniel, as the builder who needs to trust his own skills.
- Later users: anyone reading the portfolio who wants to see that the skills were tested, not just shown.
- Systems: the `evals/` folder, a Python runner, the Claude CLI in non-interactive mode, a results log.

## Constraints
- Free. Runs use the existing subscription. Check the number of runs against usage limits.
- Generic fictional store. No employer material. No real customer data.
- Answer keys are written before the first run and are not changed to improve a score. Any change is logged with the reason.
- Some cases are held out: frozen, kept outside the repo with only hashes committed, never used to tune anything, run only at the end of the next increment.
- Scores report recall with its uncertainty, and precision over all flags, not accuracy alone.
- The rule for what counts as "beating" a baseline is set before the first run (see the plan). A null result is reported.
- Scores show ability on planted flaws, not proven business value. The write-up must say so.

## Not in scope
- Building any skill, including the detector.
- CI or automatic runs.
- Real company documents.

## Open questions
- Which model to pin for runs, and how to record the harness version.
- Number of repeat runs per case (proposal: 3). Check against usage limits.
- Whether a judge model is needed at all, or deterministic matching is enough. A judge from another model family may conflict with the free-only rule.
- Where results are stored, and which are committed (proposal: summaries committed, raw output ignored).
- How many planted flaws are enough to trust a score. Settled in the plan: at least 30, with intervals from resampling documents. If flaws were independent, 30 flaws near 50% recall gives about plus or minus 18 points. Clustering in 6 documents makes it closer to plus or minus 24.
