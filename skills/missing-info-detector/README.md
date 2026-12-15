# missing-info-detector

Status: v1.2, 2026-12-07: text reply by default, JSON or both on request; 529 words (ticket #152, intent `intent/14-detector-reply-format/`). v1.1, 2026-12-01: cut from 1,317 to 440 words with no measured loss (ticket #134, intent `intent/11-detector-short/`). v1 (2026-11-02, ticket #30) is `evals/prompts/detector-S3.md`; write-up `docs/detector-v1-writeup.md`. v0 is only in the private history.

## What it does
Reads one requirement document and gives a dry verdict first: not ready, ready with questions, ready, or not a requirement. The verdict follows a fixed rule from the flags. Then it returns at most 6 ranked questions about what an AI agent would have to guess, plus a statement of what it checked and did not check. It does not rewrite the document.

## Example
Input: a fictional refund requirement saved as `refunds.md`. Three of its paragraphs:

> **P2. Eligibility.** A customer can request a refund within 30 days of delivery. [...]
>
> **P3. Handling.** After a customer submits a request, it is processed and the customer gets their money back.
>
> **P6. Late requests.** Requests received more than 14 days after delivery are declined.

Asked "What is missing in refunds.md?", the skill replied (trimmed):

> **Not ready.** The refund window contradicts itself (P2, P6), and the document does not say who approves a request, when money is released, or how an item is judged defective or in acceptable condition (P3, P4).
>
> 1. **P2 / P6, high (contradiction):** Is the refund window 30 days or 14 days after delivery? If both apply, what happens to a request made on days 15–30?
> 2. **P3, high (missing actor):** Who or what approves or declines a request: staff, automatic rules, or both?
>
> [4 more questions and "Checked" trimmed]
>
> **Not checked**
> - Whether the claims are true.
> - Whether the numbers add up.
> - Whether this is the right thing to build.
>
> [2 more lines trimmed]

Source: one run with the skill installed, 2026-12-07 (`evals/results/raw/2026-12-07-detector-real/real-plain.txt`; document `evals/cases/rf-001/document.md`). A personal instruction file was loaded, which may affect style. This reply names the flag type in brackets, although the skill puts the type in JSON only.

## When to use it, when not to
- **Use it** on a requirement, an `intent.md` or a spec, before an AI agent builds from it.
- **Use it** to check the output of `intent-interviewer`. This pairing is not tested.
- **Do not use it** to check whether the content is true, whether the numbers add up, or whether the idea is right. A requirement can be complete, clear and wrong. That judgment stays with a person, at the intent stage.
- **Do not use it** on text that is not a requirement. v1 checks this first and stops with "not a requirement". It cannot yet tell a description of an existing system from a requirement.

## How to use it
Install the plugin (see the [root README](../../README.md#install)), then ask: "What is missing in <file>?". Without the plugin, give Claude Code the path to `SKILL.md` in this folder.

Give it the document, or ask "what is missing in this?" with the text pasted. It replies in text: the summary with the verdict first, numbered flags with an anchor, severity and question, then what was checked and not checked. Ask for "JSON" to get one JSON object instead (it also carries the flag type), for example from a script. Ask for "both" to get the text and then the JSON. Answer the questions in the document, or use `intent-interviewer` to write a full intent.

v1 also asked the person what they expected first, and summarised their answers afterwards. Neither was ever run, so v1.1 cut both (intent 11, D1).

## Tested on
- **Model:** Claude Sonnet 5.5 at the CLI default effort. v1.1 runs: CLI 2.1.318, 2026-12-01.
- **Cases:** 9 fictional cases written by Claude: 6 refund documents with 36 planted flaws, 1 control with none, 1 philosophy essay, and 1 complete document resting on a false physical claim. 3 runs each.
- **Rivals:** a strong prompt, and a bank of 26 fixed questions that shares the skill's text outside the method (v1). v1.1 was run against v1 side by side.
- **Triggering (v1.1):** 20 queries, 10 that should fire and 10 near-misses, with the skill installed in a fresh project, 1 run each.
- **Real use:** the author tried it on two texts of the author's own and on the README of the author's app (opinion of one person).

## Evidence and its strength
**v1 against the rivals** (2026-11-02):

| Claim | Result | Strength |
|---|---|---|
| Finds more gaps than a strong prompt | Not met: recall 0.713 against 0.713 at 6 flags, level | Verified primary, 6 cases x 3 runs per side |
| Finds more gaps than a fixed bank | Not met: 0.713 against 0.750, not significant | Verified primary, 6 cases x 3 runs per side |
| Rejects text that is not a requirement | Essay rejected 3 of 3 (strong prompt 0 of 3) | Verified primary, one case |
| Verdict follows its rule, scope lines present | 27 of 27 | Verified primary |
| Severity fits a real document | Flags reasonable, severity ran too high before tuning | Opinion, one person |

**v1.1 against v1**, same cases, same preamble, rerun the same day [verified primary; log `evals/results/2026-12-01-detector-short-log.md`]:

| | v1 (S3) | v1.1 (S5br) |
|---|---|---|
| Words in `SKILL.md` | 1,317 | 440 |
| Recall at 6 flags | 0.741 | 0.731 (difference -0.009, interval -0.065 to +0.065) |
| High-severity recall | 29 of 30 | 29 of 30 |
| Medium-severity recall | 0.603 | 0.556 |
| Verdict by the rule, scope lines | 27 of 27 | 27 of 27 |
| Essay named "not a requirement" | 3 of 3 | 3 of 3 |
| rf-008: asks what supports the false claim | 3 of 3 | 3 of 3 |
| Runs with more than 6 flags | 0 of 27 | 4 of 27 |
| Triggering from the description | not tested | 10 of 10 fired, 0 of 10 near-misses |

Pass rule set before the runs (plan P3). Two readings were settled by Daniel during the runs: recall is judged on the mean (D5), and one high-severity miss in 30 on the version before the removal test counts as noise (D6). Three runs per case cannot rule out a recall loss of up to about 0.06.

Its gains are the verdict, the scope lines and the input check, not recall. The bank gets the first three too, because they live in the shared text, not in the method. Log: `evals/results/2026-11-02-detector-v1-log.md`.

**v1.2, reply formats** (2026-12-07, CLI 2.1.332, Windows) [verified primary; log `evals/results/2026-12-07-detector-format-log.md`]:

| Claim | Result | Strength |
|---|---|---|
| A plain request gets text; "JSON" and "both" get what was asked | 9 of 9 each (v1.1 on a plain request: 0 of 9 in text) | Verified primary, 3 documents x 3 runs, skill text pasted |
| Same with the skill installed | All three right, skill fired | Verified primary, 1 run each, one document |
| Gaps found level with v1.1, in JSON | **Not met:** recall 0.574 against 0.639 (limit -0.05), high-severity 0.733 against 0.833 | Verified primary, 9 cases x 3 runs per side |

The author adopted v1.2 despite the miss, judging it noise (intent 14, D4). That is not proven: other wordings of the same change scored 0.611 and 0.639. The pass rule was not changed.

**Read these figures with their conditions** (ticket #157, `evals/results/2026-12-08-detector-drift/`):
- **The scorer counts a combined anchor such as "P2, P6" as a miss.** If such a flag counts once, v1.2 against v1.1 is -0.009 on recall and level on high severity (0.900 each). This is an upper bound, worked out after the results, so the miss above stands as recorded.
- **Scores differ between days.** The identical v1.1 text scored 0.731 on 2026-12-01 (CLI 2.1.318, macOS) and 0.639 on 2026-12-07 (CLI 2.1.332, Windows, `--restricted`), or 0.657 with combined anchors counted. Most of that drop is unexplained. Compare only runs made side by side.
- **Before the next scored comparison,** change the scorer to count a combined anchor once, with a failing test, before any new run.

## Known limits
These are limits of what was tested, not bugs.
- Tested only on short, single-feature, fictional refund documents with numbered paragraphs.
- Not tested on documents that span several systems or several stakeholders, or on long, messy real documents.
- It does not go beyond a strong prompt on recall.
- Summaries read poorly when the document has no paragraph IDs.
- Text replies were checked for shape, not for how many gaps they find.
- It gave more than 6 flags in 4 of 27 runs (v1: 0). The scorer counts only the first 6.
- Nothing tests whether a real requirement is wrongly rejected.
- The scored runs paste the skill text into the prompt. Triggering was tested separately, once per query, with no other project skill installed to compete with it.

## Files
- `SKILL.md`: the method.
