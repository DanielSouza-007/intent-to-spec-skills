---
id: <intent folder name, for example 05-index-format>
status: draft
owner: <person who decides on this intent>
template: v1
---
# <Increment N intent | Intent>: <short name>

History: Drafted by <person or agent> from <source>. ACCEPTED <date> by <who> ("<their words>") | CLOSED <date> (<reason>). Later changes are logged here with a date and a reason.
Ticket: #<n>. Follows: <related intents or files, if any>.

<!--
Template v1 (ticket #43, decision in docs/index-format.md). v0 (ticket #26) is in git history.
Sections follow the playbook's Stage 1 intent: problem, proposed outcome, affected users and systems,
constraints, open questions. Status, ticket, not in scope, decisions and evidence are this project's additions.
Keep the whole file to about one page.

Front matter: first line of the file, flat "key: value" lines only.
- id: the intent folder name. "to be named" if not known yet.
- status: draft, accepted or closed. The status lives only here; History says who and why.
- owner: the person who decides on this intent.
- template: v1.

Item IDs: every list item in Proposed outcome (O1, O2...), Constraints (C1...), Not in scope (N1...),
Open questions (Q1...) and Decisions so far (D1...). Problem, Evidence and Affected users have no IDs.
Never reuse or renumber an ID. A removed item stays as a stub: "O3: removed <date>, <reason>."
Another file points at an item as <id>#<item>, for example 05-index-format#O2.

Required: front matter, History, Ticket, Problem, Proposed outcome, Affected users and systems, Constraints,
Not in scope, Open questions. Optional: Evidence, Decisions so far. Delete an optional section if empty.
-->

## Problem
What goes wrong today, for whom, and what it costs. The what and why, not the how.

## Evidence (optional)
What shows the problem is real, with its strength: verified primary, secondhand, forecast or opinion.
Required when an agent writes the intent (for example from a monitor alert): the anomaly and the data behind it.

## Proposed outcome
What is true when this is done. Observable results a person can check, not tasks.
- O1: <result 1>
- O2: <result 2>

## Affected users and systems
- Users: who gives the input, who uses the result.
- Systems: tools, files and services touched.

## Constraints
Limits the work must respect: cost, data, time, rules, things that are frozen.
- C1: <limit>

## Not in scope
What this intent does not cover, and where it goes instead (ticket or later intent).
- N1: <item> (goes to: <ticket or later intent>)

## Open questions
Each question has an owner, or says it is settled in the plan review.
- Q1: <question> (owner: <who>)

## Decisions so far (optional)
- D1: <date>: <decision> (<who>).
