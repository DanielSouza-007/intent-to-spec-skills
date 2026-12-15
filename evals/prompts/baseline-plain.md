Read the requirements document below. List what is missing, unclear or contradictory in it.

Answer with one JSON object and nothing else, in exactly this format:
{"flags": [{"anchor": "P3", "type": "ambiguous_term", "question": "A question for the author."}]}

Rules:
- "anchor" is the paragraph number (P1, P2, ...) the flag is about, or DOC if it is about the whole document.
- "type" must be one of: missing_actor, undefined_edge_case, ambiguous_term, untestable_criterion, missing_success_measure, contradiction, hidden_assumption.
- Report at most 10 flags.
