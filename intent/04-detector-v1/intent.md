# Increment 4 intent: missing-information detector v1

Status: ACCEPTED 2026-11-02 by Daniel (plan mode approval). Drafted by Claude from the 2026-11-02 discussion with Daniel and the v0 result. Later changes are logged here with a date and a reason.
Ticket: #30. Follows: `intent/02-detector/`, `docs/detector-writeup.md`.

## Problem
Detector v0 was level with a strong prompt (recall 0.731 against 0.713 at 6 flags, interval crossing zero). That does not justify a skill. It also gives no one-line answer on whether a document is ready, and it never says what it cannot judge. Given an essay or a false but tidy document, it applies its method anyway and looks confident.

## Evidence
- Verified primary: v0 results in `evals/results/2026-10-28-detector-log.md`.
- Forecast: the behaviour on non-requirement and false documents is read from the skill text and has not been tested yet.

## Proposed outcome
- The skill must do better than both a strong prompt and a fixed question bank, not just match them (Daniel). Measured as recall at 6 flags, by the rule in the plan.
- Every output starts with a dry verdict and summary: not ready, ready with questions, ready, or not a requirement. The verdict follows a fixed rule from the flags. There are no percentages.
- A text that is not a requirement, intent or spec is named as such, and the skill stops.
- Every output states that it did not check whether claims are true, whether numbers add up, or whether this is the right thing to build.
- When a person is present: a few confirmations before ranking, and an answers summary after the person replies. No rewrite.

## Affected users and systems
- Users: anyone who hands a requirement to an AI agent.
- Systems: `skills/missing-info-detector/`, the evaluation kit, the Claude CLI.

## Constraints
- Free. Same model and runner as v0. v0 and the baselines are frozen.
- 7 flaw types and the 6-flag budget stay.
- Fictional documents only. No legal or financial advice.

## Not in scope
- Rewriting the document.
- Accounting or arithmetic checks (a different skill).
- Judging whether claims are true.
- The interviewer (#4).
- Trigger tests and tests with real people.
- The interviewer template gap and the glossary (parked).

## Open questions
- None blocking. The question bank and the two new cases need Daniel's approval (plan checkpoints). (owner: Daniel)

## Decisions so far
- 2026-11-02: Measure is recall at 6 flags plus guards, chosen by Claude at Daniel's request (Daniel).
- 2026-11-02: No risk percentages; a verdict from a fixed rule instead (Daniel and Claude).
