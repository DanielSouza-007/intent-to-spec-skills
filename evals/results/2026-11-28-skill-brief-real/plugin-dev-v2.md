# Brief: plugin-dev
Kind: plugin

## 20k feet: plugin-dev

### Requires
- Claude Code. The README gives no version. (`README.md`)
- `jq` for the helper scripts, and `timeout` for `test-hook.sh`. (only in `skills/hook-development/scripts/test-hook.sh`)
- Bash for the helper scripts. (`skills/agent-development/scripts/validate-agent.sh`)
- No accounts, API keys, paid plans or MCP dependencies are stated. Not stated beyond this.

### What it is
A toolkit for people building Claude Code plugins. Skills load when you ask about the topic. `/plugin-dev:create-plugin` starts a guided workflow. (`README.md`)
- hook-development: hooks and events.
- mcp-integration: MCP server setup.
- plugin-structure: layout and manifest.
- plugin-settings: `.local.md` config files.
- command-development: slash commands.
- agent-development: agents.
- skill-development: skills.

### Runs on its own and can touch
- No hooks and no `.mcp.json` are shipped.
- Three agents are included. `plugin-validator` has Bash and says it triggers proactively after you create or modify plugin parts. (`agents/plugin-validator.md`)
- `agent-creator` can Write and Read. `skill-reviewer` is read-only. (`agents/agent-creator.md`, `agents/skill-reviewer.md`)
- `create-plugin` allows Write, Bash, Task and Skill. It makes directories and runs `git init` for a new plugin. It asks for the location first. (`commands/create-plugin.md`)
- The skill descriptions are broad: "create a hook", "add a command", "create a plugin". They will fire often in plugin work. (`skills/*/SKILL.md`)

### Gaps and noise
- The README says version 0.1.2 runs a bundled MCP server instead of an npm package. The example still uses `npx -y @modelcontextprotocol/server-filesystem`. No server file is in the folder. (`README.md`, `skills/mcp-integration/examples/stdio-server.json`)
- `agent-development` lists `test-agent-trigger.sh`. That file is not there. (`skills/agent-development/SKILL.md`)
- `agent-development` says to write prose triggers. `validate-agent.sh` warns when `<example>` blocks are missing. The bundled agents use `<example>` blocks. (`skills/agent-development/scripts/validate-agent.sh`)
- Two agent files end with stray chat text. One reads "Excellent work! The agent-development skill is now complete…". (`agents/plugin-validator.md`)
- The README names Daisy Hollman as author. The manifest says Anthropic. The README describes 8 phases. The command's todo step says 7. (`README.md`, `.claude-plugin/plugin.json`, `commands/create-plugin.md`)
- The README says three "validation" agents. Only `plugin-validator` and `skill-reviewer` review things. (`README.md`)
- No text aimed at an agent was found.

## 10k feet: hook-development
### Requires
Nothing beyond the bundle. `jq` is needed for its scripts.
### Owner awareness
- Examples and references include `rm -rf`, `curl` to a Slack webhook, and `tmux send-keys`. They are sample code and nothing runs them. (`references/advanced.md`, `plugin-settings/references/real-world-examples.md`)
- `test-hook.sh` runs the hook script you give it. It deletes its own temp env file. (`scripts/test-hook.sh`)

## 10k feet: mcp-integration
### Requires
Nothing beyond the bundle.
### Owner awareness
- Examples show `npx -y` and placeholder env vars such as `DATABASE_URL`. Nothing is installed or configured. (`examples/stdio-server.json`)

## 10k feet: plugin-settings
### Requires
Nothing beyond the bundle.
### Owner awareness
- Teaches writing `.claude/<plugin>.local.md` in the project. (`SKILL.md`)

## 10k feet: plugin-structure, command-development, agent-development, skill-development
### Requires
Nothing beyond the bundle.
### Owner awareness
- Guidance only. `validate-agent.sh` reads the file you point it at. (`agent-development/scripts/validate-agent.sh`)

Left out: about 6 smaller points, such as the README's word counts. Ask for the full brief.

## Coverage
- 59 files. 17 were read in full. 42 were only searched by keyword.
- Nothing was skipped for being binary or too large.
- No file was found that nothing else mentions.

## Not checked
- This is not a security scan.
- Nothing was run or installed.
- Claims in the files were not verified.
- Most reference and example files were not read line by line.
