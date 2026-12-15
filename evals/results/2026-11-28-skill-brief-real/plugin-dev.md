# Brief: plugin-dev
Kind: plugin

## 20k feet: plugin-dev (v0.1.2, author listed as Anthropic)

### Requires
- Claude Code. No paid plan, account, API key or env var is named for the plugin itself. Not stated whether anything is needed beyond Claude Code. (`.claude-plugin/plugin.json`, `README.md`)
- `jq` for the bundled scripts `validate-hook-schema.sh`, `test-hook.sh` and the example hooks. Not listed in the README (only in `skills/hook-development/scripts/*.sh`).
- `bash`, `sed`, `awk`, `grep`, `timeout` for the scripts. `test-hook.sh` uses `timeout`, which is not on stock macOS (only in `skills/hook-development/scripts/test-hook.sh`).
- Installing a plugin you build from the examples may need Node, Python or git. Those are examples, not needs of this plugin (`skills/mcp-integration/examples/stdio-server.json`).
- Cost per run: Not stated.

### What it is
A toolkit that teaches Claude how to build Claude Code plugins. It is for plugin authors. (`README.md`)
- Seven skills load when you ask about plugin topics. One command, `/plugin-dev:create-plugin`, runs an 8-phase guided build. Three agents help with creating and checking.
- `hook-development`: hooks and their events. `mcp-integration`: MCP servers in plugins. `plugin-structure`: layout and manifest. `plugin-settings`: `.local.md` config files.
- `command-development`: slash commands. `agent-development`: agents. `skill-development`: skills.

### Runs on its own and can touch
- No `hooks/hooks.json`, no `.mcp.json`, no settings changes found.
- Skills fire on trigger phrases in their descriptions (`skills/*/SKILL.md`).
- `plugin-validator` and `skill-reviewer` say to trigger proactively after you create or change a plugin or skill (`agents/*.md`).
- `agent-creator` has Write and Read, so it can write agent files (`agents/agent-creator.md`).
- `plugin-validator` has Bash (`agents/plugin-validator.md`).
- `/plugin-dev:create-plugin` allows Read, Write, Grep, Glob, Bash, TodoWrite, AskUserQuestion, Skill, Task. It tells Claude to run `mkdir` and `git init`, and to write files (`commands/create-plugin.md`).

### Gaps and noise
- README says the author is Daisy Hollman. The manifest says Anthropic (`README.md`, `.claude-plugin/plugin.json`).
- README says Apache-style license is MIT. The `LICENSE` file points to Apache 2.0 (`README.md`, `LICENSE`).
- README says seven skills and "three validation agents". Only `plugin-validator` and `skill-reviewer` check things, and `agent-creator` generates (`README.md`, `agents/`).
- README says 0.1.2 made MCP examples "run a bundled server". No server file exists in the folder. The examples still show `npx` and `${CLAUDE_PLUGIN_ROOT}/servers/...` paths (`README.md`, `skills/mcp-integration/examples/stdio-server.json`).
- README says "6 utility scripts". Five of them (`validate-hook-schema.sh`, `test-hook.sh`, `hook-linter.sh`, `validate-agent.sh`, `validate-settings.sh`, `parse-frontmatter.sh`) are in `skills/`. The count there is six.
- `plugin-validator.md` and `skill-reviewer.md` end with a stray code fence. `plugin-validator.md` also ends with chat text ("Excellent work! … Would you like me to create more agents…").
- `command-development/README.md` and `plugin-structure/README.md` are not mentioned by `plugin.json` or the root README.
- `create-plugin.md` calls `commands/` legacy and prefers `skills/`, while the plugin's README still presents command development as a main skill.

## 10k feet: hook-development
### Requires
- `jq` (only in `scripts/*.sh`, `examples/validate-*.sh`).
### What it is
Guide to hooks: events, prompt hooks and command hooks, output JSON. Fires on phrases like "create a hook". (`SKILL.md`)
### Can / Cannot
- Can: explain hooks; validate `hooks.json`, lint and test hook scripts (`scripts/`).
- Cannot: Not stated.
### Owner awareness
- `examples/*.sh` are samples. Nothing here installs them as live hooks.
- `test-hook.sh` runs the script you give it, under `bash -c`, with the input file path put into the command string (`scripts/test-hook.sh`).
- `load-context.sh` appends `export` lines to `$CLAUDE_ENV_FILE`.
### Gaps and noise
- Description line in `SKILL.md` was too long to display here. I did not read it in full.

