# Timed real interview: plan

Drafted 2026-11-06 by Claude. Status: done, run 2026-11-06 (status corrected 2026-12-10; it still said draft). Q1 and Q2 below were settled by how the run was made: Sonnet, with interview and review time both reported. Ticket #4 (still owed: one timed real interview, playbook metric).

## What this run is
One interview, two purposes.
1. **Real use.** The intent for the first UI feature of F1 Lap Lab (a private repo): comparing drivers' laps on the speed chart is hard. The intent then goes to spec and build.
2. **Test.** The timed real interview owed on #4. Playbook metric: time from the first message to a committed `intent.md`.

## Fixed before the run
- **Skill version:** `skills/intent-interviewer/` at `b68bfb3` (SKILL.md, coverage model v1, template v1). Record the commit in the run log. If the skill changes before the run, record the new commit and say so in the write-up.
- **No skill edits during the run.** Problems found are noted and fixed afterwards, as a new version. The run is not repeated to get a better result.
- **Skill and template copied, done 2026-11-06:** skill and template copied from intent-to-spec b68bfb3, unchanged (git hashes checked equal).
  - `skills/intent-interviewer/` (SKILL.md, coverage-model.md, README.md) -> `app-repo/.claude/skills/intent-interviewer/`
  - `intent/TEMPLATE.md` (v1) -> `app-repo/intent/TEMPLATE.md`
  - Template changes wait until after the interview.
- **Interviewer:** a fresh Claude Code session opened in the `app-repo` folder, using the project skill `intent-interviewer`. Fresh, so it cannot use this conversation as input.
- **Model:** Sonnet, the model the skill was scored on (S 0.674). Opus results were dropped by the freeze decision.
- **Output path:** `app-repo/intent/01-lap-comparison/intent.md`. Folder name given to the interviewer as the intent id.

## Input
Daniel writes the starting input himself, one to three sentences, before the clock starts. Not the problem list from the planning conversation.

Known bias, to state in the write-up: Daniel has already seen candidate solutions (hover readout, zoom, delta chart, dashed teammate lines). His answers may lean to those. This is normal in real use; it is a limit for the test.

## During the run
- Clock starts at the first message to the interviewer. Clock stops at the commit of `intent.md` in `app-repo`.
- Daniel answers in his own words. Voice dictation is fine. "I don't know" is a valid answer.
- Nobody helps with answers. No other session in the loop.
- Cap: 10 questions, from the skill.

## Recorded
| Measure | How |
|---|---|
| Total time | First message to commit, from transcript and commit timestamps. |
| Interview time vs review time | Time to the draft, then time Daniel spends editing it. |
| Questions asked | Count. Also: did it hit the cap? |
| Rule breaks | More than one question per message, suggested answers, asking what the input already answered. |
| Invented facts | Every fact in `intent.md` traced to the input or an answer. Each fact with no source is a fail (the known weak point). |
| Daniel's edits | Number of changes before commit, and what kind: wrong fact, missing fact, wording. |
| Not covered | The skill's own "Not covered" line. |

## Where results go
- `app-repo/intent/01-lap-comparison/intent.md` (the real output).
- In this repo: the transcript export and a short run log (the measures above), for example `evals/results/<date>-timed-interview-f1.md`. Location decided by the #4 write-up session.

## Not part of this run
- The spec, the design-system choice and the build. They follow, but are not timed.
- Changes to the skill or the coverage model.
- The video. Batched with the others.

## Open for Daniel
- Q1: Is Sonnet right, or should the run use the model you use day to day? (owner: Daniel)
- Q2: Does review time count toward the metric, or only interview time? The playbook metric ends at a committed file, so this plan counts both, reported separately. (owner: Daniel)
