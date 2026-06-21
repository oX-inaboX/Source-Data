---
name: hermes-agent-ops
description: "Operate, configure, and troubleshoot Hermes Agent: startup, gateway, dashboard, memory, and skill authoring. Use for any Hermes setup, config, or debugging task."
version: 2.0.0
author: Hermes Agent (consolidated from hermes-agent, hermes-agent-skill-authoring, hermes-memory-troubleshooting, hermes-startup)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [hermes, setup, configuration, gateway, troubleshooting, memory, skills]
---

# Hermes Agent Operations

Operate, configure, and troubleshoot the Hermes Agent stack.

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

## §2 CLI Commands

### Gateway & Dashboard
```bash
hermes gateway run      # start gateway (port 8642)
hermes dashboard        # start dashboard API (port 9119)
hermes gateway install  # install as systemd service
hermes gateway start/stop/restart
```

**Note:** Gateway-only runs lack sessions/skills/config features. Start both gateway + dashboard for full functionality.

### Skills
```bash
hermes skills list
hermes skills install ID
hermes skills search QUERY
```

### Sessions
```bash
hermes sessions list
hermes sessions browse
```

### Cron
```bash
hermes cron list
hermes cron create '30m'
```

### Profiles
```bash
hermes profile list
hermes profile create NAME
```

### MCP
```bash
hermes mcp list
hermes mcp add NAME --url URL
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

## §6 Memory Troubleshooting

### Hindsight Daemon Failures

**Components:** PostgreSQL (port 5432) + Hindsight API daemon (port :9119), started lazily.

```bash
# Check logs
grep -i "hindsight\|memory" ~/.hermes/logs/gateway.log
cat ~/.hermes/logs/hindsight-embed.log
cat /home/ox/.hindsight/profiles/hermes.log  # full traceback

# Check processes
ps aux | grep -E "postgres|hindsight-api"

# Restart
systemctl --user restart hermes-gateway

# Reconfigure (if provider reset)
hermes config set memory.memory_enabled true
hermes config set memory.provider hindsight
hermes config set memory.user_profile_enabled true
```

**Common fix for SyntaxError in venv dependency:**
```python
import re
with open(path, 'r') as f: content = f.read()
content = re.sub(r'\\u[0-9a-fA-F]{1,3}(?![0-9a-fA-F])',
    lambda m: '\\u' + '0' * (4 - len(m.group()[2:])) + m.group()[2:], content)
with open(path, 'w') as f: f.write(content)
```

**Key log files:** `~/.hermes/logs/hindsight-embed.log`, `/home/ox/.hindsight/profiles/hermes.log`, `~/.hermes/logs/gateway.log`

## §7 Startup Sequence (Gateway + Dashboard)

```bash
# Check gateway
systemctl --user status hermes-gateway
systemctl --user restart hermes-gateway

# Start dashboard
hermes dashboard
curl -s http://localhost:3001/api/health
```

## §8 Authoring Skills

### In-Repo Skills (`/path/to/hermes-agent/skills/<category>/<name>/SKILL.md`)
- Use `write_file` for creation, `patch` for edits
- `skill_manage(action='create')` does NOT target the repo tree
- Frontmatter must start at byte 0 with `---`
- Validate: `name` + `description` required, description ≤ 1024 chars

### User-Local Skills (`~/.hermes/skills/<category>/<name>/SKILL.md`)
- Use `skill_manage(action='create')`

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
