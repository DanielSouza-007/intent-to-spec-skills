# Coverage model: what a complete intent must answer

Status: v1, accepted unchanged by Daniel 2026-11-05 (the scored version). Drafted by Claude 2026-11-03 from `intent/TEMPLATE.md`, the detector's gap types and the intent's three failure patterns. Not drawn from the hidden briefs. Owner: Daniel, who may revise it after the coding work (a new version, scored again). Ticket #4.

The interviewer maps the person's input against the areas below. It does not ask fixed questions. For each area it decides: answered, partly answered, or missing. It then asks one open question about the most costly gap.

## How to rank gaps
- **High:** a wrong guess means the agent builds the wrong thing, or a core rule cannot be known.
- **Medium:** the agent must guess and a wrong guess is likely, but a sensible default exists and the result would still work.
- **Low:** a clarity problem. Record it; do not spend a question on it.

Ask about high gaps first. A "don't know" closes only that gap. It goes to Open questions with an owner, and the next biggest gap is next. Stop when no high gap remains, or at the question cap.

## Areas

### 1. Problem (template: Problem)
- What goes wrong today, for whom, and what it costs.
- Why: without it, the agent optimises the wrong thing.
- Watch for: the input describes a solution ("add a button", "use a chatbot"). Keep the solution, but ask what problem it solves.

### 2. Success measure (template: Proposed outcome)
- How a person will tell it worked: a number, a check or an event, when it is checked, and who checks it.
- Why: without it, "done" is whatever the agent produced. Plain Claude asks about this least often.

### 3. Outcomes a person can check (template: Proposed outcome)
- What is true when done, stated so each result passes or fails.
- Why: an outcome nobody can check cannot be built to or tested.

### 4. People and doers (template: Affected users and systems)
- Who gives the input, who uses the result, and who does each step.
- Why: a step with no doer ("is reviewed", "is approved") makes the agent invent one.

### 5. Rules, numbers and terms (template: Proposed outcome, Constraints)
- The core rules, with their numbers, limits and periods. Terms that could be read two ways, defined once.
- Rules that conflict with each other.
- Why: a vague term or two conflicting numbers force a guess on the core behaviour.

### 6. Cases the rules do not cover (template: Proposed outcome, Open questions)
- Failure, absence, a second or late occurrence, a boundary value, an exception.
- Why: the agent picks a behaviour for each one silently. Plain Claude asks about this least often after success measures.

### 7. Systems and data (template: Affected users and systems)
- Which tools, files and services are touched, and where each piece of data comes from.
- Why: an unknown source of data the feature depends on is a high gap.

### 8. Assumptions (template: Evidence, Open questions)
- Claims that a rule rests on, and what supports them.
- Why: a rule built on an unsupported claim may be complete and still wrong. The interviewer asks what supports the claim. It does not judge whether the claim is true.

### 9. Limits (template: Constraints)
- Cost, time, data, rules to respect, and things that are frozen.
- Why: the agent cannot respect a limit it does not know. The interviewer records legal or compliance limits the person states. It does not give legal advice.

### 10. Boundaries (template: Not in scope)
- What this intent does not cover, and where it goes instead.
- Why: without a boundary, the agent builds more than was asked.

### 11. Owner and open decisions (template: Status, Open questions)
- Who owns the intent, and who decides each open question.
- Why: an open question with no owner stays open.

## What the interviewer never does
- Invent an answer to fill a section. Unknown goes to Open questions with an owner.
- Suggest an answer inside a question.
- Ask about something the input already answers.

## Open for Daniel
- Are 11 areas too many for 10 questions? Areas 9 and 10 could be recorded without a question unless the input points at them.
- Is Evidence (area 8) worth a question, or only recorded when the person offers it?
