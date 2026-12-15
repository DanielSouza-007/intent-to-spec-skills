# Increment 3 intent: intent interviewer

Status: ACCEPTED 2026-10-31 by Daniel ("Looks right"). The open questions below are settled in the plan review. Drafted by Claude from ticket #4, docs/sdlc-impact-note.md (not published) (F2, F4), the detector result, and Daniel's direction on 2026-10-31 (any input type; gap-driven, not a fixed question bank).
Ticket: #4. Follows: intent/00-umbrella/intent.md (not published), `intent/02-detector/`. Uses: `intent/TEMPLATE.md`.

## Problem
A person has an idea and hands it to an AI agent as a few sentences. The what and why stay in their head. The agent fills the gaps with guesses and rarely asks. Three patterns make it worse: the person describes a solution instead of a problem, the goal has no success measure, and nobody owns the open decisions.

Writing a good `intent.md` by hand takes analyst skill most people do not have. Plain Claude can interview, but it tends to accept the first answer, suggest solutions, and write a tidy document that hides what is still unknown.

## Evidence
- Unclear problem and success measures are a leading cause of failed projects: RAND, NaPiRE, PMI, BCG. Perception data, no causal link. Moderate.
- Agents rarely ask for missing information and lock onto early assumptions (Ambig-SWE, Laban et al.). Verified primary, peer-reviewed and preprint.
- Models elicit only 8% to 32% of implicit needs in one benchmark with a passive simulated user. Secondhand, preprint.
- A concern model (what a complete requirement must cover) lifted elicitation of implicit needs by about a third in one small study. Secondhand, small study.
- Daniel's experience: a fixed question bank biased users and steered elicitation away from the real gaps. Opinion, one case.

## Proposed outcome
A skill, the intent interviewer, that starts from whatever the person has and writes `intent.md` in the template.
- Input can be anything: a sentence, a draft requirement, a document or a page. It reads the input first and does not ask about what is already answered.
- It works from gaps, not a script. It maps the input against a coverage model (what a complete intent must answer), finds the biggest gap, and asks one open question about it. After each answer it re-checks the gaps and picks the next question. At most 10 questions.
- Questions are open and do not suggest an answer. When an answer opens a new direction, the interviewer follows it.
- The coverage model is a file Daniel owns. It lists what must be known and why, not fixed questions.
- It pulls a solution-first idea back to the problem, without dismissing the solution.
- It records what is unknown as an open question with an owner. It does not invent answers to make the file look complete.
- It says what it did not cover.

What done looks like:
- Skill in `skills/intent-interviewer/` with a README, and the coverage model as a file Daniel owns.
- Scored against plain Claude given the same template, by a method set in the plan before the skill is written.
- One short video, one-page write-up, and the playbook metric: time from first message to committed `intent.md`.

## Affected users and systems
- Users: anyone who gives an AI agent the what and why, including non-engineers. No git knowledge needed.
- Systems: Claude Code skill (markdown), `intent/TEMPLATE.md`, the Claude CLI for test runs, the detector (#3) as a possible check on the output.

## Constraints
- Free. Same model and clean-run setup as earlier increments.
- Fictional store ideas only. No employer material.
- The evaluation kit scores documents, not conversations. This increment needs its own method. Hours are added in the plan.
- The scoring method and the pass bar are set before the skill is written.
- Do not claim it improves real projects. Scores show ability on simulated interviews.

## Not in scope
- Writing the spec (#7) or acceptance criteria (#5).
- Committing to git.
- Testing with real people. Noted as a limit.

## Open questions
- How is it scored? Proposed: a second Claude plays the person, with a hidden brief of facts it reveals only when asked. Starting inputs vary: one sentence, and the existing draft documents `rf-001` to `rf-006`. Score = share of hidden facts in the final `intent.md`, with invented facts as a penalty. A scripted interviewer would miss facts outside its script, so this measures the gap-driven design directly. (owner: Daniel, settle in the plan review)
- Is 10 questions the right cap? (owner: Daniel, plan review)
- Does Daniel write the coverage model before the skill, or review a draft from Claude? (owner: Daniel)
