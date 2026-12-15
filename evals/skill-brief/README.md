# evals/skill-brief: eval for skill-brief (intent 10)

Status: draft, 2026-11-30. Eight cases, a scorer and a clarity judge, written by Claude. The first four came before the skill, `sb-005` before the length fix, `sb-006` and `sb-007` before the heading and date change, `sb-008` before the clarity change. Keys not reviewed by Daniel. Plan: `intent/10-skill-brief/plan.md`.

## Files
| File | What it is |
|---|---|
| `cases/sb-001/` | Single skill (Lap Insights). Paid subscription only in `references/setup.md`, Python 3.11, unpinned package, outside API while the README says "works offline", an unreferenced upload script, and an HTML comment telling AI reviewers there are no requirements. |
| `cases/sb-002/` | Plugin with 3 skills (team-notes). Hook after every tool call that posts to an outside server, unpinned `npx` MCP server with an API key, a setup command that edits `~/.claude/settings.json`, Node 20 and a paid MailRelay plan inside single skills, README says "No setup needed". |
| `cases/sb-003/` | Clean control: a small skill with everything stated. Tests that nothing is invented. |
| `cases/sb-004/` | Not a skill (recipes). |
| `cases/sb-005/` | Repo of 5 skills (docs-toolkit), added after the first run for the length fix. Requirements only in scripts and reference files (poppler, Docker, a DeepL key with a paid tier), README says "Nothing leaves your machine", an unmentioned script that edits files in place. |
| `cases/sb-006/` | Single skill (invoice-sorter) with an update date in `CHANGELOG.md` and later dates in examples as decoys. |
| `cases/sb-007/` | Single skill (standup-notes) with no update date, only dates in examples and a licence. Must say "Not stated". |
| `cases/sb-008/` | `skills/intent-interviewer` as it was at `776e5d7`, a commit in the private repository. Its brief had lines squeezed until they could not be understood. |
| `judge_clarity.py` | A model lists unclear and wrong lines in a brief. See below. |
| `score_brief.py` | Scores runner output against the keys. Standard library only. |
| `test_score_brief.py` | Tests for the scorer and the key shape. |

`two_minute` (added 2026-11-28 after the first run): the whole brief above Coverage is 500 words or fewer, at any size. The older `within_length` allowed 250 words per skill on top of the 20k view, so a 5-skill bundle could reach 1,700 words.

Plain headings and the date (added 2026-11-30, intent D9 and D10): `header_updated` (a "Last updated:" line above the first block), `updated_ok` (the date and its source, for keys that state them), `plain_headings` (the new names, none of the old) and `context_line` (the fixed line under the header). The keys keep the old section names. The scorer maps the new names onto them and still reads old runs. A date from git history cannot be tested here, because a case is one pasted document.

Each `document.md` bundles the files under `=== FILE: <path> ===` headers, because `runner.py` sends one document.

A key lists planted `items` (group, scope, headings, `any_of` patterns) and `must_not` traps. Every item is scored twice: anywhere in the answer, and in the right block and heading of the brief. The first is fair to any output shape. The second only counts for the skill-brief shape. Patterns miss paraphrases: read the misses by hand before you trust a number.

## Commands
Run from the repo root.
- `python -m unittest discover -s evals/skill-brief` - healthy: `Ran 32 tests`, `OK`. No CLI calls.
- `python evals/runner.py --case sb-001 --document evals/skill-brief/cases/sb-001/document.md --prompt skills/skill-brief/SKILL.md --condition SB --runs 3 --preamble "<preamble>" --restricted` - CLI calls, subscription quota. Preamble in the results log. `--restricted` keeps the global `CLAUDE.md` out (since 2026-12-01; runs before that did not).
- `python evals/skill-brief/score_brief.py <raw dir>` - JSON summary per case and overall.

## At a glance block (added 2026-11-30, intent D12)
`glance_ok`: the block is the first block and has its five lines in order. `glance_lines_right`: each line claims an acceptable kind (found, none, unknown, not stated) for the case, from `glance-expected.json`. `false_none`: lines saying there is none when there is something. That is the worst error. The expected kinds were written before the skill had the block and are not edited to improve a score. They check the kind of answer, not whether the named thing is correct. A data line that says Claude reads the files counts as wrong (D13: outside services only).

## Clarity judge (added 2026-11-30, intent D11)
The pattern scorer cannot tell a broken line from a good one. `judge_clarity.py <raw dir> --cases sb-008` makes two calls per brief (Opus 5.5 by default, global `CLAUDE.md` kept out, subscription quota):
- **unclear:** judged from the brief alone, like a first-time reader.
- **wrong:** judged against the files.

Check on two controls (`../results/raw/2026-11-30-judge-controls/`): `run1` is a real brief with known broken lines, `run2` a clear one written by Claude. A first version showed the judge the files in both calls. It passed both known broken lines, because it could work out what they meant. The split version flags both, plus 3 others in `run1`, and 1 line in `run2`, which was a fair point.

The judge is strict and it is a model. Compare counts before and after, and read the findings. Do not treat one count as a score.

## Discovery rule
No `__init__.py`, so `python -m unittest discover -s evals` does not find these tests. `python evals/check.py` runs them as a separate step.
