# Plan: detector reply format (#152)

Status: reviewed 2026-12-07, accepted by Daniel (intent D3). Intent: `intent/14-detector-reply-format/intent.md`.

## Context
`SKILL.md` (v1.1, same text as `evals/prompts/detector-S5br.md`) always replies in JSON. The change adds text as the default, with JSON or both on request. The scored preamble already ends "reply with the JSON output only", so the scored runs need no change.

## Plan choices (for Daniel to confirm, change or drop)
- P1: Labels. S5br is the current skill. S6 is the new version. S6r is S6 with one part removed.
- P2: The text reply, in this order: the summary (verdict first); the flags as a numbered list with anchor, severity and question; what was checked; what was not checked, starting with the three fixed lines. The flag type stays in JSON only.
- P3: Format cases. Documents rf-001, rf-000 and rf-007 (rf-007 is not a requirement). Three requests, written before any run: plain ("What is missing in this?"), JSON, both. 3 runs each. The request goes in the runner's `--preamble`.
- P4: A small script `evals/reply_format.py`, with unit tests, checks each answer:
  - plain: not JSON; verdict first; at most 6 numbered flags; the three "not checked" lines present;
  - JSON: the whole reply parses as one object;
  - both: text then JSON; same verdict; same anchors in the same order.
- P5: Pass rule, set before S6 is written. S6 replaces S5br if all hold:
  - format checks: 9 of 9 for each of the three requests;
  - recall at 6 flags, JSON: S6 minus S5br at least -0.05 on the mean, interval reported (as #134 D5);
  - high-severity recall: not lower than S5br;
  - verdict by the rule and scope lines: 27 of 27;
  - rf-007 `not_a_requirement`: 3 of 3;
  - rf-008 premise questioned: at least 2 of 3, read by hand;
  - runs with more than 6 flags: at most 2 above S5br.
  If one fails, change only the text that targets that failure and say so.
- P6: Removal test. S6r drops the description of the text layout (P2) and keeps only "reply in plain text; JSON or both when asked". If P5 still holds, the shorter text stays.
- P7: No new trigger test unless the description changes. It was 10 of 10 and 0 of 10 on this description (2026-12-01). The ticket asks for a rerun, so this is a change to the ticket.

## Steps
1. Commit intent and plan (after review).
2. Write the format requests and `evals/reply_format.py` with its tests. Run `python evals/check.py`.
3. Failing case: S5br with the plain request, 9 calls. Expected: JSON, so the check fails. Commit it before the fix.
4. Rerun S5br on the 9 scored cases x 3 runs (27 calls), `--restricted`.
5. Write S6 as `evals/prompts/detector-S6.md`. Run the 27 scored calls and the 27 format calls.
6. Removal test S6r: the same 54 calls.
7. If S6 or S6r passes: it becomes `SKILL.md`.
8. One real use with the skill installed, not pasted: plain request, then JSON. Read by hand.
9. Update the detector README (formats, evidence) and the root README example (say it is the JSON form). Log in `evals/results/`.

## Budget
About 145 eval calls. Free on the subscription.

## Risks
- The format cases paste the skill text and the request together. They test the instructions, not real use. Step 8 is one check only.
- Step 8 cannot use `--restricted`, which also turns off skills, so the global `CLAUDE.md` is loaded there.
- Recall is noisy at 3 runs per case. A real loss under about 0.06 will not show.
- The old results were run on a Mac without `--restricted`. Only the new S5br runs compare cleanly with S6.

## Verification
- `python evals/check.py` passes after each code change.
- Every run folder has one answer and one metadata file per run.
- README numbers trace to files named in the log.

## Log
- 2026-12-07: failing case, S5br on a plain request: JSON 9 of 9.
- 2026-12-07: S6 dropped the "not checked" lines for rf-007 as text. S6b (a note on the default line) did not help and was dropped. S6c (Step 0 no longer says "Stop") passed the format checks.
- 2026-12-07: removal test S6cr failed: JSON in a code fence 8 of 9. The format descriptions stay.
- 2026-12-07: S6c failed P5 on recall and high-severity recall. Adopted anyway (intent D4).
- 2026-12-07: 252 eval calls against a budget of about 145, because each wording fix needed reruns.
