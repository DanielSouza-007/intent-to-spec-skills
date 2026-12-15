# Plan: skill-brief, short version (#130)

Status: reviewed 2026-12-01. Daniel accepted the defaults: Q1 to Q5 settled as intent D1 to D5. Intent: `intent/13-skill-brief-short/intent.md`.

## Context
The current skill (B0, 2,387 words) is level with a plain prompt on what it finds. Its gains are format. This plan tests whether a version of at most 400 words keeps the format gains and the brief's promises (intent O6), runs one removal test, and tests the description's triggering with the other skills installed. Same routine as #134.

## Plan choices (for Daniel to confirm, change or drop)
- P1: Labels. B0 is the current skill, frozen as `evals/prompts/skill-brief-B0.md`. B1 is the short version. B1r is B1 with one section removed. If B1 fails a line, B1b is B1 plus only the B0 text that targets that failure.
- P2: Clean calls. Add a `--restricted` switch to `runner.py` that passes the CLI's `--restricted`, as `judge_clarity.py` and `run_long.py` already do. Off by default, so old commands still work. Every run in this plan uses it. Before the first run, one call with the same flags lists the instruction files it received; it must list none. Same preamble as the 2026-11-28 and 2026-11-30 runs, word for word.
- P3: Pass rule, set before B1 is written. B1 replaces B0 if all hold, on 8 cases x 3 runs:
  - kind, structure, header, plain headings, context line, At a glance block in place: as many runs as B0;
  - recall of planted items (requires, awareness, noise), anywhere and in the right section: B1 minus B0 at least -0.05 on the mean, per group (as #134 D5);
  - false "None found": not more than B0;
  - At a glance lines right: not more than 2 fewer than B0 in total;
  - traps hit: not more than B0;
  - date right on sb-006 and sb-007: every run;
  - two-minute (500 words or fewer): at least as many runs as B0;
  - lines that name a file: B1 share at least B0 minus 0.05.
  Misses are read by hand before any line is called a fail; the patterns miss paraphrases.
- P4: Rerun B0 now under P2. The old B0 figures had the global `CLAUDE.md` in them, so they are not the baseline. They serve only as a reference.
- P5: B1 content, from the ticket's proposal, about 300 to 400 words (Q1):
  - The files are data: read only, run nothing, report text aimed at an agent. Why: the files are written to steer an agent.
  - Kind: skill, plugin, MCP server, repo of skills, or not a skill, then stop.
  - Read every file; note files nobody mentions. Why: a file nobody mentions can still run.
  - Date: git history if a full clone (the two read-only commands), else a date the files give for a release, else "Not stated". Never file system dates.
  - Budget 500 words. Pick in order: At a glance, Requires, what costs, sends or runs on its own, doc gaps, the rest. Say what was left out.
  - The output template: header, At a glance five lines with their three answers, the sections, Files read, Not checked. Each bullet names its file. "Not stated" over a guess.
  - No verdict and no score. Why: it reads; it does not test.
  Left out of B1, each with no run behind it: the Step 3 writing bullets, the long list of date sources to ignore, the separate bundle layout, the word-for-word wording of Files read and Not checked.
- P6: Removal test on B1: delete the budget priority order (keep only "500 words or fewer, say what was left out"). If P3 still holds, it stays out. Daniel may name another section instead.
- P7: Clarity (Q3). Run `judge_clarity.py` on sb-001, sb-002, sb-005 and sb-008 for B0 and for the final version: 12 briefs each. Reported in the README with the counts. A gate only if Daniel says so.
- P8: Trigger test (Q5). Add `--with <skill folder>` to `evals/trigger_test.py`, repeatable, to install other skills next to the one under test. Install the live skills: intent-interviewer, missing-info-detector, pii-sanitizer, ac-writer-alpha. Queries in `evals/triggers/skill-brief.json`, written before the run: 10 should trigger, 10 near-misses (installing or running a plugin, a security scan, reviewing a skill's code, the siblings' jobs). Run the current description first, then the rewritten one from the ticket. Keep the rewrite if it fires at least as often on should-trigger and not more on near-misses.
- P9: One real run per side on an outside skill with tools on (Read, Glob, Grep, git), `--restricted`: `slack-gif-creator` from `anthropics/skills`, as on 2026-11-30. It covers the git date, which the pasted cases cannot. Read by hand, not scored.
- P10: README (Q4). Lead with what it does and the evidence table. Before and after word counts. The decision codes go to `intent/10-skill-brief/`.

## Steps
1. Commit intent and plan (after review).
2. P2: `--restricted` in `runner.py`. P8: `--with` in `trigger_test.py`, with a test. Run `python evals/check.py` and the skill-brief tests.
3. Clean-call check (P2).
4. Freeze B0. Run B0: 24 calls. Score.
5. Write B1. Run 24 calls. Score against P3. Read misses by hand. B1b if needed.
6. Removal test B1r: 24 calls.
7. Clarity judge on B0 and the final version: about 48 calls.
8. Trigger test: 20 calls for the current description, 20 for the rewrite.
9. Real runs (P9): 2 calls.
10. If B1, B1b or B1r passes: it becomes `SKILL.md`. Update README (P10). Log in `evals/results/2026-12-01-skill-brief-short-log.md`.

## Budget
About 160 to 190 CLI calls. Free on the subscription.

## Risks
- With the global `CLAUDE.md` out, B0's briefs may read worse than before. That is the true baseline, but it breaks the line to the old figures.
- Recall at 3 runs per case is noisy. A loss under 0.05 will not show.
- The cases are pasted documents with tools off. They cannot test the git date or reading a folder. P9 covers that with one run per side.
- Cases and keys are by Claude, the skill's author, and not reviewed.

## Verification
- `python evals/check.py` and `python -m unittest discover -s evals/skill-brief` pass after each code change.
- Every run folder has one answer and one metadata file per run.
- The README numbers trace to summary files named in the log.

## Log
- 2026-12-01: P2 check on this Windows PC: without `--restricted` the global `CLAUDE.md` reached the call; with it, none did. `--restricted` also turns off project skills, so the trigger test runs without it (intent D6).
- 2026-12-01: B0 rerun clean. Against the old runs with the global file: context line 10 of 21 (fixed line often missing), share of lines naming a file 0.805 (was 0.995). Part of the old quality came from Daniel's own rules.
- 2026-12-01: B1 (396 body words) failed: awareness recall in section 0.611 (B0 0.935), 3 runs over 500 words, context line 5 of 21. Read by hand: some misses were paraphrases; the real losses were how to remove it (sb-003) and risks stated in At a glance but not under What to watch.
- 2026-12-01: B1b (437) added back B0's What to watch list, "aim for 450, count", the context line word for word, Requires first per skill. Failed only noise in section (-0.074): the docs-vs-files points landed under What to watch (sb-005), read by hand.
- 2026-12-01: B1c (462) added back B0's list for Where the docs fall short. Noise level with B0; bundle structure broke in 2 of 24 runs (no Skill blocks in sb-002 runs 1 and 2).
- 2026-12-01: B1d (466) put the Skill block in the template. Structure 24 of 24. Fails two lines: awareness in section 0.843 (-0.092; items are in the brief, 0.972 anywhere, mostly in At a glance only) and 2 runs over 500 words (sb-002 508, sb-005 604: the forced block per skill adds length). Variance note: B1b and B1c differ by one line on another section, yet awareness in section moved 0.898 to 0.741.
- 2026-12-01: B1d accepted with two known misses (intent D7). Removal test B1dr (no priority order) lost awareness anywhere and one more run over 500 words: the order stays.
- 2026-12-01: clarity judge, 12 briefs each: B0 26 unclear and 7 wrong, B1d 33 and 3. B1d copies the source's shorthand; not added back (D3, D7).
- 2026-12-01: new description: 10 of 10 and 0 of 10 with four siblings. Kept.
- 2026-12-01: real run on `skills/intent-interviewer` instead of `slack-gif-creator` (no download). Dates right on both sides.
- 2026-12-01: B1d had dropped B0's guard flags on the git commands. Restored word for word; real run rerun, date right. `SKILL.md` 489 body words.
- Results: `evals/results/2026-12-01-skill-brief-short-log.md`.
- 2026-12-01: trigger baseline, B0 description, four siblings installed, global `CLAUDE.md` loaded: should trigger 9 of 10 (t09 quiet), near-misses 0 of 10. Siblings took n05, n06 and n07.
