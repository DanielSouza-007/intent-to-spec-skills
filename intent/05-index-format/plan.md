# Increment 5 plan: index format for intent.md

Status: DONE. Drafted 2026-11-06; the decision was made the same day (`docs/index-format.md:3`); ticket #43 closed. Was marked DRAFT until 2026-11-11 (#58). Intent: `intent/05-index-format/intent.md`. Ticket: #43. Vertical slice rule applies.

## Steps
1. Research, short: YAML front matter, requirement IDs and traceability (ISO/IEC/IEEE 29148 style), docs-as-code conventions (ADRs), Claude Code skill files, GitHub Spec Kit, Kiro. Evidence strength on each source.
2. Findings note `docs/index-format.md`: 3 to 4 options, trade-offs, one recommendation.
3. Daniel decides, one question at a time. Decision recorded in his words in the note and as a comment on #43.
4. If accepted:
   - Template v1 in `intent/TEMPLATE.md`, with a short ID rule in its comment. v0 stays in git history.
   - Interviewer Step 5 updated to write the header and IDs. Coverage model unchanged.
   - Score check: read how the judge and the quote check treat IDs and front matter. Report whether v1 of the score can move. Propose a rerun only if it can, and ask before spending quota.
5. `python evals/check.py` passes.

## Eval case
No new eval case. This is a format change; the risk is that it moves the interviewer score, and step 4 checks that. If Daniel wants a test that the interviewer writes valid IDs, it is a small check added to `interview_score.py` with a test first, as a separate decision (the runner and scorer are in use by another session today).

## Checkpoints
- Daniel reviews this plan and the recommendation before any template change.
- No commit or push unless Daniel asks.
