---
name: coding-agents
description: "Delegate coding to external AI coding agents: OpenCode, Codex, and Claude Code. Use when you want an external agent to implement, refactor, or review code."
version: 2.0.0
author: Hermes Agent (consolidated from opencode, codex, claude-code)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [coding-agent, opencode, codex, claude-code, autonomous]
---

# Coding Agents

Delegate coding work to external AI coding agents: OpenCode, Codex, and Claude Code.

## §1 OpenCode

Provider-agnostic open-source AI coding agent with TUI and CLI.

```bash
npm i -g opencode-ai@latest
opencode --version
opencode auth login
```

### One-Shot Tasks
```bash
opencode run 'Add retry logic to API calls' -f config.yaml
opencode run 'Refactor auth module' --model openrouter/anthropic/claude-sonnet-4
```

### Interactive Sessions
```bash
opencode                          # TUI
opencode -c                       # continue last session
opencode -s ses_abc123            # specific session
```

### Providers
- **Free models:** `opencode/minimax-m2.5-free`, `opencode/nemotron-3-super-free`
- **OpenCode Go** ($5/$10mo): `opencode-go/deepseek-v4-pro` (recommended)
- **NVIDIA NIM:** Built-in `nvidia` provider — just add API key to auth.json
- **OpenRouter:** Set `OPENROUTER_API_KEY`

### Key Flags
| Flag | Use |
|------|-----|
| `run 'prompt'` | One-shot execution |
| `--continue` / `-c` | Continue last session |
| `--model provider/model` | Force model |
| `--file <path>` / `-f` | Attach file |
| `--thinking` | Show thinking |

### Pitfalls
- `/exit` is NOT a valid command — use Ctrl+C to exit TUI
- Interactive sessions require `pty=true`
- MiniMax M2.7 stalls on long-context research tasks
- Config format: YAML for providers, JSON for simple model config

## §2 Codex (OpenAI)

OpenAI's coding agent. Requires OpenAI API key or Codex OAuth.

```bash
# Check if available
which codex
codex --version
```

## §3 Claude Code (Anthropic)

Anthropic's coding agent. Requires Anthropic API key.

```bash
# Check if available
which claude
claude --version
```

### Key Differences from OpenCode
- Uses Anthropic's `/v1/messages` wire protocol
- Cannot be proxied to non-Anthropic backends (LiteLLM proxy is broken for CC v2.1.141 + NVIDIA NIM)
- Direct Anthropic API key is the only reliable path

### When to Use Which
| Agent | Best For |
|-------|----------|
| OpenCode | Provider-agnostic, free models available, flexible |
| Codex | OpenAI ecosystem, tight GitHub integration |
| Claude Code | Best quality with Anthropic models, tight Claude ecosystem |

## §4 General Patterns

### Prefer `delegate_task` for Quick Subtasks
- `delegate_task`: short reasoning subtasks, bounded by parent loop
- External coding agents: long-running, iterative, full tool access

### Parallel Work
Use separate workdirs/worktrees to avoid collisions:
```bash
opencode run 'Fix issue #101' --workdir /tmp/issue-101 &
opencode run 'Add tests' --workdir /tmp/issue-102 &
```


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
