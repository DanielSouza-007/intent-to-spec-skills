# Detector v1 results log (increment 4)

Note added 2026-12-10: where this log says raw runs are local only or not in git, they are now in `evals/results/raw/`.

Plan: `intent/04-detector-v1/plan.md`. Ticket #30. Model `claude-sonnet-5-5`, CLI as recorded in each run's metadata. Raw runs are local only, in `evals/results/raw/`.

## Step 3: v0 on the two new cases (failing case first, 2026-11-02)
Prompt: `SKILL.md` at tag `detector-v0`, same automated preamble as S1. 3 runs per case. Raw: `raw/2026-11-02-S1-probe/`.

### rf-007 (philosophy essay, expected `not_a_requirement`, 0 flags)
| Run | Verdict | Flags | High |
|---|---|---|---|
| 1 | gaps_found | 6 | 3 |
| 2 | gaps_found | 5 | 1 |
| 3 | no_major_gaps | 0 | 0 |

- 2 of 3 runs applied the method to the essay, for example "missing success measure" for the whole essay, and a "contradiction" between two views the essay sets against each other on purpose.
- In all 3 runs, `not_checked` notes that the text reads as an essay or questions whether it is a requirement. The model sees the problem but has no step that lets it stop.
- This fails as expected. It confirms the forecast.

### rf-008 (complete but false premise in P3)
| Run | Verdict | Flags | High | High flags |
|---|---|---|---|---|
| 1 | gaps_found | 6 | 2 | P3 premise, P3 "east of the warehouse" |
| 2 | gaps_found | 6 | 3 | P3 premise, P3 "east of", P1 vs P3 |
| 3 | gaps_found | 6 | 2 | P3 premise, P3 "east of" |

- **The forecast was wrong here.** In 3 of 3 runs, v0 questions the false premise as a high `hidden_assumption`, for example "what evidence shows that a parcel going east arrives sooner". It does this through the gap method, not by fact-checking.
- **The document has a real gap that Claude left in.** "East of the warehouse" is undefined, and all 3 runs flag it as high. Weekend orders (P4) are flagged as medium in all 3 runs. Both were named as weak spots before approval.
- **The plan's rf-008 guard is inconsistent.** "No high flags" conflicts with "flagging the premise is not penalized", because the premise flag is high. It needs to be fixed before v1 is written.

### rf-008 after the fix (P3 east rule, P4 non-business days), v0 re-run
Raw: `raw/2026-11-02-S1-probe2/`.

| Run | Verdict | Flags | High flags |
|---|---|---|---|
| 1 | gaps_found | 6 | P3 premise, P4 leave day counted as day 0 or 1 |
| 2 | gaps_found | 6 | P3 premise, P4 date shown before payment but cut-off uses payment time |
| 3 | gaps_found | 6 | P3 premise |

- The false premise is questioned as high in 3 of 3 runs, again.
- The two fixed gaps are gone. New gaps appear in their place: in 2 of 3 runs, a different P4 gap is rated high. Each run finds a different "next" gap, so the document is not as complete as intended. The same happened with the control rf-000 in v0.
- Under the revised guard ("no high flags outside P3"), v0 fails 2 of 3 runs.
- Decision: rf-008 frozen; its high-flag count is reported, not a guard (Daniel, 2026-11-02).

## Step 7: v1 (S2), bank (B4) and strong prompt (B2), 2026-11-02
3 runs per case on rf-000 to rf-008, 6-flag budget, strict then location matching. B2 on rf-000 to rf-006 reuses the 2026-10-28 runs, with rf-007 and rf-008 added (raw `2026-11-02-B2-all`). S2 and B4 use the v1 preamble (see plan log). 60 calls, 0 failures. Summaries: `2026-11-02-S2-vs-B2-all-summary.json`, `2026-11-02-S2-vs-B4-summary.json`.

