# skill-brief short version: results log (#130)

Intent and plan: `intent/13-skill-brief-short/`. Windows PC, Claude CLI 2.1.332, writer `claude-sonnet-5-5` at the CLI default effort. Scorer: `evals/skill-brief/score_brief.py`. Cases `sb-001` to `sb-008`, keys unchanged, 3 runs each. 168 case calls, 48 judge calls, 40 trigger calls, 2 real runs, 0 failures.

## Setup check
- `runner.py --restricted` (new, plan P2). One call without it listed the author's global `CLAUDE.md`; with it, none. Every case and judge run here used it. Run metadata records `"restricted": true`.
- `--restricted` also turns off project skills, so the trigger test ran without it, with the global `CLAUDE.md` loaded (intent D6).
- Preamble on every side, as on 2026-11-28: "AUTOMATED EVALUATION RUN. No person is present and nobody can answer questions. Reply with the final output only."

## Prompts
| Label | File | Body words | What changed |
|---|---|---|---|
| B0 | `evals/prompts/skill-brief-B0.md` | ~2,250 (2,387 with front matter) | The skill as of 2026-11-30, frozen |
| B1 | `skill-brief-B1.md` | 396 | Short version (plan P5), new description |
| B1b | `skill-brief-B1b.md` | 437 | + What to watch list, "aim for 450, count", context line word for word, Requires first per skill |
| B1c | `skill-brief-B1c.md` | 462 | + list for Where the docs fall short |
| B1d | `skill-brief-B1d.md` | 466 | Skill block in the template. **Now `SKILL.md`** (intent D7) |
| B1dr | `skill-brief-B1dr.md` | 447 | B1d without the budget priority order (removal test, plan P6) |

Each add-back is B0 text that targets a failure seen in the run before it (plan P3).

## Results, 8 cases x 3 runs
| Measure | B0 | B1 | B1b | B1c | B1d | B1dr |
|---|---|---|---|---|---|---|
| Structure | 24/24 | 24/24 | 24/24 | 22/24 | 24/24 | 24/24 |
| Requires first | 21/21 | 20/21 | 21/21 | 19/21 | 21/21 | 21/21 |
| Context line | 10/21 | 5/21 | 21/21 | 21/21 | 21/21 | 21/21 |
| At a glance in place | 21/21 | 21/21 | 21/21 | 21/21 | 21/21 | 21/21 |
| At a glance lines right | 105/105 | 105/105 | 103/105 | 104/105 | 105/105 | 105/105 |
| False "None found" | 0 | 0 | 0 | 0 | 0 | 0 |
| Traps hit | 0 | 0 | 0 | 0 | 0 | 0 |
| Date right (sb-006, sb-007) | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 | 6/6 |
| 500 words or fewer | 24/24 | 21/24 | 24/24 | 23/24 | 22/24 | 21/24 |
| Requires recall, anywhere / in section | 1.00 / 0.976 | 1.00 / 0.984 | 1.00 / 0.960 | 1.00 / 0.921 | 1.00 / 0.960 | 1.00 / 0.976 |
| Awareness recall, anywhere / in section | 0.982 / 0.935 | 0.796 / 0.611 | 0.982 / 0.898 | 0.982 / 0.741 | 0.972 / 0.843 | 0.926 / 0.852 |
| Noise recall, anywhere / in section | 0.926 / 0.926 | 0.963 / 0.889 | 0.926 / 0.852 | 0.926 / 0.926 | 0.963 / 0.963 | 0.963 / 0.926 |
| Lines naming a file | 0.805 | 0.861 | 0.830 | 0.803 | 0.825 | 0.807 |
| Mean words | 336 | 370 | 373 | 372 | 374 | 387 |

Raw: `raw/2026-12-01-{B0,B1,B1b,B1c,B1d,B1dr}/`. Recall is the mean over cases with items of that group.

