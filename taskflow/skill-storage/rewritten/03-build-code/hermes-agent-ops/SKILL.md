---
name: hermes-agent-ops
description: Operate, configure, and troubleshoot Hermes Agent: startup, gateway, dashboard, memory, and skill authoring. Use for any Hermes setup, config, or debugging task.
---

# Hermes Agent Operations

## §1 Quick Reference

```bash
hermes                    # interactive chat
hermes chat -q "query"   # single query
hermes setup              # wizard
hermes model              # change model/provider
hermes doctor             # health check
hermes config edit        # edit config.yaml
hermes config set KEY VAL # set config value
hermes status             # component status
hermes update             # update to latest
```

## §3 Key Paths

```
~/.hermes/config.yaml       # Main config
~/.hermes/.env              # API keys
~/.hermes/skills/           # Installed skills
~/.hermes/sessions/         # Session transcripts
~/.hermes/logs/             # Gateway + error logs
~/.hermes/auth.json         # OAuth tokens + credential pools
```

## §4 Config Sections

| Section | Key options |
|---------|-------------|
| `model` | `default`, `provider`, `base_url`, `api_key` |
| `agent` | `max_turns` (90), `tool_use_enforcement` |
| `terminal` | `backend` (local/docker/ssh), `cwd`, `timeout` (180) |
| `compression` | `enabled`, `threshold` (0.50), `target_ratio` (0.20) |
| `memory` | `memory_enabled`, `user_profile_enabled`, `provider` |
| `approvals` | `mode` (manual/smart/off) |

**Rule:** After ANY config change, restart the gateway (`/restart` or `systemctl --user restart hermes-gateway`). Config is snapshotted at startup.

## §5 Slash Commands (In-Session)

| Command | Action |
|---------|--------|
| `/new` / `/reset` | Fresh session |
| `/model [name]` | Change model |
| `/restart` | Restart gateway |
| `/tools` | Manage tools |
| `/skills` | Search/install skills |
| `/cron` | Manage cron jobs |
| `/config` | Show config |

## §7 Startup Sequence (Gateway + Dashboard)

```bash
# Check gateway
systemctl --user status hermes-gateway
systemctl --user restart hermes-gateway

# Start dashboard
hermes dashboard
curl -s http://localhost:3001/api/health
```

## §9 Security Toggles

```bash
hermes config set security.redact_secrets true   # mask secrets in output
hermes config set privacy.redact_pii true         # hash PII
hermes config set approvals.mode smart            # auto-approve low-risk commands
hermes --yolo                                      # bypass approvals (one-shot)
```

## §10 Troubleshooting

| Symptom | Fix |
|---------|-----|
| Config changes not taking effect | Restart gateway |
| Tool not available | `hermes tools` → enable toolset → `/reset` |
| Model/provider issues | `hermes doctor` → check `.env` |
| Gateway dies on SSH logout | `sudo loginctl enable-linger $USER` |
| Copilot 403 | Use Copilot-specific OAuth via `hermes model` → GitHub Copilot |
| NVIDIA NIM rate limits | Lower `max_turns` to 10, `api_max_retries` to 1 |



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