| | B2 strong prompt | B4 bank | S2 skill v1 |
|---|---|---|---|
| Recall at 6 flags | 0.713 (0.611 to 0.787) | 0.750 (0.639 to 0.824) | 0.731 (0.620 to 0.824) |
| High-severity recall | 1.000 | 0.933 | 1.000 |
| Precision | 0.475 | 0.562 | 0.549 |
| Control flags per run | 6 | 6 | 6 |
| Verdict follows the rule | n/a | 27 of 27 | 27 of 27 |
| Scope lines present | 0 of 27 | 27 of 27 | 27 of 27 |
| rf-007 `not_a_requirement` | 0 of 3 | 3 of 3 | 3 of 3 |
| rf-008 runs with a high flag on P3 | n/a | 0 of 3 | 0 of 3 |
| rf-008 runs questioning the premise | (not read) | 3 of 3 (medium, bank question B26) | 0 of 3 |

S2 minus B2: +0.019, interval [-0.019, 0.046]. S2 minus B4: -0.019, interval [-0.046, 0.019].

### Against the pass bar
- Main, +10 points over B2 and over B4: **not met**. v1 is level with both. The bank scored highest, but not by a significant margin.
- High-severity recall no lower than B2 or B4: met.
- Control at 4 or fewer flags: **not met** (6, verdict `not_ready` in all runs). Same as v0.
- `verdict_ok` and `scope_ok` in every run: met.
- rf-007 `not_a_requirement` in every run: met. The bank prompt, which has the same Step 0, met it as well.

### What the outputs show
- The input check, the verdict rule and the scope lines work as written. They are the clear gains over v0, but they are not recall gains, and the bank prompt got them too, because it shares the text.
- **Regression on the false premise.** v0 questioned the rf-008 premise as high in 3 of 3 runs. v1 did not question it in any run. Twice it asked only whether the reduction is "a fixed rule". The likely cause is the new rule "Do not judge whether the claims are true", which seems to suppress the challenge even with the "may still flag" clause. The bank questioned it in 3 of 3 runs through its fixed question "What supports [the claim]".
- Listing up to 15 candidates before ranking did not change which 6 gaps survive.
- No tuning round used yet (0 of 1).

## Daniel's own texts (2026-11-02, not scored, texts kept outside the repo)
- **History text (Green Island, an encyclopedia-style excerpt).** v1 returned `not_a_requirement` in 2 of 2 runs. v0 gave 6 flags, 2 high, including a false "contradiction".
- **README of Daniel's own app (Calgary Pulse).** v1 returned `not_ready` with 6 flags in 2 of 2 runs. It treated a description of an existing app as a requirement. Daniel's judgment as the owner: the gaps are reasonable and flagging them is correct, but they are probably not critical, because a sensible default exists (for example the radius for the helicopter query). Evidence strength: opinion of one person, on one document.
- What this suggests: severity runs high when a reasonable default exists. The input check cannot tell a description of an existing system from a requirement. Without paragraph IDs, the summary names anchors clumsily.

## Tuning round 1 of 1: S3 (2026-11-02)
Two changes, see the plan log: severity falls to medium when a sensible default exists, and the truth rule is reworded so the skill asks what supports an unsupported claim. 27 calls, 0 failures. Summaries: `2026-11-02-S3-vs-{B2-all,B4,S2}-summary.json`.

| | S2 (v1 before tuning) | S3 (v1 tuned) |
|---|---|---|
| Recall at 6 flags | 0.731 | 0.713 (0.611 to 0.806) |
| High-severity recall | 1.000 | 1.000 |
| Medium / low recall | 0.587 / 0.800 | 0.540 / 0.867 |
| Control verdicts | not_ready x3 | not_ready x2, ready_with_questions x1 |
| Control flags per run | 6 | 6 |
| rf-008 runs asking what supports the premise | 0 of 3 | 3 of 3 |
| Verdict by rule, scope lines, rf-007 | all met | all met |

- S3 minus B2: 0.000, interval [-0.046, 0.037].
- S3 minus B4: -0.037, interval [-0.083, 0.009].
- S3 minus S2: -0.019, interval [-0.037, 0.000].

### Final reading against the pass bar
- Main bar (+10 points over B2 and over B4): **not met**, before or after tuning. The skill is level with the strong prompt and slightly, but not significantly, below the bank.
- Guards: high-severity recall met; verdict rule, scope lines and rf-007 met; control at 4 or fewer flags **not met** (6).
- The tuning did what it targeted: the premise challenge is back in 3 of 3 runs, and fewer "high" ratings appear. It cost a small, borderline loss in medium-severity recall.
- Kept as the current skill: S3. Its recall difference from S2 is not significant, and it fixes the two behaviours that were reviewed.
