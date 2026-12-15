# Increment 2 intent: missing-information detector

Status: ACCEPTED 2026-10-28 by Daniel ("Looks right"). Drafted by Claude from Daniel's answer ("agree 1 and 3") and the increment 1 results. The open questions below are settled in the plan review.
Ticket: #3. Follows: intent/00-umbrella/intent.md (not published), intent/01-evaluation-kit/ (not published).

## Problem
Someone hands an AI agent a requirement. The agent builds what the text says and guesses the rest. The person usually does not see the gaps, because they know what they meant.

Plain Claude can already list gaps. In increment 1, plain Claude found 84% of the planted flaws in short fictional documents. But it does it by flagging almost everything: 10 flags every time, even on a document with no planted flaws. A person cannot read 10 mixed questions per page and know which three matter. The value of a detector is not finding more gaps than plain Claude. It is giving the person the few that matter, and being honest about what it did not check.

## Proposed outcome
A skill, the missing-information detector, that reads one requirement document and returns:
1. **Fewer, better flags.** A short list, at most 6, ranked by how likely each gap is to make an agent build the wrong thing. Each flag has a location, a severity and one question for the human.
2. **Honest coverage.** A statement of what it checked and what it did not. When it finds nothing important, it says so instead of padding the list.

Design rule (not scored by the script): the reader writes down what they expect is missing or risky before they see the flags. The research on anchoring is the reason. The test harness runs without a human, so this step is not measured.

What done looks like:
- The skill exists as a markdown skill in `skills/`, with a short README.
- On the development cases, it finds more of the planted flaws within its first 6 flags than the strong baseline B2 does, by the rule set in the plan.
- On a clean document it returns far fewer flags than B2 and states that nothing important was found.
- It is checked once on held-out cases written after the skill is frozen.
- One short video shows plain Claude and the skill on the same document.
- A one-page write-up says what worked, what did not, and where the result is weak.

## Affected users and systems
- User: anyone who gives an AI agent a requirement or an `intent.md` and wants to know what is missing before the agent builds.
- Systems: Claude Code skill (markdown), the increment 1 evaluation kit, the Claude CLI for test runs.

## Constraints
- Free. Same model and clean-run setup as increment 1.
- Fictional store documents only. No employer material.
- The baselines and their prompts are frozen. The skill competes against B2 at the same flag budget.
- The measure for this increment was chosen after seeing the baselines. This is disclosed in the plan and in the write-up.
- Tune on the development cases a limited number of times. The held-out cases are written after the skill is frozen.
- Scores show ability on planted flaws, not proven value on real documents. The write-up says so.
- No legal or compliance judgments.

## Not in scope
- Rewriting the document or writing the spec.
- The interview (#4), criteria (#5), the gate (#6).
- Testing whether the skill triggers by itself. The test puts the skill text in the prompt, so it tests the instructions, not discovery.
- Testing the human-first step with real people.

## Open questions (settled 2026-10-28 in the plan review, as proposed)
- Is a flag budget of 6 right, or 4 or 5? The plan proposes 6.
- What counts as "far fewer" flags on a clean document? The plan proposes 4 or fewer per run, against 10 for B1 and B2. The control document is not truly clean, so this is a rough guide.
- Does the skill need to handle documents with no paragraph numbers? Real documents rarely have them. The test documents do. The plan proposes that it anchors by paragraph ID if present, otherwise by a short quote, and that only the first is tested.
