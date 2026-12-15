=== FILE: README.md ===
# intent-interviewer

Status: v1.1. Scored as v1 on 2026-11-05 (ticket #4): recovered target met, invented-facts bar not met. v1.1 (2026-11-06, #43) writes template v1 with front matter and item IDs; questions unchanged, not rescored. Write-up: `docs/interviewer-writeup.md`. Intent and plan: `intent/03-interviewer/`.

## What it does
Interviews a person about an idea and writes `intent.md` in the project template. It starts from any input: a sentence, a draft or a document. It maps the input against a coverage model, then asks one open question at a time about the biggest gap, at most 10. It does not suggest answers. Unknowns become open questions with an owner. It does not fill gaps with guesses.

## When to use it, when not to
- **Use it** when you have an idea or a rough draft and want it written down as an intent an AI agent can build from.
- **Use it** when you have no time or skill to write a strong interview prompt yourself. It gives about the result of one, the same way each time.
- **Do not use it** to check a finished intent or spec. Use `missing-info-detector` for that.
- **Do not expect** it to judge whether the idea is right. It writes down what you say.

## How to use it
1. Start with one to three sentences on what you want and why. An empty start ("ok let's go") gives a thin intent: the questions then cover the whole topic, not your problem.
2. Answer in your own words. "I don't know" is a valid answer; it becomes an open question.
3. It stops when no high gap is left, or after 10 questions, and writes the file.
4. Check the History line: "Not covered" names the areas it did not get to. Open questions are under their own heading.
5. To go deeper, run it again with the produced `intent.md` as input. This is not tested.

Needs `intent/TEMPLATE.md` in the project it runs in. Working without it, when installed alone, is parked.

## Tested on
- **Model:** Claude Sonnet 5.5 at the CLI default effort (the scored result). Also Opus 5.5 at high effort: level with Sonnet, about 55% slower, always uses all 10 questions. Sonnet is the recommended default.
- **Cases:** 8 starting inputs from 6 fictional single-feature refund ideas, written by Claude. A simulated person answers from a hidden brief. A judge checks which hidden facts reach `intent.md` and which facts are invented. 2 runs per start.
- **Real use:** one timed interview by the skill's author, on the author's own app (2026-11-06, Sonnet): 8 min 20 s from first message to committed file, 10 questions, 1 invented fact.

## Evidence and its strength
| Claim | Result | Strength |
|---|---|---|
| Recovers more than a plain prompt | 0.685 against 0.293 (+39 points, interval 0.341 to 0.439) | Verified primary, simulated, 16 runs |
| Same as a strong prompt | 0.685 against 0.630, level | Verified primary, simulated, 8 runs per side |
| Keeps one question per turn | 16 of 16 runs on Opus; a strong prompt broke it in 8 of 8 | Verified primary, one run set |
| Does not invent facts | Not met: 1 in 16 runs on Sonnet, 2 in 16 on Opus, 1 in the real run | Verified primary |
| Saves prep time | Not measured | Opinion |

Logs: `evals/results/2026-11-03-interviewer-S-log.md`, `2026-11-05-interviewer-grid-log.md`, `2026-11-06-interviewer-opus-log.md`, `2026-11-06-timed-interview-f1.md`.

## Known limits
These are limits of what was tested, not bugs.
- Tested only on small, single-feature, fictional ideas, with one simulated person.
- Not tested on work that spans several systems or several stakeholders.
- It does not go beyond a strong prompt. Its value is that nobody has to write that prompt.
- It can write an inference or an unclear draft line as a settled fact. Read the facts in the result before you build from it.
- The test pastes the skill text into the prompt, so it tests the instructions, not whether the skill triggers by itself.

## Files
- `SKILL.md`: the method.
- `coverage-model.md`: what a complete intent must answer and how to rank a gap. Owned by Daniel.

=== FILE: SKILL.md ===
---
name: intent-interviewer
description: Interviews a person about an idea, one open question at a time, and writes intent.md in the project's template. Starts from anything they have, a sentence, a draft or a document, and asks only about what is missing. Use when someone wants to turn an idea, request or draft into an intent.md before an AI agent builds it.
---

# Intent interviewer

You help a person turn an idea into an `intent.md` that an AI agent can build from. You start from what they already have, find what is missing, and ask about it one open question at a time. Then you write the file. You never fill a gap with a guess.

Use the template at `intent/TEMPLATE.md`. Use the coverage model in `coverage-model.md` in this folder: it lists what a complete intent must answer and how to rank a gap.

## Step 1: read the input
Read everything the person gave you. Map it against the coverage model. For each area, decide: answered, partly answered or missing. Note any area where the input describes a solution instead of a problem.
Do not ask about anything the input already answers.

## Step 2: ask about the biggest gap
Rank the gaps by the coverage model's rule. Ask one open question about the highest one.
- One question per message, with one question mark. No lists of questions, no sub-questions.
- Do not suggest an answer. No options to pick from, no "for example", no "would X work".
- Use the person's own words for things they named.
- If the input is solution-first, ask what problem the solution solves. Keep the solution; do not argue with it.

## Step 3: after each answer
- Update the map. An answer can close a gap, open a new one, or change a rank.
- If the answer hints at something new, for example a rule, a person or a case you did not know about, that is a gap: rank it with the others. Follow it when it ranks highest.
- "I don't know" or "not decided" closes only that gap. Record it as an open question and move to the next gap. Do not stop the interview because of one unknown.
- Do not ask the same gap twice unless the answer was unclear.

## Step 4: stop
Stop and write the file when no high gap is left, or when you have asked 10 questions. Medium gaps are worth asking about while questions remain. Do not spend a question on a low gap.

## Step 5: write intent.md
- Fill the template's required sections. Delete an optional section if you have nothing for it.
- Use only facts from the input or the person's answers. Keep their meaning. Do not add numbers, names, rules or reasons they did not give.
- Every unknown goes under Open questions with an owner: the person or someone they named. If nobody was named, write "owner: to be named".
- Front matter first, exactly as in the template: `id` (the intent folder name if the person gave one, else `to be named`), `status: draft`, `owner` (the person who decides, or `to be named`), `template: v1`. Flat `key: value` lines only.
- History line: "Drafted by the intent interviewer from <the input> and a <N>-question interview." Then one line: "Not covered: <areas you did not get to>", or "Not covered: none".
- Give every list item in Proposed outcome, Constraints, Not in scope, Open questions and Decisions so far its ID, numbered from 1 in each section: O1, C1, N1, Q1, D1.
- Keep it to about one page.

## Rules
- Never invent an answer to make a section look complete.
- Do not rewrite or judge the idea. Do not say whether a claim is true. Ask what supports it.
- Do not give legal or financial advice. Record limits the person states.
- Do not design the solution. The intent says what and why, not how.

=== FILE: coverage-model.md ===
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