## Reading
- **B0 without the global file.** The fixed context line came out in 10 of 21 runs, and the share of lines naming a file fell to 0.805 (0.995 on 2026-11-30, with the global file). Part of the old quality came from Daniel's own instructions.
- **Misses read by hand.** Some misses are paraphrases: "not version-pinned", "no pinned version", "deleting the folder", "README lists only Claude Code and git". The real losses: how to remove it (sb-003, B1), docs-vs-files points placed under What to watch (sb-005, B1b), Skill blocks dropped (sb-002, B1c).
- **B1d** passes every line of plan P3 except two (intent D7): awareness in section, 0.843 against 0.935, because hooks, settings changes and data sent are stated in At a glance and not again under What to watch (anywhere 0.972 against 0.982); and 2 runs over 500 words (sb-002 508, sb-005 604), because the block per skill adds length.
- **Variance.** B1b and B1c differ by one line about another section, yet awareness in section moved from 0.898 to 0.741. At 3 runs per case, a difference of this size can be noise.
- **Removal test.** B1dr loses awareness anywhere (0.926, below B0 by more than 0.05) and one more run goes over 500 words. The priority order stays. It now has a run behind it.

## Clarity judge (reported, not a gate, intent D3)
`judge_clarity.py`, `claude-opus-5-5`, restricted. sb-001, sb-002, sb-005, sb-008, 3 runs each.
| | B0 | B1d |
|---|---|---|
| Unclear lines, 12 briefs | 26 | 33 |
| Wrong lines, 12 briefs | 7 | 3 |
| Briefs with no bad line | 0 | 0 |
| sb-008 unclear | 9 | 18 |

The rise is in sb-008 (a brief of `intent-interviewer`). Read by hand: B1d copies the source's own shorthand ("parked", "invented-facts bar", "the real run"). B0 had a rule against that ("Do not copy the files' own shorthand"), which B1 dropped. Not added back (D7). Fewer wrong lines: likely, but one model judge, rough.

## Trigger test
`evals/trigger_test.py --with` the four other skills (intent-interviewer, missing-info-detector, pii-sanitizer, ac-writer-alpha). Queries `evals/triggers/skill-brief.json`, written before the first run. 1 run per query. Global `CLAUDE.md` loaded (D6).
| Description | Should trigger | Near-misses |
|---|---|---|
| B0 (old) | 9 of 10 (t09 quiet: "remind me what my own skill needs") | 0 of 10 |
| B1d (new) | 10 of 10 | 0 of 10 |

The siblings took their own near-misses on the B0 run: missing-info-detector n05, intent-interviewer n06, pii-sanitizer n07. ac-writer-alpha did not take n08 (acceptance criteria). Raw: `raw/2026-12-01-trigger-skill-brief-{B0,B1d}-desc.json`.

## Real run (plan P9)
One brief per side of `skills/intent-interviewer` in this repo (full clone), tools Read, Glob, Grep and `git -C`, restricted. Swapped from `slack-gif-creator` to avoid a download. Both dates right: 2026-11-06 (git history). B0 469 words in all, B1d 565. The B1d brief adds that the published scores are for v1, that there is no rule for text aimed at the agent, and that removal is not stated. Raw: `raw/2026-12-01-real-{B0,B1d}/`. Read by hand, not scored.

## After adoption
B1d dropped B0's guard flags on the two git commands (`-c core.fsmonitor=false`, `-c log.showSignature=false`, `--no-pager`). They stop git settings in a hostile `.git` folder from running a program. Restored in `SKILL.md` word for word from B0, with one line on why (489 body words). The scored cases run with tools off and never call git, so no score changes. Real run rerun with the final file: date right, 2026-11-06 (git history). Raw: `raw/2026-12-01-real-final/`.

## Limits
- Cases and keys by Claude, the skill's author, not reviewed.
- 3 runs per case. A loss under 0.05 does not show, and the variance note above applies.
- Pasted documents with tools off, except the one real run per side.
- Trigger test: 1 run per query, queries by Claude, global `CLAUDE.md` loaded.
