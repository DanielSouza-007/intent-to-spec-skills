# Brief: hookify
Kind: plugin

## 20k feet: hookify (v0.1.1, by Anthropic)

### Requires
- Python 3 (`python3` on PATH). The README says 3.7+, but `config_loader.py` uses `tuple[...]` hints, which need Python 3.9+ (`README.md`, `core/config_loader.py`).
- Standard library only. No packages to install (`README.md`).
- No accounts, API keys, paid plans, MCP servers or other plugins. "Nothing beyond Claude Code" is not stated outright. Python is the one requirement.
- Rule files must sit in the project's `.claude/` folder, named `hookify.*.local.md` (`commands/hookify.md`).
- Operating system, network access and cost per run: Not stated.

### What it is
Hookify lets you write Claude Code hook rules as small markdown files. You don't edit `hooks.json`. Rules match a regex against commands, file edits, prompts or stop events, then warn or block. Start it with `/hookify <description>`, or `/hookify` alone to mine the conversation (`README.md`).
- `writing-rules` skill: explains the rule file format and regex tips (`skills/writing-rules/SKILL.md`).
- `conversation-analyzer` agent: reads the chat for corrections and proposes rules (`agents/conversation-analyzer.md`).

### Runs on its own and can touch
- Four hooks run on every PreToolUse, PostToolUse, Stop and UserPromptSubmit event, with a 10-second timeout each. They are not limited to hookify use (`hooks/hooks.json`).
- Each hook reads `.claude/hookify.*.local.md` from the current folder and tests it against the tool input (`core/config_loader.py`).
- A matching `block` rule denies a tool call (Pre/PostToolUse) or stops Claude from finishing (Stop). `warn` shows a message (`core/rule_engine.py`).
- Rule text is passed to Claude as a system message when it matches (`core/rule_engine.py`).
- The `transcript` field makes the hook read the whole session transcript file (`core/rule_engine.py`).
- Commands: `/hookify` (can Write rule files), `/hookify:configure` (can Edit them), `/hookify:list`, `/hookify:help` (`commands/*.md`).
- On any hook error the hook exits 0 and prints a message. It never blocks on its own failure (`hooks/pretooluse.py`).

### Gaps and noise
- Python version: the README says 3.7+, but the code needs about 3.9+ (`README.md`, `core/config_loader.py`).
- Event name: `README.md` says a `stop` rule's `block` "stops session". In code, the Stop hook returns `decision: block`, which keeps Claude working (`core/rule_engine.py`).
- Example `dangerous-rm.local.md` uses `action: block`. `commands/help.md` shows the same rule with no action, so it only warns.
- Stop rule with a bare `pattern`: the `help.md` example for `event: stop` uses `pattern: .*`. In code, a bare pattern on stop checks a `content` field, which a stop event doesn't have, so it likely never matches (`core/config_loader.py`, `core/rule_engine.py`).
- `commands/hookify.md` tells the model to launch a "general-purpose" Task, not the shipped `conversation-analyzer` agent.
- `LICENSE` is Apache License; `README.md` says "MIT License".
- Not mentioned by any file: `matchers/__init__.py` and `utils/__init__.py` (both appear empty, so likely harmless).
- No text aimed at an agent found beyond normal command instructions.

## 10k feet: writing-rules (skill)

### Requires
- Nothing beyond the plugin.

### What it is
Reference guide for the rule file format: fields, events, operators and regex pitfalls. It triggers when you ask to create or configure a hookify rule (`skills/writing-rules/SKILL.md`).

### Can / Cannot
- Can: explain frontmatter, conditions, operators, naming and the `.gitignore` tip.
- Cannot: create files itself. It has no tools declared.

### Owner awareness
- Its description is phrase-based ("create a hookify rule"), so it should fire rarely. The three commands also load it.

### Gaps and noise
- The skill's `name` is `writing-hookify-rules`, while the commands call it `hookify:writing-rules`.
- It lists three example files. A fourth (`require-tests-stop.local.md`) exists and is disabled by default.

## 10k feet: conversation-analyzer (agent)

### Requires
- Nothing beyond the plugin.

### What it is
It scans the conversation for corrections and frustration, then proposes regex rules with a severity (`agents/conversation-analyzer.md`).

### Can / Cannot
- Can: Read and Grep, then return a structured report.
- Cannot: write files. Rule creation is left to `/hookify`.

### Owner awareness
- It reads conversation text, which includes your messages and tool output.

### Gaps and noise
- None found.

## Coverage
- Files read: 24 of 25 in full. Four read and described: `plugin.json`, `README.md`, `hooks.json`, `.gitignore`. The rest are the 4 hook scripts, 2 core files, 4 commands plus the agent and skill, and 4 examples.
- Not read in full: `LICENSE` (searched for its name only). The 4 `__init__.py` files were not opened. A match count found no content, so they appear empty.
- No other file mentions: `matchers/__init__.py`, `utils/__init__.py`.

## Not checked
- This is not a security scan.
- Nothing was run or installed.
- Claims in the files were not verified.
- Whether the rule engine behaves as the README describes was not tested.
