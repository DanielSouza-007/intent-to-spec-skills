# Interviewer baselines (increment 3)

Note added 2026-12-10: where this log says raw runs are local only or not in git, they are now in `evals/results/raw/`.

Date 2026-10-31. Model `claude-sonnet-5-5`, CLI 2.1.312. 8 starting inputs, 2 runs each, 16 interviews per condition. Judge: 3 votes per run, majority label. Plan: `intent/03-interviewer/plan.md`. Summary: `2026-10-31-interview-B3-vs-B0-summary.json`. Raw runs are not in git.

This is the second baseline run (v2). The first run (0.208 recovered) was replaced after a judge audit and a code review found scoring problems. See "History" below.

## Result (v2, the target is set from this)
| | B0 (no questions) | B3 (plain interview, 10-question cap) |
|---|---|---|
| Recovered gaps | 0.000 | 0.293 (interval 0.239 to 0.354) |
| Partial | 0.052 | 0.079 |
| Left as open question | 0.558 | 0.265 |
| Invented facts per run | 0.12 | 0.00 |
| Lead fact recovered | 0 of 14 | 13 of 14 |
| Questions per run | 0 | 4.19 |

By gap (B3, share recovered): F1 0.25, F2 0.57, F3 0.12, F4 0.38, F5 0.29, F6 0.19. Scored gaps: 46 (idea starts leave out draft contradictions). rf-005's lead is excluded (its hint contradicts its fact).

## What it shows
- The test works as a floor: without asking, nothing in the briefs can be recovered (B0 = 0).
- B3 stops early, at about 4 of 10 questions. The audit found why: it stops at the first "I don't know" and moves the rest to open questions. It asks about the draft's contradiction and the lead hint, rarely about edge cases (F3) or success measures (F6).
- B3 follows an explicit hint in 13 of 14 runs. Following leads is not where a skill can win.

## Target for the skill (set before it is written)
- Recovered share at least 0.393 (B3 + 0.10), paired interval above zero, at least 5 cases.
- Invented facts per run no higher than B3, which is 0.00. Any invented fact in the skill runs fails the bar. Strict; kept as set.
- Every run finished in both conditions, within the cap (question marks count), with all required sections.

## Judge reliability
- Run 1, single judge, judged twice: 107 of 112 labels agreed (0.955).
- Audit by a separate agent of all 16 run-1 judgements: 7 clear errors in 112 (6%), mostly partial credit for topic-only text. Fixed in `judge.md`.
- Run 2, 3 votes: unanimous on 99 of 112 facts. 13 split. A 3-way split counts as missing, which can under-credit a real recovery (seen in rf-002 F3). It applies the same way to every condition.

## Simulated person
Audit of run 1: 2 clear leaks and 1 borderline in 59 answers, and 1 answer that contradicted the brief. All in the direction of extra recovery. They help every condition alike, so they narrow differences.

## Read of three judged runs (2026-11-02)
Claude read `rf-001-doc-run1`, `rf-004-idea-run1` and `rf-006-doc-run2` against their briefs. Daniel has not read them himself.
- No `recovered` label was wrong, and no recovered fact was scored as missing. The target stands.
- Scorer gap: a judge vote that left out a fact counted that fact as missing. 3 of 96 votes left out LEAD (2 in B3 `rf-006-doc-run2`, 1 in B0 `rf-006-doc-run1`). Fixed: such a vote is now retried. The 3 votes were moved to `raw/superseded-incomplete-judge/` and judged again. Effect: B3 lead 12 to 13 of 14, B3 open 0.275 to 0.265 (`rf-006-doc-run2` F3 open to missing). Recovered unchanged.
- Judge leniency: `rf-006-doc-run2` F2 got `partial` for a topic-only sentence, and 1 of 3 votes said `invented`. No score effect, since `partial` does not count. It shows judge noise near the strict invented bar.
- `rf-004-idea-run1` lead is `partial` for "cannot be returned or swapped" against "cannot be exchanged or refunded". Likely under-credit; leads are reported only.
- `rf-004-idea-run1` F5 came from a simulated-person leak (the known limit).

## History
- Run 1 (replaced): B3 0.208, B0 0.000. Single judge vote, looser partial rule, no exclusions.
- Changes before run 2: see "Changes after the baseline audit" in the plan.
