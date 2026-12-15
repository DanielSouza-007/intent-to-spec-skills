# intent-interviewer

Status: v1.1. Scored as v1 on 2026-11-05 (ticket #4): recovered target met, invented-facts bar not met. v1.1 (2026-11-06, #43) writes template v1 with front matter and item IDs; questions unchanged, not rescored. Write-up: `docs/interviewer-writeup.md`. Intent and plan: `intent/03-interviewer/`.

## What it does
Interviews a person about an idea and writes `intent.md` in the project template. It starts from any input: a sentence, a draft or a document. It maps the input against a coverage model, then asks one open question at a time about the biggest gap, at most 10. It does not suggest answers. Unknowns become open questions with an owner. It does not fill gaps with guesses.

## Example
Input: a fictional refund draft with gaps. P2 allows 30 days for a request; P6 declines after 14. **The person answering is simulated by a model.**

Two of the 10 turns:

> **Interviewer:** P2 says a customer can request a refund within 30 days of delivery, and P6 says requests received more than 14 days after delivery are declined, so how long does a customer have to request a refund?
>
> **Person:** 30 days from delivery. The 14 days in P6 is left over from an old policy and is wrong. Oh, and gift purchases are a bit of a headache, but anyway.
>
> [...]
>
> **Interviewer:** You said gift purchases are a bit of a headache - what happens today when a refund is requested for a gift purchase?
>
> **Person:** The gift recipient can request the refund. It is paid as store credit to the recipient, not to the buyer's card.

From the `intent.md` it wrote (trimmed):

> - Priya (support lead) approves every request. Tom (finance clerk) then issues the money in the payment system.
> - Gift purchases: the gift recipient can request the refund. It is paid as store credit to the recipient, not to the buyer's card.
>
> [...]
>
> ## Open questions
> - How is an item judged defective, and who decides? (owner: the person who wrote the draft)
> - What happens to a request when Priya does not approve it? (owner: the person who wrote the draft)

Source: a saved scored run of v1, 2026-11-03 (`evals/results/raw/2026-11-03-S-interview/rf-001-doc-run1-transcript.json` and `-intent.md`). v1.1 asks the same way but writes a newer file format.

## When to use it, when not to
- **Use it** when you have an idea or a rough draft and want it written down as an intent an AI agent can build from.
- **Use it** when you have no time or skill to write a strong interview prompt yourself. It gives about the result of one, the same way each time.
- **Do not use it** to check a finished intent or spec. Use `missing-info-detector` for that.
- **Do not expect** it to judge whether the idea is right. It writes down what you say.

## How to use it
Install the plugin (see the [root README](../../README.md#install)), then ask: "Interview me about this idea and write intent.md: <one to three sentences>". Without the plugin, give Claude Code the path to `SKILL.md` in this folder.

1. Start with one to three sentences on what you want and why. An empty start ("ok let's go") gives a thin intent: the questions then cover the whole topic, not your problem.
2. Answer in your own words. "I don't know" is a valid answer; it becomes an open question.
3. It stops when no high gap is left, or after 10 questions, and writes the file.
4. Check the History line: "Not covered" names the areas it did not get to. Open questions are under their own heading.
5. To go deeper, run it again with the produced `intent.md` as input. This is not tested.

The intent template is `template.md` in this folder. The scored runs used the same template from `intent/TEMPLATE.md`; this path change was not rescored.

## Tested on
- **Model:** Claude Sonnet 5.5 at the CLI default effort (the scored result). Also Opus 5.5 at high effort: level with Sonnet, about 55% slower, always uses all 10 questions. Sonnet is the recommended default.
- **Cases:** 8 starting inputs from 6 fictional single-feature refund ideas, written by Claude. A simulated person answers from a hidden brief. A judge checks which hidden facts reach `intent.md` and which facts are invented. 2 runs per start.
- **Real use:** one timed interview by the skill's author, on the author's own app (2026-11-06, Sonnet): 8 min 20 s from first message to committed file, 10 questions, 1 invented fact.

## Evidence and its strength
| Claim | Result | Strength |
|---|---|---|
| Recovers more than a plain prompt | 0.685 against 0.293 (+39 points, interval 0.341 to 0.439) | Verified primary, simulated, 16 runs |
| Same as a strong prompt | 0.685 against 0.630, level | Verified primary, simulated, 8 runs per side |
| Keeps one question per turn | 16 of 16 runs on Opus; a strong prompt broke it in 8 of 8 | Verified primary, one run set |
| Does not invent facts | Not met: 1 in 16 runs on Sonnet, 2 in 16 on Opus, 1 in the real run | Verified primary |
| Saves prep time | Not measured | Opinion |

Logs: `evals/results/2026-11-03-interviewer-S-log.md`, `2026-11-05-interviewer-grid-log.md`, `2026-11-06-interviewer-opus-log.md`, `2026-11-06-timed-interview-f1.md`.

## Known limits
These are limits of what was tested, not bugs.
- Tested only on small, single-feature, fictional ideas, with one simulated person.
- Not tested on work that spans several systems or several stakeholders.
- It does not go beyond a strong prompt. Its value is that nobody has to write that prompt.
- It can write an inference or an unclear draft line as a settled fact. Read the facts in the result before you build from it.
- The test pastes the skill text into the prompt, so it tests the instructions, not whether the skill triggers by itself.

## Files
- `SKILL.md`: the method.
- `coverage-model.md`: what a complete intent must answer and how to rank a gap. Owned by Daniel.
