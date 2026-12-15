# Increment 2 plan: missing-information detector

Status: APPROVED 2026-10-28 by Daniel. The open questions in the intent are settled as proposed: a 6-flag budget; 4 or fewer flags per run on the control; documents with paragraph numbers are tested, others anchor by a short quote and are not tested. Daniel can overrule any decision. Vertical slice rule applies: only what the detector needs.
Intent: `intent/02-detector/intent.md`. Ticket: #3. Parked items this plan unparks: #25.

## Closing note (2026-10-28): stopped after skill v0
Daniel chose to stop and write up the result. Steps 1 to 6 done. Skill v0 was scored on the development cases and did not meet the target (+0.019 over B2, interval crossing zero; control 6 flags; high-severity 0.967 against 1.000). Tuning rounds used: 0 of 3. Not done: tuning (step 7), held-out cases (step 8; dropped, because nothing was tuned), a held-out run (step 9), the video. Write-up: `docs/detector-writeup.md`. Results: `evals/results/2026-10-28-detector-log.md`.

## Approach in one paragraph
Settle and record the measure first, and re-score the existing baselines under it with no new calls. Commit the target before writing the skill. Write the skill, tune it a few times on the development cases, then freeze it. Only then write the held-out cases and run everything once. Report against B2.

## The measure (chosen after seeing the baselines; disclosed)
Increment 1 showed that the 10-flag measure is near its ceiling because plain Claude fills its flags. This plan therefore changes the primary measure. The change was made after seeing B1 and B2, not before. The write-up says so.
- **Flag budget: 6.** Only the first 6 flags of a run are scored. Skill output is ordered most important first. B2 was asked to order its flags the same way. B1 was not asked to rank, so it is the weaker comparison.
- **Matching:** a flag first tries a strict match (accepted anchor and accepted type). If none, it matches a flaw by accepted anchor alone. Each flag matches at most one flaw. Type is informational.
- **Primary comparison:** skill versus B2 at the same budget, paired per flaw, interval from resampling documents.
- **Decision rule (set now):** the skill beats B2 only if the paired recall difference is at least 10 points, the 95% interval excludes zero, and the skill uses no more flags than B2.
- **Second criterion, honest coverage (PROPOSED thresholds):**
  - On the control, the skill returns 4 or fewer flags per run on average (B1 and B2 return 10).
  - Every run includes the coverage statement. A run without it counts as a failure.
  - On the flawed documents, the skill does not return fewer high-severity finds than B2 (no loss on the flaws that matter most).
- **Reported, not decided on:** precision, recall by severity and by authorship, unmatched-flag adjudication on a sample.
- **Re-scored baselines:** B1 and B2 are re-scored under this measure from the existing raw output. No new calls. Their numbers under the old and new measure are both kept.
- A null or negative result goes in the write-up.

## Target (committed before the skill is written, 2026-10-28)
Baselines re-scored at 6 flags, strict then location matching (steps 2 and 3 done; numbers in evals/results/2026-10-28-baseline-log.md (not published)):
- B2 recall 0.713 (interval 0.611 to 0.787). B1 recall 0.611.
- To beat B2 under the decision rule, the skill needs a paired recall difference of at least +0.10, with an interval that excludes zero. In practice: a recall of about 0.81 or higher, from the same 36 flaws, with no more flags than B2.
- Control: the skill returns 4 or fewer flags per run on average. B1 and B2 return 6 when capped at 6 (10 uncapped).
- Matching rule note: `DOC`-anchored flags always need a matching type, because `DOC` is a catch-all. Anchors on P1 for omissions are the generous spot in the location fallback; this is a known limit.

## Skill design
File: `skills/missing-info-detector/SKILL.md` plus a README.
- Input: one markdown requirement document, with paragraph IDs if present.
- Output, one JSON object: `{"verdict": "gaps_found" | "no_major_gaps", "checked": [...], "not_checked": [...], "flags": [{"anchor", "type", "severity", "question"}]}`. Flags are ordered most important first, at most 6.
- Method in the skill: for each paragraph ask what an agent would have to guess; rank by cost of a wrong guess; drop questions that a reasonable agent would answer correctly anyway; say when the document has no important gaps.
- Human-first step: when a person is present, the skill first asks them to write what they expect is missing or risky. The test harness cannot do this, so it is described in the skill and not measured.
- Uses the same seven flaw types for labels.
- It does not rewrite the document, give legal advice, or invent facts.

## Test setup
- Same runner and clean-run flags as increment 1. The skill text is placed in the prompt, with the same output-format rules. Known limit: this tests the instructions, not discovery.
- Conditions: B1, B2 (existing), S (the skill).
- 3 runs per case per condition. Development cases: rf-000 to rf-006.
- Held-out: 2 new cases, see below.

## Steps, in order
1. Daniel approves the measure and the decision rule (this document).
2. Scorer change: add the flag budget and the strict-then-location matching. Hand-checked tests first, then re-score B1 and B2. Record both sets of numbers in the results log.
3. Commit the target: B2 recall at 6 flags under the new measure, and the gain the skill must show.
4. Write the skill v0. Smoke-test on a throwaway document.
5. Run S on the development cases. Read the transcripts of misses and unmatched flags. Commit each version with its score.
6. Tune at most 3 times, only on development cases and only on what the transcripts show. Stop earlier if the rule is met. Freeze the skill and commit it with a tag. No edits after this.
7. After the freeze, write 2 held-out cases (by another model, flaw lists approved by Daniel). Hash them and keep them outside the repo.
8. Run S, B2 and B1 once on the held-out cases. Report development and held-out results separately.
9. Report against the decision rule. Read a sample of unmatched flags for the adjudication log.
10. Skill README, a one-page write-up of design choices, and one short video (plain Claude and the skill on the same document).

## Files created
`skills/missing-info-detector/SKILL.md` and `README.md`, updates to `evals/score.py`, `evals/report.py` and `evals/test_score.py`, results logs and summaries under `evals/results/`, held-out hashes in evals/heldout.sha256 (not published), the write-up in `docs/`.

## Risks
- **Overfitting to six development documents.** Mitigation: at most 3 tuning rounds, a freeze, and held-out cases written after the freeze.
- **The measure was chosen after seeing the baselines.** Mitigation: disclosure, and both old and new numbers kept.
- **The skill wins by saying less.** Mitigation: the second criterion requires no loss on high-severity flaws.
- **The control is not truly clean.** Mitigation: its threshold is a rough guide, and valid extras are adjudicated.
- **Gains do not transfer to real documents.** Mitigation: say so in the write-up. Do not claim more.
- **One model, one day.** Mitigation: record versions; note the limit.

## Budget (my estimate, not measured)
| Item | Hours |
|---|---|
| Scorer change, tests, re-score | 4 |
| Skill v0 and up to 3 tuning rounds | 12 |
| Held-out cases (other model, hashing) | 4 |
| Runs, adjudication and analysis | 5 |
| Skill README and write-up | 3 |
| Video | 3 |
| Total | about 31 |
The ticket size for this skill is about 30 hours.

## Done when
- The skill is committed, frozen and tagged, with a README.
- B1, B2 and the skill are scored on the development cases and, once, on the held-out cases, under the decision rule.
- The result is reported against the rule, including if it fails.
- The write-up and one video exist.
- #3 is closed and the parked items in #25 are built or dropped with a reason.
