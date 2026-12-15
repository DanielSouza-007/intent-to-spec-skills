---
id: 14-detector-reply-format
status: accepted
owner: Daniel
template: v1
---
# Intent: missing-info-detector, the user chooses the reply format

History: Drafted by Claude on 2026-12-07 from ticket #152 and Daniel's words in the session. No interview. ACCEPTED 2026-12-07 by Daniel ("Yes, accept both"), which settles Q1 and Q2.
Ticket: #152. Follows: `intent/11-detector-short/` (the cut to v1.1).

## Problem
The detector always replies with one JSON object, also when a person asks "what is missing in this?". A person has to read JSON. v1 showed text to a person; v1.1 cut that mode because it was never tested.
Daniel: "I think the users should get the option to chose if the output should be a Json, text on the session or both. That might add a few more lines in the skills, but adds good flexibility imo."

## Evidence
- The v1.1 `SKILL.md` says "Reply with one JSON object". Verified primary.
- No run exists of a person's plain request to v1.1. The failing case is the first step of the plan.
- "Both" has no failed run behind it. It is a product decision (D2).

## Proposed outcome
- O1: A plain request gets short readable text in the session, with the same content as the JSON.
- O2: A request for JSON gets one JSON object and nothing else.
- O3: A request for both gets the text first, then the JSON, with the same verdict and the same flags in the same order.
- O4: The scored cases in JSON are level with v1.1.
- O5: The README says how to ask for each format and which formats were tested.

## Affected users and systems
- Users: a person who asks in plain words; a script or agent that asks for JSON.
- Systems: `skills/missing-info-detector/`, `evals/`, the root README example, the Claude CLI on Daniel's subscription.

## Constraints
- C1: Free. Runs use the subscription only.
- C2: The 9 cases and their answer keys stay as they are.
- C3: A few lines only (Daniel). Verdict rule, severity rule and gap method are unchanged.
- C4: The skill does not ask which format the user wants.
- C5: Everything stays in the session. No file is written (Claude's assumption, Daniel to confirm).
- C6: Measured runs on this PC use `--restricted`, so the global `CLAUDE.md` stays out. It asks for plain, dry text and would affect the text reply.

## Not in scope
- N1: Bringing back v1's Step 1 and answers summary.
- N2: Better recall.
- N3: Other reply formats, or saving the result to a file.

## Open questions
- Q1: Is C5 right: no file is written? Settled: D3.
- Q2: The plan choices P2, P4 and P6. Settled: D3.

## Decisions so far
- D1: 2026-12-07: text is the default; JSON or both only when asked (Daniel, "Yes, text by default").
- D2: 2026-12-07: the user can choose JSON, text or both (Daniel).
- D3: 2026-12-07: intent and plan accepted as written: no file, plan choices P1 to P7 (Daniel, "Yes, accept both").
- D4: 2026-12-07: S6c becomes `SKILL.md` although it fails plan P5 on two lines: recall -0.065 (limit -0.05) and high-severity recall 0.733 against 0.833. The miss is judged noise, without proof. No further runs. The pass rule is not changed (Daniel, "Yes, B").
