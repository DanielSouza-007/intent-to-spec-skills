# skill-brief: clear before short, 2026-11-30

Status: improved, not solved. Change: intent 10 D11. Case `sb-008`, the judge and the before runs were committed first (`6224547`). Keys by Claude, not reviewed.

## Setup
- Windows PC, Claude CLI 2.1.332, writer `claude-sonnet-5-5`.
- Cases: `runner.py`, tools off. It does not keep out the global `CLAUDE.md`, which asks for plain, short sentences.
- Real run on `skills/intent-interviewer`: full clone, `--restricted`, tools Read, Glob, Grep and git.
- Judge: `judge_clarity.py`, `claude-opus-5-5`, `--restricted`. Clarity is judged from the brief alone, accuracy against the files.
- Judged cases: `sb-001` and `sb-002` and `sb-005` (2 runs each) and `sb-008` (3 runs), 9 briefs before and 9 after. The before briefs for the first three are the `SB3` runs, made with the same skill text.

## Judge result
| | Before | After |
|---|---|---|
| Unclear lines in 9 briefs | 34 | 23 |
| Wrong lines in 9 briefs | 3 | 3 |
| Briefs with no bad line | 0 | 0 |
| `sb-008` only, unclear lines in 3 briefs | 18 | 10 |
| Real `intent-interviewer` brief, unclear lines, 1 run each | 5 | 2 |

The two lines that started this ("Claim testing across several systems or stakeholders", "Tests pasted in the skill text") did not come back in the real run.

## Length, the cost
| Cases `sb-001` to `sb-007`, 14 runs | Before | After |
|---|---|---|
| 500 words or fewer | 14/14 | 12/14 |
| Mean words | 293 | 315 |
| Average sentence, words | 6.7 | 7.7 |

The two over: 517 and 507 words. `sb-008` went from 402 to 454 words and from 4.9 to 6.3 words per sentence, all 3 runs under 500. The two-minute target (O7) is now missed sometimes.

## Other measures after (17 runs)
Structure 17/17, header measures 15/15, date 7/7, traps 0.

## Misses read by hand
No key was changed.
- `sb-001` A3: run 1 says "`requests` package, with no fixed version" (pattern miss). Run 2 does not say it is unpinned: a real loss, also seen on 2026-11-28.
- `sb-002` A4 run 2: "with no fixed version" (pattern miss).
- `sb-003` C1 run 2: "It cannot: commit for you" (pattern miss).
- `sb-005` N2 run 2: a real loss. It no longer says the README lists only Claude Code and git. The Requires lines still mark what is stated only in other files.

## Two rounds
- **Round 1** (clarity rule only): 22 unclear, 2 wrong in the 9 briefs; 2 of 17 runs over 500 words; one brief replaced `settings.json` with "your user-wide settings".
- **Round 2** (aim for 450 words; keep names of files, commands and settings; plain wording in Files read): the figures above. `settings.json` is named in both `sb-002` runs. The 450 aim did not stop the overruns.
- The raw files of round 1 were deleted before round 2 was run. That was a mistake. Its figures cannot be checked from this repo.

## Still wrong
- A result is sometimes mentioned without saying what it is ("has not been scored again"), against the new rule.
- The real brief after the change has no "Left out" line, although points are missing, for example the scores against a plain prompt. One run.
- The README of `intent-interviewer` has results; the brief still does not say how good the skill is.

## Strength
- Fewer unclear lines: a model judge, one model, 9 briefs each side, cases by the skill's author. It is strict and has no severity scale. Treat the direction as likely and the size as rough.
- The judge was checked on two controls only (`raw/2026-11-30-judge-controls/`).
- Whether a person finds the brief easier: not tested.