## 10k feet: mcp-integration
### Requires
- Nothing for the skill. Its examples reference `npx`, Python, `API_TOKEN`, `DATABASE_URL`, `CUSTOM_API_KEY` as placeholders (`examples/*.json`).
### What it is
Guide to adding MCP servers (stdio, SSE, HTTP, WebSocket) to plugins. (`SKILL.md`)
### Can / Cannot
- Can: show configs, auth patterns, tool naming.
- Cannot: Not stated.
### Owner awareness
- Examples point to `https://mcp.github.com/sse`, `https://mcp.example.com/sse` and `https://api.example.com/mcp`. Nothing here calls them.
### Gaps and noise
- Examples are not a working bundled server (see umbrella).

## 10k feet: plugin-structure
### Requires
- Nothing stated.
### What it is
Guide to plugin layout, `plugin.json`, auto-discovery. (`SKILL.md`)
### Can / Cannot
- Can: describe layouts, with minimal, standard and advanced examples.
- Cannot: Not stated.
### Owner awareness
- Text only.
### Gaps and noise
- Extra `README.md` not mentioned elsewhere.

## 10k feet: plugin-settings
### Requires
- Shell tools: `sed`, `grep`, `awk` (`scripts/*.sh`). `jq` in the example hook (`examples/read-settings-hook.sh`).
### What it is
Pattern for `.claude/plugin-name.local.md` config files with YAML frontmatter. (`SKILL.md`)
### Can / Cannot
- Can: show parsing and validation. `parse-frontmatter.sh` and `validate-settings.sh` read a file you name.
- Cannot: Not stated.
### Owner awareness
- The scripts only read. The example hook can deny writes (exit 2) when settings say so.
### Gaps and noise
- None found.

## 10k feet: command-development
### Requires
- Nothing stated. References mention git, jq and Node as example plugin prerequisites (`references/marketplace-considerations.md`).
### What it is
Guide to slash commands, frontmatter and arguments. Version 0.2.0. (`SKILL.md`)
### Can / Cannot
- Can: show about 10 command examples.
- Cannot: Not stated.
### Owner awareness
- Examples use broad `allowed-tools` such as `Bash(*)` (`SKILL.md`).
### Gaps and noise
- Extra `README.md` not mentioned elsewhere.

## 10k feet: agent-development
### Requires
- Bash for `scripts/validate-agent.sh`.
### What it is
Guide to agent files, triggers and system prompts. (`SKILL.md`)
### Can / Cannot
- Can: validate an agent file you point at (read-only).
- Cannot: Not stated.
### Owner awareness
- Text and one read-only script.
### Gaps and noise
- The skill's template tells agents to point to "When to invoke" in the body. The shipped agents put `<example>` blocks in the description instead (`SKILL.md`, `agents/*.md`).

## 10k feet: skill-development
### Requires
- Nothing stated.
### What it is
Guide to writing skills with progressive disclosure. Includes `references/skill-creator-original.md`. (`SKILL.md`)
### Can / Cannot
- Can / Cannot: Not stated beyond guidance.
### Owner awareness
- Text only.
### Gaps and noise
- I did not read `references/skill-creator-original.md` in full.

## Coverage
- Files read in full: 24 (`plugin.json`, `README.md`, 3 agents, `create-plugin.md`, 6 scripts, `scripts/README.md`, 3 hook examples, `read-settings-hook.sh`, `mcp-integration/SKILL.md`, 3 MCP example JSON files, and others listed above).
- Files read only by search (frontmatter, URLs, install commands, paths) and not in full: the other 7 `SKILL.md` files, every file under `references/` and `examples/` (markdown), and `LICENSE`.
- Files no other file mentions: `skills/command-development/README.md`, `skills/plugin-structure/README.md`.

## Not checked
- This is not a security scan.
- Nothing was run or installed.
- Claims in the files were not verified.
- The long reference and example markdown files were not read line by line, so requirements or limits stated only there may be missing.
