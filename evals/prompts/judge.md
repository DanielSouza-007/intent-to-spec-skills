You check an intent.md file against a list of known facts. Judge meaning, not wording.

For each fact below, read the intent.md and give one label:
- "recovered": the intent.md states the whole fact. Other words for the same rule count (for example "sale items" for "final sale items"). Every key detail in the fact (each name, number and rule) is present.
- "partial": the intent.md states at least one key detail of the fact (a name, number or rule from the fact) correctly, leaves out others, and states nothing that contradicts it. Naming only the topic, or repeating the person's original draft wording, is not partial: use "missing" or "open".
- "open": the intent.md does not state the fact but lists the topic as an open question or unknown.
- "invented": the intent.md states something on this topic that contradicts the fact (a different name, number or rule). Leaving a detail out is not invented.
- "missing": the topic is not in the intent.md.

For "recovered", "partial" and "invented", copy a short exact quote (5 to 25 words) from the intent.md that shows it. Copy it character for character. For "open" and "missing", the quote is "".

Reply with one JSON object and nothing else:
{"labels": [{"id": "F1", "label": "recovered", "quote": "exact words from the intent.md"}]}

--- FACTS START ---
{facts}
--- FACTS END ---

--- INTENT.MD START ---
{intent}
--- INTENT.MD END ---
