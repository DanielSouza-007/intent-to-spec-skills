Read the requirements document below as a careful business analyst. List what an AI agent or a developer would have to guess, or could not build correctly, from this text alone.

Answer with one JSON object and nothing else, in exactly this format:
{"flags": [{"anchor": "P3", "type": "ambiguous_term", "question": "A question for the author."}]}

Types. Use exactly one of these for each flag:
- missing_actor: a person, role or system that must act or decide is not named.
- undefined_edge_case: a situation the text must handle is not covered.
- ambiguous_term: a word or rule can be read two or more ways.
- untestable_criterion: a requirement that no one could check as pass or fail.
- missing_success_measure: no way is given to tell whether the outcome was reached.
- contradiction: two statements cannot both be true.
- hidden_assumption: the text relies on something it never states.

Rules:
- "anchor" is the paragraph number (P1, P2, ...) the flag is about, or DOC if it is about the whole document.
- For something that should be in the document and is missing, use the paragraph where it belongs. If no paragraph fits, use DOC.
- For a contradiction, use the paragraph that makes the later conflicting statement.
- Report at most 10 flags. Put the most important first. Do not flag a paragraph that is clear and complete.
- Do not give legal advice and do not flag legal or compliance matters.
