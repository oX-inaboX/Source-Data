---
name: hermes-agent-troubleshooting
description: Debug Hermes Agent issues: 403 errors, API key exhaustion, credential pool, auxiliary feature failures, log analysis. Use when hermes shows 403 errors in chat or logs.
---

# Hermes Agent Troubleshooting

## Overview

Debug issues with Hermes Agent configuration, API provider errors, credential management, and auxiliary feature failures.

Use this skill when encountering:
- 403 Forbidden errors from API providers
- "Auxiliary title generation failed" or similar auxiliary feature errors
- Credential exhaustion / API key rotation issues
- Configuration-related failures that don't produce clear error messages

## When to Use

- Hermes shows 403 errors in chat or logs
- An auxiliary feature (title_generation, vision, web_extract, etc.) fails
- API key appears valid but requests fail
- Credential pool marks entries as "exhausted"
- Features work in CLI but fail in specific contexts

## Key File Locations

| File | Purpose |
|------|---------|
| `~/.hermes/config.yaml` | Main configuration |
| `~/.hermes/auth.json` | Credential pool and status |
| `~/.hermes/logs/errors.log` | Error-only log |
| `~/.hermes/logs/agent.log` | Full activity log |
| `~/.hermes/sessions/` | Session history |

## Related Skills

- `debugging-hermes-tui-commands` — TUI slash command debugging (different category)
- `systematic-debugging` — General 4-phase debugging methodology
- `python-debugpy` — Debug Python code when surface inspection isn't enough

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


After fixing:
1. Check `~/.hermes/logs/errors.log` for remaining errors
2. Verify credential status in `~/.hermes/auth.json` is no longer "exhausted"
3. Test the previously-failing feature
4. If using a new API key, confirm requests succeed in `agent.log`

