---
name: hermes-startup
description: Start Hermes Agent stack: gateway, dashboard, workspace. Trigger: 'start hermes', 'bring up hermes', 'open hermes stack', 'launch hermes
---

# Hermes Startup Sequence

## Prerequisites

- hermes-agent installed (`hermes` command available)
- Kaggle notebook running with Ollama + Cloudflare tunnel (see `kaggle-notebooks` skill)
- Gateway configured as systemd user service

## Verify Dual-Model Is Working

In a new Hermes session, test delegation:

```
delegate_task → qwen2.5-coder:32b via Kaggle_Ollama
```

If `Unknown provider 'custom/kaggle_ollama'` → session is stale. Start fresh session (`/new` or new terminal).

## Ports

| Service   | Port |
|-----------|------|
| Workspace | 3000 |
| Dashboard | 3001 |
| Gateway   | 8642 |

## If Kaggle Worker Is Down

- System continues with NIM-only operation
- Worker tasks fail gracefully with `delegate_task` error → automatic fallback to OpenRouter Free
- No config change needed — reconnect tunnel, session auto-recovers



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
