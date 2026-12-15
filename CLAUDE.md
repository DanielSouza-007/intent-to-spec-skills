# intent-to-spec skills

## Routine for every increment
1. `intent.md` in the owner's words: what, why, constraints, open questions.
2. `plan.md`, reviewed before building.
3. A failing eval case committed before the fix. Do not rewrite the case to make it pass.

## Rules
- Every claim about evidence carries its strength.
- A new rule in a skill names the failed run it fixes.
- `.claude/hooks/protect_answer_keys.py` blocks Claude from changing an existing answer key or interview brief.

## Commands
- `python evals/check.py` - all offline checks. Run before every commit.
