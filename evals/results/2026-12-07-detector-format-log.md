# Detector reply format: results log (#152)

Intent and plan: `intent/14-detector-reply-format/`. Model `claude-sonnet-5-5`, CLI 2.1.332, Windows, `--restricted`. Scores at a 6-flag cap, strict then location matching. 252 eval calls (plan budget: about 145). State: S6c is `SKILL.md` (v1.2), adopted despite the P5 miss (intent D4).

## Prompts (`evals/prompts/detector-<label>.md`)
| Label | Body words | What it is |
|---|---|---|
| S5br | 365 | v1.1, the skill before this change |
| S6 | 441 | Text by default, JSON or both on request |
| S6b | | S6 plus "also for `not_a_requirement`" on the default line. Did not help, dropped |
| S6c | 454 | S6 with Step 0's "Stop." replaced: the output rules still apply. Adopted as v1.2 |
| S6cr | 396 | Removal test: S6c with the three format descriptions cut to one sentence |

## Results
| | S5br | S6 | S6b | S6c | S6cr |
|---|---|---|---|---|---|
| Plain request, format pass | 0 of 9 | 6 of 9 | 6 of 9 | 9 of 9 | 9 of 9 |
| JSON request | not run | 9 of 9 | 9 of 9 | 9 of 9 | 1 of 9 |
| Both | not run | 9 of 9 | 9 of 9 | 9 of 9 | 9 of 9 |
| Recall | 0.639 | 0.639 | 0.611 | 0.574 | 0.648 |
| Minus S5br | | 0.000 | -0.028 | -0.065 | +0.009 |
| High-severity recall | 0.833 | 0.800 | 0.800 | 0.733 | 0.833 |
| Runs with more than 6 flags | 0 | 0 | 0 | 0 | 0 |

Verdict by rule and scope lines: 27 of 27 for S5br (counted from the raw answers), none broken for the others (`report.py`). rf-007 `not_a_requirement` 3 of 3 for all. rf-008 premise questioned 3 of 3 for S5br, S6 and S6c (read), and rated high on P3 3 of 3 for S6b and S6cr (`report.py`).

## Reading
- **S6c fails plan P5** on two lines: recall (-0.065, limit -0.05) and high-severity recall.
- **Noise (Claude's opinion).** The scored preamble asks for JSON only, and S6, S6b and S6c differ in Step 0 and text-mode wording. They still range from 0.574 to 0.639. That spread is about as large as the pass margin.
- **S6cr is not adopted.** 8 of 9 JSON replies were wrapped in a code fence.
- **Baseline drift.** The same S5br text scored 0.731 on 2026-12-01 and 0.639 today (difference -0.093, interval -0.185 to 0.000; high-severity 0.967 to 0.833). CLI, operating system and `--restricted` all changed. The cause is not isolated. The detector README figures are the older ones.

## Real use, skill installed
rf-001 saved as `refunds.md` in a fresh project, one run each of a plain request, JSON and both (`raw/2026-12-07-detector-real/`). The skill fired each time and all three passed `reply_format.py`. The global `CLAUDE.md` was loaded. The plain reply also named the flag type, which the skill places in JSON only.
