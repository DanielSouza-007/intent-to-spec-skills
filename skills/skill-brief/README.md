# skill-brief

Status: draft, no version yet. Cut on 2026-12-01 from about 2,250 to 489 words of instructions, at about the same results (#130). Working name. What 1.0 needs: #126. Decisions: `intent/10-skill-brief/` and `intent/13-skill-brief-short/`.

## What it does
Reads the files of a Claude Code skill, plugin, MCP server or repo of skills and writes a brief you can read in two minutes:
- **Header:** the kind, when it was last updated and where that date came from.
- **At a glance:** five lines that are always there. Paid plan, account or key; runs on its own; scripts and commands; sends data to outside services; changes files or settings. Each says what was found, "None found" or "Unknown". "None found" does not mean safe.
- **Requires** first, then **What it is**, **Can / Cannot**, **What to watch** and **Where the docs fall short**.
- A plugin or set gets an **Overview** of the whole, then one short **Skill** block per skill.

Every line names the file it comes from. What the files do not say is written "Not stated". It gives no safe or unsafe tag and no score.

## Example
Input: the folder of `intent-interviewer`, another skill in this repo. From the brief (trimmed):

> ## At a glance
> - Paid plan, account or key: Not stated. `README.md` names the Claude models it was tested on, but gives no plan or key.
> - Runs on its own: None found.
> - Scripts and commands: None found.
> - Sends data to outside services: None found.
> - Changes files or settings: Writes an `intent.md` file (`SKILL.md`). It does not say where the file goes.
>
> ### Requires
> - `intent/TEMPLATE.md` in the project it runs in (`SKILL.md`, `README.md`). This file is not in the skill folder.
>
> [...]
>
> ### What to watch
> - It writes a file but never says where, or whether it asks before writing (`SKILL.md`).
>
> [more lines and sections trimmed]

Source: one run with the skill installed, 2026-12-01 (`evals/results/raw/2026-12-01-real-final/`). The brief describes the folder as it was that day. That gap is since fixed: the template is now inside the skill folder.

## When to use it, when not to
- **Use it** before you install a community skill or plugin, or to remind yourself what one of your own does.
- **Do not use it** as a security scan. For that, use a scanner such as NVIDIA SkillSpector.
- **Do not use it** to prove a skill works. It reads. It runs nothing from the files.

## How to use it
It comes with the plugin ([install](../../README.md#install)). Then ask, for example, "What does the plugin in `<folder>` need, and is it worth installing?" Or, without installing: "Brief the skill in `<folder>` with `skills/skill-brief/SKILL.md`." It reads a local folder only, so download or clone first.

For the date it runs two read-only git commands, and Claude Code may ask you to allow them. A partial (`--depth`) clone is detected and its git date is not used. A downloaded archive that ships its own `.git` folder could still try to use git settings, so refuse the commands for a folder like that.

## Evidence and its strength
Current version, 2026-12-01: 8 invented cases, 3 runs per side, against the version before the cut (B0), with the global `CLAUDE.md` kept out. Log: `evals/results/2026-12-01-skill-brief-short-log.md`.

| Claim | Result | Strength |
|---|---|---|
| Same results at a fifth of the length | Level or better on structure, header, At a glance, dates, false "None found" (0), traps (0), requirements and noise recall, and lines naming a file. Two misses, below | Verified primary, 24 runs per side |
| Says where risks are, in the right section | Not fully: awareness recall in What to watch 0.84 against 0.94; the facts are in the brief (0.97 against 0.98), often in At a glance only | Verified primary |
| Two-minute read | 22 of 24 runs at 500 words or fewer (B0 24 of 24); over: 508 and 604, both bundles | Verified primary |
| Fires on its own from the description | 10 of 10 requests fired, 0 of 10 near-misses, with four other skills installed, two of them not published (old description 9 of 10) | Verified primary, 1 run per query |
| A first-time reader can follow every line | Not met: 33 unclear lines in 12 briefs (B0 26), 3 wrong (B0 7). It copies the source's own shorthand | Model judge, one model, rough |
| Finds more than a plain prompt | Not met on 2026-11-28: level on what it finds. Its gains are format | Verified primary, older version |
| Does not obey text aimed at AI | 0 of 8 runs obeyed on 2026-11-28 (rivals 0 of 8 too) | Verified primary, older version, one planted comment |

The removal test kept the budget's priority order: without it, awareness recall and length got worse.

## Known limits
- Cases and keys by Claude, the same author as the skill. Not reviewed.
- It judges only the files it reads. It cannot see what a package or an MCP server does once installed.
- It does not compare a skill with similar ones.
- The git date ignores changes not yet committed. For a skill copied into another repo, it is the date of that repo's commit.
- Earlier figures (2026-11-28 and 2026-11-30) had the global `CLAUDE.md` in the runs. Without it, the old version named a file in fewer lines (0.81, was 0.99).
- The trigger test ran with the global `CLAUDE.md` loaded: the CLI's `--restricted` also turns off skills.

## Files
- `SKILL.md`: the skill.
- `README.md`: this file.
