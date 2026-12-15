---
id: 13-skill-brief-short
status: accepted
owner: Daniel
template: v1
---
# Intent: skill-brief, cut to what the evidence supports

History: Drafted by Claude on 2026-12-01 from ticket #130, its proposal comment, the audit docs/research/skill-audit-2026-11-30.md (not published) and Daniel's words in the session. No interview. Changed 2026-12-01: Q1 to Q5 settled by Daniel in the plan review (D1 to D5). Status corrected 2026-12-14: Daniel accepted the plan and adopted the result on 2026-12-01 (D1 to D7); the file still said draft.
Ticket: #130. Follows: `intent/10-skill-brief/` (D1 to D14), `intent/11-detector-short/` (same routine), the "Keeping skills lean" rules in `CLAUDE.md`.

## Problem
Daniel: "a skill that could be 100 words is becoming a folder with 5k words". `skill-brief` is now the largest live skill: `SKILL.md` is 2,387 words. Its own tests show it is level with a plain prompt on what it finds. Its gains are format: requirements first, sources named, length. Several rules were added after single runs and never tested by removal. The clarity rules did not reach clean briefs. Nobody has checked whether the description makes the skill fire on its own.

## Evidence
- Finds more than a plain prompt: not met, level on requires, awareness and noise (1.00 against 0.90 to 1.00). Verified primary, `evals/results/2026-11-28-skill-brief-log.md`.
- Gains on format: requires first 6 of 6, view of the whole for a plugin 2 of 2 (plain 0 of 2), 70% of bullets name a file (plain 47%). Verified primary, same log.
- Clarity rules (D11): unclear lines in 9 briefs fell from 34 to 23, wrong lines stayed at 3, no brief was clean; 2 of 14 runs went over 500 words. Model judge, rough. `evals/results/2026-11-30-skill-brief-clarity-log.md`.
- Earlier scored runs let the global `CLAUDE.md` through, and it asks for plain, short sentences. So the old length and reading figures mix the skill's rules with Daniel's own. Verified primary (that log, Setup).
- That a short version keeps the format gains: forecast (Claude). The detector went from 1,317 to 440 words, level on every pass line (#134).

## Proposed outcome
- O1: A short `SKILL.md` of at most 400 words, or a written reason why more stays.
- O2: The current and short versions run side by side on the 8 existing cases, same model, same preamble, same CLI, with the global `CLAUDE.md` kept out. The README shows the result against a pass rule set before the runs.
- O3: At least one removal test on the short version.
- O4: A trigger test of the description, with the skill installed and the other live skills installed next to it, so the near-misses compete. Result in the README.
- O5: The README leads with what the skill does and the evidence; before and after word counts and scores are in it. The decision codes move out.
- O6: The brief's own promises stay: At a glance block, Requires, sources named, "Not stated" over a guess, no verdict, 500 words or fewer (intent 10, O1 to O11, D12 to D14).

## Affected users and systems
- Users: Daniel, and anyone who installs the skill.
- Systems: `skills/skill-brief/`, `evals/runner.py`, `evals/skill-brief/` (cases sb-001 to sb-008, `score_brief.py`, `judge_clarity.py`), `evals/trigger_test.py`, the Claude CLI on Daniel's subscription.

## Constraints
- C1: Free. Subscription only.
- C2: The 8 cases, their keys and `glance-expected.json` stay as they are (hook, repo rule).
- C3: A rule that stays in the short version names the run it fixes (CLAUDE.md, "Keeping skills lean").
- C4: Sonnet 5.5 at the CLI default effort, as before.
- C5: No global instruction file reaches the eval calls. This Windows PC has a global `CLAUDE.md`, and `runner.py` does not keep it out today.

## Not in scope
- N1: What 1.0 needs: the shareable page, the final name (goes to: #126).
- N2: New cases or real skills as scored cases.
- N3: Changing what the brief must contain (O6). This is a cut, not a redesign.

## Open questions
- Q1: Target length: at most 400 words (the detector's bar), or the ticket's ~300? Settled: D1.
- Q2: Pass rule for keeping the short version (plan P3). Settled: D2.
- Q3: The clarity judge: a gate in the pass rule, or reported only? It is a model judge, rough, and the old "before" figures had the global `CLAUDE.md` in them. Settled: D3.
- Q4: The decision log now at the top of the README: move it to `intent/10-skill-brief/`, or drop it from the README and leave it in the intents only? Settled: D4.
- Q5: The trigger test with sibling skills installed needs a small change to `evals/trigger_test.py`. Build it here, so #132 reuses it? Settled: D5.

## Decisions so far
- D1: 2026-12-01: at most 400 words (Daniel, "Accept defaults").
- D2: 2026-12-01: pass rule as in plan P3 (Daniel, same).
- D3: 2026-12-01: the clarity judge is reported, not a gate (Daniel, same).
- D4: 2026-12-01: the decision codes leave the README and go to `intent/10-skill-brief/` (Daniel, same).
- D5: 2026-12-01: build `--with` in `evals/trigger_test.py` inside this ticket (Daniel, same).
- D6: 2026-12-01: the trigger test runs with the global `CLAUDE.md` loaded, recorded as a limit. Reason: the CLI's `--restricted` keeps it out but also turns off project skills, so nothing can fire (checked by a probe). Exception to C5 for the trigger test only (Daniel, "Run with it, note it").
- D7: 2026-12-01: B1d (466 body words) is the candidate. It misses two lines of plan P3: awareness recall in section 0.843 against B0's 0.935 (anywhere 0.972 against 0.982; the facts sit in At a glance, not again under What to watch), and 2 of 24 runs over 500 words (508, 604). Both go in the README as known limits. Over 400 words (D1) because each of the four add-backs targets a measured failure (plan log). No further add-back rounds (Daniel, "A, accept B1d").
