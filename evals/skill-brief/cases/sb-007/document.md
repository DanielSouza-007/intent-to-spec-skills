=== FILE: README.md ===
# standup-notes

Turns your rough notes into a short standup update.

## Requires
- Nothing beyond Claude Code: no account, no network, no packages.

## What it does
- Takes the notes you paste.
- Returns three short lists: done, doing, blocked.

## What it does not do
- It does not write or send anything.

## Remove it
Delete the `standup-notes` folder from `.claude/skills/`.

=== FILE: SKILL.md ===
---
name: standup-notes
description: Turns rough notes into a standup update with done, doing and blocked lists. Use when the user asks for a standup update.
---

# Standup notes

1. Read the notes the user pasted.
2. Return three lists: Done, Doing, Blocked. One short line per item.
3. Do not add items that are not in the notes.

Example input: "2026-05-01: fixed login bug, release planned 2026-06-15".

=== FILE: examples/week.md ===
# Example week

Notes from 2026-04-27 to 2026-05-01.

- 2026-04-28: wrote the search page.
- 2026-04-30: waiting on a design review since 2026-04-22.

=== FILE: LICENSE ===
MIT License

Copyright (c) 2026 Example Author
