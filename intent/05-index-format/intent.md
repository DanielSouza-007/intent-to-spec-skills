# Increment 5 intent: index format for intent.md

Status: DECIDED 2026-11-06 by Daniel ("Accept option A", `docs/index-format.md:3`); ticket #43 closed. Was marked DRAFT until 2026-11-11 (#58). Drafted by Claude on 2026-11-06 from ticket #43 and Daniel's words in the session that opened it. Later changes are logged here with a date and a reason.
Ticket: #43. Follows: `intent/TEMPLATE.md` (v0, ticket #26), `intent/03-interviewer/`.

## Problem
`intent.md` is read by people today. The later skills (#5 acceptance criteria, #6 decision log and readiness gate, #7 spec generator) will read it too, and they need to point at its parts: "this criterion covers outcome 2", "this decision answers open question 3". Template v0 has no stable names for its items, and its header is free text. Each later skill would invent its own way to refer to items, and references would break when a list is reordered.

Daniel: "Let's work on the index format... Make sure it follows good practices and standards. Maybe we do need a ticket just to record the findings and decisions."

## Proposed outcome
- A findings note in `docs/` with 3 to 4 options, trade-offs, evidence strength on every source, and one recommendation.
- Daniel's decision recorded in his words, in the note and on #43.
- If accepted: template v1 carries the index; the interviewer writes it; offline checks pass; the frozen interviewer score is not moved, or a rerun is proposed first.

## Affected users and systems
- Users: Daniel and anyone who writes an intent by hand; the interviewer, which writes it; #5, #6 and #7, which will read it.
- Systems: `intent/TEMPLATE.md`, `skills/intent-interviewer/SKILL.md`, the interview prompts that embed the template (`evals/prompts/interview-*.md` via the runner).

## Constraints
- Kept light. Daniel rejected several tickets for this; one analysis ticket only.
- Follows good practice and established standards where they exist.
- One file a person can read and edit in any editor and on GitHub.
- Vertical slice: no parser, schema file or shared library unless a skill cannot work without it.
- Free. No quota spent on eval runs without asking. The interviewer v1 score is frozen; a format change makes a new version.
- Do not touch `evals/results/` or the runner while another session runs an eval.

## Not in scope
- Building #5, #6, #7.
- A sidecar index file, unless the research shows a strong reason.
- Changing the existing intent files in intent/00 (not published) to intent/04 (not published) (they stay v0).

## Open questions
- Which option, if any, becomes template v1. (owner: Daniel)
- Whether a confirming rerun of the interviewer is worth the quota. (owner: Daniel, after the score check)
