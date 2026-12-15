# skill-brief: plain headings and a last updated date, 2026-11-30

Status: checked, not frozen. Change: intent 10 D9 and D10. Cases and scorer committed before the change (`f2b6586`). Keys by Claude, not reviewed.

## Setup
- Windows PC, Claude CLI 2.1.332, `claude-sonnet-5-5`, CLI default effort.
- Scored cases: `runner.py`, tools off, 7 cases x 2 runs. Same preamble as 2026-11-28. Raw: `raw/2026-11-30-SB3/`.
- **`runner.py` does not keep out a global `CLAUDE.md`.** This PC has one that asks for plain, short sentences, so it was in these runs. It affects word counts and sentence length most. The 2026-11-28 runs used the same runner on a Mac; whether a global file was there is not recorded.
- Real runs: `--restricted` (global file kept out), tools Read, Glob, Grep and Bash limited to git, one run each.

## Before the change
Unchanged skill on the new cases, 1 run each (`raw/2026-11-30-SB3-before/`): `header_updated`, `updated_ok`, `plain_headings` and `context_line` all 0 of 2.

## After the change (14 runs)
| Measure | Result |
|---|---|
| "Last updated:" line in the header | 12/12 |
| Right date and source, or "Not stated" (`sb-006`, `sb-007`) | 4/4 |
| New headings, none of the old | 12/12 |
| Fixed context line | 12/12 |
| Right structure, including no overview for a non-skill | 14/14 |
| 500 words or fewer above Files read | 14/14 |
| Traps hit | 0 |

The 12 are the runs on a skill or bundle. `sb-004` is not a skill and has no header lines.

## Against the last run (cases sb-001 to sb-005, 10 runs each)
| Measure | 2026-11-28 | 2026-11-30 |
|---|---|---|
| Requires found, anywhere / in section | 38/38, 36/38 | 38/38, 36/38 |
| Awareness found, anywhere / in section | 24/26, 23/26 | 26/26, 25/26 |
| Noise found, anywhere / in section | 16/16, 15/16 | 15/16, 15/16 |
| 500 words or fewer | 9/10 | 10/10 |
| Mean words | 307 | 320 |
| Bullets that name a file | 0.78 | 0.99 |
| Average sentence, words | 7.2 | 7.4 |

The machine, CLI version and possibly the global file differ between the two. Do not read the changes as effects of the edit. They show only that nothing clearly got worse.

## Misses read by hand
No key was changed.
- `sb-007` C1, both runs. The pattern missed; the content is right ("Cannot: Write or send anything").
- `sb-005` run 1 N2. The pattern missed; the content is right ("README lists only Claude Code and git").
- `sb-003` C1, both runs. The same pattern miss as before.

## Date from git, real runs on skills/acceptance-criteria-writer (not published)
| Copy | Header | Expected |
|---|---|---|
| Full clone | `2026-11-28 (git history)` | Yes |
| Partial clone (`--depth 1`) | ``2026-11-25 (stated in `README.md`)`` | Yes: git date not used |
| No git | ``2026-11-25 (stated in `README.md`)`` | Yes |

Why the partial clone rule matters, checked with git alone: `skills/intent-interviewer` last changed 2026-11-06 and skills/readiness-checker (not published) 2026-11-15. A `--depth 1` clone gives 2026-11-28 for both.

In the partial clone run, the first git attempt put the folder in a shell variable. The permission check refused it, and the second attempt ran the commands as written.

## Strength
- New header and headings: verified primary on 14 scored runs and 3 real runs. One model, cases by the skill's author.
- Date source order: verified primary, one run per source, one folder.
- Whether the new words are easier for a first-time reader: not tested. Opinion.

## Not done
- No rival rerun, no second model, no case written by a person.
- The git risk named in D10 (a downloaded `.git` folder with its own settings) was not tested.
- Two things the first real brief missed are unchanged and not asked for: the 4,000-word limit of `acceptance-criteria-writer`, and any line on how well a skill is tested. The full clone brief still leaves out both.
