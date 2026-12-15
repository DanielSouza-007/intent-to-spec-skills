# Intent interviewer v1: what we found

Increment 3, 2026-10-31 to 2026-11-06. Ticket #4. Skill: `skills/intent-interviewer/SKILL.md` with `coverage-model.md` (v1). Plan and decisions: `intent/03-interviewer/plan.md`. Numbers: the logs in `evals/results/` named below.

Drafted by Claude, 2026-11-06. Daniel reviews after merge; changes come as a follow-up.

## The question
A person hands an AI agent a few sentences. The what and why stay in their head. Can a skill interview them, from whatever they have, and write an `intent.md` that recovers what is missing without inventing anything? And does it beat plain Claude given the same template?

## How it was tested
The skill maps the input against a coverage model, asks one open question about the biggest gap, re-ranks, and stops at 10 questions. Unknowns become open questions.
- **Simulated interviews:** 8 starts from 6 fictional cases (an idea, a draft or a document). A simulated person answers from a hidden brief with 46 scored facts. A judge (3 votes) labels each fact recovered, partial, open, missing or invented.
- **Rivals:** B0 (no questions), B3 (a plain 103-word interview prompt) and, added after the first score, B4 (a strong 265-word prompt). Sonnet 5.5 and Opus 5.5.
- **Pass bar, set before the skill was written:** recovered at least 0.393 (B3 + 10 points) with the interval above zero, and invented facts no higher than B3 (0.00).
- **One timed real interview** with Daniel, on his F1 Lap Lab app, for the playbook metric: time from first message to committed `intent.md`.

## Result
| | B3 plain | B4 strong | Skill (S) |
|---|---|---|---|
| Recovered share, Sonnet | 0.293 | 0.630 | **0.685** |
| Recovered share, Opus | 0.500 | 0.696 | 0.652 (high effort) |
| Left as open question, Sonnet | 0.265 | 0.067 | 0.052 |
| Invented per run, Sonnet | 0.00 | 0.12 | 0.06 (1 in 16) |
| Kept one question per turn, Opus | no (2 of 8 over cap) | no (8 of 8 over cap) | yes (16 of 16) |
| Questions per run, Sonnet | 4.2 | 8.3 | 8.8 |

Sources: `2026-10-31-interviewer-baseline-log.md`, `2026-11-03-interviewer-S-log.md`, `2026-11-05-interviewer-grid-log.md`, `2026-11-06-interviewer-opus-log.md`. B4 and the 2026-11-05 cells are 1 run per start; S on Sonnet is 2.

- **Against B3:** +0.391, interval 0.341 to 0.439. Recovered bar **met**.
- **Invented facts:** 1 in 16. The 0.00 bar is **not met**. Score frozen as is, no tuning round (Daniel, 2026-11-05).
- **Against B4:** +0.043, interval -0.056 to 0.121. **Level.**
- **Opus against Sonnet:** -0.033, interval -0.174 to 0.110. **Level.**

**Timed real interview** (`2026-11-06-timed-interview-f1.md`): 8 min 20 s from first message to commit. 6 min 22 s interview, 1 min 43 s review, 10 questions, 0 edits by Daniel. 3 rule breaks, 1 invented fact. The output was thin (see below).

## What this means
- **The skill is level with a strong prompt, and clearly better than a plain one.** Most of its gain over B3 comes from things B4 also does: use the question budget, keep going after "I don't know", and check a list of areas. Same finding as the detector: this is the second skill where a strong prompt closes the gap.
- **The claim (Daniel, 2026-11-05):** the skill packages expert prompting. A person with no time or skill to write a strong prompt gets about the result of one, the same way each time. Not claimed: better than a skilled prompter, or faster. Prep time saved is not measured.
- **The clearest effect is discipline, not recall.** With the skill, Opus kept one question per turn in 16 of 16 runs. With B4, Opus broke it in 8 of 8. On one run set.
- **The prompt matters more than the model.** Changing the prompt adds 20 to 28 points. Changing the model is level in every row.
- **Known weak spot: inference written as fact.** Every invention read so far (S on Sonnet, S on Opus, B4 Opus) is an unclear draft line copied as a settled rule. B4 Sonnet's one invention was not read. In the real interview it took a new form: "Fans and recruiters only view the page", from "the page gets the data, not the fans".
- **The real interview: fast, but the input decides quality.** The first message was "ok let's go", not a starting text. The intent covers the whole UI and misses the problem the run was set up for (comparing laps on the speed chart is hard). Three of ten answers were "unsure", "no final state" or "already answered"; the skill recorded them as open questions and moved on. 8 minutes is the time to a committed file, not to a good one.
- **The skill's self-report is not reliable.** It miscounted its questions (9, not 10) and missed two of three rule breaks.

## Limits
- Simulated people, Claude-written briefs, 6 fictional cases, no held-out set. 1 or 2 runs per start, so intervals are wide. "Level" means the test cannot tell them apart.
- B4 was written by Claude after seeing S results. Over-cap Opus runs are kept in the scores, flagged.
- The coverage model is Claude's draft, accepted unchanged as v1.
- One real interview, by the skill's author, with an empty start. Daniel had seen candidate solutions before the run; none of them showed in his answers.
- The playbook metric comes from Anthropic's AI-Native SDLC Playbook (secondhand for this repo; the document is not in it). One run of it is a data point, not a measure.

## What would change the conclusion
Real people other than the author, with and without the skill, from a written starting text. Held-out cases with briefs not written by Claude. Interviewer v2 (#44), scored again. The five fixes from the real interview (run log) are in #50.
