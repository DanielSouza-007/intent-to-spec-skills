# Baseline results, 2026-10-28

Increment 1. Plain Claude with no skill, scored under the rule set before the first run. Full numbers: `2026-10-28-B1-summary.json` and `2026-10-28-B2-summary.json`.

## Setup
- Model `claude-sonnet-5-5`, CLI 2.1.312, tools off, project settings only, fresh empty folder per run.
- B1 plain prompt (`evals/prompts/baseline-plain.md`), B2 strong prompt (`baseline-strong.md`). Prompts were committed before the first run and not edited.
- 7 documents (6 flawed, 1 control), 3 runs each, 21 runs per condition, 0 failed runs, 0 parse failures.
- 36 planted flaws. 30 in `ai-drafted` cases, 6 in `rf-003` (`ai-other-model`).
- Flag cap 10 per document, strict matching on anchor and type.

## Results under the pre-set rule
| | B1 plain | B2 strong |
|---|---|---|
| Recall | 0.843 (interval by document 0.713 to 0.926) | 0.806 (0.667 to 0.917) |
| Recall, high / medium / low severity | 0.967 / 0.746 / 1.0 | 0.933 / 0.698 / 1.0 |
| Recall, ai-drafted / ai-other-model | 0.844 / 0.833 | 0.800 / 0.833 |
| Precision over all flags | 0.433 | 0.414 |
| Flags per run | 10 | 10 |
| Flags on the control | 10 per run | 10 per run |
| Trap hits per flawed run | 0.83 | 1.0 |

B2 minus B1, paired per flaw: -0.037, interval [-0.074, 0.0]. By the rule, B2 does not beat B1 (it fails the 10-point gain and the interval test). The definitions and anchoring guidance bought nothing on this task.

## What the baselines show
1. **The 10-flag measure is near its ceiling.** Both models use all 10 flags on every document, including the control. Eight paragraphs and 10 flags leave room to flag almost everything.
2. **The control is not clean.** Most of its 10 flags per run are reasonable questions, for example duplicate requests, an "other" reason with no free text, and an order that exists but is not yet delivered. A short fictional document always has gaps. Precision and false alarms are therefore unreliable as measures here.
3. **Strict type matching costs recall.** Sampling B1 run 1, correct flags with a different label than the key were scored as misses. Examples: "promptly" flagged as untestable instead of ambiguous (rf-002 F3); the fraud-score outage flagged as a hidden assumption instead of an edge case (rf-003 F3); the unnamed escalation target flagged as an edge case instead of a missing actor (rf-002 F5); the unnamed price-difference settler flagged as an edge case (rf-004 F5).
4. **Some misses may be real.** The printer or oversize-box gap (rf-002 F1) and the tracking-number assumption (rf-002 F4) scored 0 in all 3 runs of both prompts under strict matching. In the one run read (B1 run 1), no flag touched either. The other runs were not read, so a type mismatch cannot be ruled out.
5. **B2 is not better than B1**, and both find the high-severity flaws almost always (0.93 to 0.97).

## Adjudication log (valid extras seen in B1 run 1; keys not changed)
Genuine unplanted gaps that a careful analyst would raise. Logged, not counted as hits and not added to any key.
- rf-001 P7: what if the original payment method is closed or expired.
- rf-002 P7: is "over 50 dollars" before or after discounts, tax and shipping.
- rf-002 P5: criteria to separate defective, damaged and acceptable.
- rf-002 P2: what happens if the label expires before the customer ships.
- rf-003 P3: does the $200 total include earlier refunds.
- rf-003 P9: store credit swapped in with no customer consent and no named decider (predicted in the plan).
- rf-004 P5: what "the same share of any discount" means.
- rf-004 P8: does the one-exchange limit apply per order or per item.
- rf-005 P6: who puts a request On hold and who resolves it.
- rf-006 P2 and P8: whether denied requests create records, and how "only the owner" is enforced for an emailed PDF.
- rf-000 (control): duplicate requests, "other" reason with no detail, undelivered orders, units within an item.
Only run 1 of B1 was read. B2 and the other runs were not adjudicated.

## Exploratory diagnostics (chosen after seeing the data; not the pre-set rule)
Recall using only the first N flags, 36 flaws:
| | B1 | B2 |
|---|---|---|
| Strict, 10 flags | 0.843 | 0.806 |
| Strict, first 6 | 0.565 | 0.620 |
| Strict, first 4 | 0.407 | 0.454 |
| Location only (any type), 10 flags | 0.981 | 0.935 |
| Location only, first 6 | 0.630 | 0.769 |
| Location only, first 4 | 0.463 | 0.593 |
B2 was told to put the most important flags first. B1 was not. At a small flag budget the difference between prompts shows. This suggests the useful measure for a checking skill is recall within a small flag budget, ranked by importance, matched by location. That is not adopted. It is parked for the detector's plan.

## Re-scored under the detector measure (added 2026-10-28, from the same raw output, no new calls)
Measure from `intent/02-detector/plan.md`: first 6 flags only; a flag first tries a strict match, then falls back to a match on the accepted anchor alone, except for the catch-all anchor `DOC`, where the type must match. This measure was chosen after seeing the baselines.
| | B1 plain | B2 strong |
|---|---|---|
| Recall | 0.611 (interval by document 0.491 to 0.704) | 0.713 (0.611 to 0.787) |
| Recall, high / medium / low severity | 0.900 / 0.429 / 0.800 | 1.000 / 0.556 / 0.800 |
| Precision over scored flags | 0.524 | 0.611 |
| Trap hits per flawed run | 0.17 | 0.06 |
B2 minus B1, paired per flaw: +0.102, interval [0.056, 0.148]. At 6 flags B2 does beat B1 under the decision rule. B2 was told to put the most important flags first and B1 was not, so this partly measures ranking.
Summaries: `2026-10-28-B1-cap6-summary.json` and `2026-10-28-B2-cap6-summary.json`.
Correction: the exploratory "location only" figures above (0.630 and 0.769 at 6 flags) were slightly generous, because a flag anchored to `DOC` matched any `DOC`-anchored flaw regardless of type. The corrected figures are the ones in this section.

## Limits
- Synthetic, short, fictional documents with deliberate flaws. A score here is not proof of value on real documents.
- No case is human-authored. One case is from another Claude model.
- One model, one CLI version, one day. The model ID could not be confirmed as a fixed snapshot.
- Intervals from 6 flawed documents are wide.
- Adjudication covers one run.

## Parked decisions (for the detector's plan)
- Primary measure: flag budget (4, 6 or 10), type or location matching, ranking.
- Whether to make the cases harder (longer documents, subtler flaws, realistic noise).
- Whether the control can be made truly clean, or whether false alarms should be measured another way.
- Held-out cases and a human-authored case.
