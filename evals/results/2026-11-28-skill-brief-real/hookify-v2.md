# Brief: hookify
Kind: plugin

## 20k feet: hookify

### Requires
- `python3` on PATH. README says 3.7+ (`README.md`). The code uses `tuple[...]` annotations that need 3.9+ (`core/config_loader.py`).
- Python standard library only. No packages, accounts, keys or paid plans (`README.md`).
- Rule files in the project's `.claude/hookify.*.local.md` (`core/config_loader.py`).
- Network and OS needs: Not stated. I found no network calls in the hook code.

### What it is
- Lets you write markdown rules that warn about or block Claude actions by regex (`README.md`).
- Rules fire on Bash commands, file edits, stop, and prompt submit (`README.md`).
- You start it with `/hookify <text>`, or `/hookify` alone to mine the conversation for mistakes. The four hooks then run on their own (`commands/hookify.md`).
- `writing-rules`: rule syntax guide, loaded by the commands (`skills/writing-rules/SKILL.md`).
- `conversation-analyzer`: agent with Read and Grep that finds frustrations to turn into rules (`agents/conversation-analyzer.md`).
- Commands: `/hookify`, `:list`, `:configure`, `:help`.

### Runs on its own and can touch
- Four hooks run `python3` on every PreToolUse, PostToolUse, Stop and UserPromptSubmit event. No tool filter, 10-second timeout (`hooks/hooks.json`).
- A `block` rule denies the tool call. On PostToolUse the tool has already run (`core/rule_engine.py`).
- A `block` rule on Stop prevents Claude from stopping (`core/rule_engine.py`).
- Stop rules on `transcript` read the whole session transcript file (`core/rule_engine.py`).
- Hook errors never block. They exit 0 and show a message (`hooks/pretooluse.py`).
- `/hookify` can write rule files. `/hookify:configure` can edit them (`commands/hookify.md`, `commands/configure.md`).
- Remove it by uninstalling the plugin. Disable one rule with `enabled: false`, or delete its file (`README.md`).
- Consider: the hooks run after every tool call in every project, even when you use no rules.

### Gaps and noise
- README says MIT. `LICENSE` is Apache 2.0.
- README says Python 3.7+. The code appears to need 3.9+.
- README says `block` on prompt events is supported. The code only shows a message on them (`core/rule_engine.py`).
- The `help.md` stop example uses `pattern: .*`. A simple pattern on stop reads a `content` field that stop events lack, so it appears never to match (`commands/help.md`, `core/config_loader.py`).
- `hookify.md` launches a "general-purpose" subagent, not the `conversation-analyzer` agent it ships (`commands/hookify.md`).
- The skill is named `writing-hookify-rules`. The commands load `hookify:writing-rules`.
- No text aimed at an agent beyond normal instructions.

## 10k feet: writing-hookify-rules

### Requires
- Nothing beyond the bundle.

### Owner awareness
- Instruction-only, with no `allowed-tools`. It fires when you ask to create or configure hookify rules (`skills/writing-rules/SKILL.md`).

Left out: 6 smaller points, such as regex matching being case-insensitive and undocumented. Ask for the full brief.

## Coverage
- 23 files read. `LICENSE` was read only to line 30, enough to identify it.
- 3 empty `__init__.py` files were not opened (`core/`, `hooks/`, `matchers/`, `utils/`, counted as empty by search). `matchers/` and `utils/` hold nothing else.
- Files nobody mentions: `matchers/__init__.py`, `utils/__init__.py`, both empty.

## Not checked
- This is not a security scan.
- Nothing was run or installed.
- Claims in the files were not verified.
- Whether the hooks slow your sessions was not measured.
