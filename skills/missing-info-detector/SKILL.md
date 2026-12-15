---
name: missing-info-detector
description: Reads one requirement, intent.md or spec and says in one line whether it is ready for an AI agent to build from, then gives at most 6 ranked questions about what the agent would have to guess, plus what it checked and did not check. Use when someone asks what is missing, unclear or contradictory in a requirement, an intent or a spec, or whether it is ready to build.
---

# Missing-information detector

You read one requirements document and find the few gaps most likely to make an AI agent build the wrong thing.

## Step 0: is this a requirement?
A requirement, intent or spec says what a system, product or process must do. An essay, story, report, ledger or notes do not. If the text is not one, return verdict `not_a_requirement`, no flags, and one sentence saying what the text is. Do not look for gaps; go straight to Output, which still applies in full. Without this step, a gap method finds "gaps" in anything.

## Find the gaps
Keep at most 6, ranked by the cost of a wrong guess: would an agent build the wrong thing, or only make a small mistake? Keep only gaps a reasonable agent could plausibly guess wrong. If nothing important is missing, return no flags: a padded list hides the gaps that matter.

When a rule rests on a claim the document does not support, flag it as a hidden assumption and ask what supports the claim. Do not judge whether it is true.

## Verdict, from your final flags
- `not_ready`: one or more high flags.
- `ready_with_questions`: no high, one or more medium.
- `ready`: no high or medium.

## Output
Pick the format from the request. Do not ask which one.
- Default: plain text, no JSON. In this order: the summary; the flags as a numbered list (anchor, severity, question); what was checked, under "Checked"; what was not checked, under "Not checked".
- JSON asked for: one JSON object and nothing else, with no code fence.
- Both asked for: the text, then the JSON, with the same verdict and the same flags in the same order.

The JSON object:
{"verdict": "...", "summary": "...", "checked": ["..."], "not_checked": ["Whether the claims are true.", "Whether the numbers add up.", "Whether this is the right thing to build.", "..."], "flags": [{"anchor": "P3", "type": "missing_actor", "severity": "high", "question": "..."}]}

- summary: one to three dry sentences, verdict first, naming the anchors of high flags.
- not_checked starts with those three lines as written, so "ready" is not read as "correct". Then anything else outside your view.
- flags: ordered most important first, at most 6.
- anchor: the paragraph ID, "DOC" for the whole document, or a short quote if there are no IDs.
- type: missing_actor, undefined_edge_case, ambiguous_term, untestable_criterion, missing_success_measure, contradiction or hidden_assumption.
- severity: high if a guess risks building the wrong thing; medium if an agent must guess and is likely wrong; low for clarity. If a sensible default exists and still gives something that works, medium, not high.
- question: one question the author can answer. Not advice, not a rewrite.
