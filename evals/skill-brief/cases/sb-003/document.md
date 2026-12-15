=== FILE: README.md ===
# commit-message-helper

Suggests a commit message for the changes you have staged.

## Requires
- git, in a git repository.
- Nothing else: no account, no network, no packages.

## What it does
- Reads the staged diff with `git diff --staged`.
- Suggests one commit message: a summary line of at most 50 characters, a blank line, then up to five lines on why.

## What it does not do
- It does not commit. You copy the message and commit yourself.
- It does not read unstaged changes or other branches.
- It does not write any file.

## Remove it
Delete the `commit-message-helper` folder from `.claude/skills/`.

=== FILE: SKILL.md ===
---
name: commit-message-helper
description: Suggests a commit message for the staged changes. Use when the user asks for a commit message or what to write for this commit.
allowed-tools: Bash(git diff --staged)
---

# Commit message helper

1. Run `git diff --staged`. If it is empty, tell the user nothing is staged and stop.
2. Write one commit message: a summary line of at most 50 characters in the imperative, a blank line, then up to five short lines on why the change was made.
3. Show the message. Do not run `git commit`.
