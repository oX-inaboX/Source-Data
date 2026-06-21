---
name: coding-agents
description: Delegate coding to external AI coding agents: OpenCode, Codex, and Claude Code. Use when you want an external agent to implement, refactor, or review code.
---

# Coding Agents

## §1 OpenCode

Provider-agnostic open-source AI coding agent with TUI and CLI.

```bash
npm i -g opencode-ai@latest
opencode --version
opencode auth login
```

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

## Pitfalls

- `/exit` is NOT a valid command — use Ctrl+C to exit TUI
- Interactive sessions require `pty=true`
- MiniMax M2.7 stalls on long-context research tasks
- Config format: YAML for providers, JSON for simple model config



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
