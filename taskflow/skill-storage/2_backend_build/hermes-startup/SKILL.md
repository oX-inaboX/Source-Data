---
name: hermes-startup
description: "Start Hermes Agent stack: gateway, dashboard, workspace. Trigger: 'start hermes', 'bring up hermes', 'open hermes stack', 'launch hermes'"
version: 2.0.0
triggers:
  - start hermes
  - bring up hermes
  - open hermes stack
  - launch hermes
  - hermes startup
---

# Hermes Startup Sequence

Brings up the full Hermes stack: gateway, dashboard API, workspace frontend.
Dual-model setup: NIM (main) + Kaggle Ollama Qwen 32B (worker via Cloudflare tunnel).

## Prerequisites

- hermes-agent installed (`hermes` command available)
- Kaggle notebook running with Ollama + Cloudflare tunnel (see `kaggle-notebooks` skill)
- Gateway configured as systemd user service

## Steps

### Step 1: Verify Kaggle Tunnel Is Active

Open the Kaggle notebook tab in browser. Confirm Cell 2 shows a `TUNNEL_URL: https://...trycloudflare.com` output. If not, reconnect using `kaggle-qwen-setup` skill.

### Step 2: Check Gateway Status

```bash
systemctl --user status hermes-gateway
```

- **If active (running):** Proceed to Step 3.
- **If inactive/not found:** Start it:
  ```bash
  systemctl --user start hermes-gateway
  ```

### Step 3: Restart Gateway (Pick Up Config Changes)

If Cloudflare URL changed since last session, restart to reload delegation config:

```bash
systemctl --user restart hermes-gateway
sleep 3
```

### Step 4: Start Dashboard (API Bridge)

```bash
hermes dashboard
```

Verify:
```bash
curl -s http://localhost:3001/api/health 2>/dev/null || echo "Check port"
```

### Step 5: Start Workspace (Frontend)

```bash
cd ~/hermes-workspace && pnpm dev
```

Workspace at http://localhost:3000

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

## References

- `kaggle-notebooks` — Kaggle notebook + Cloudflare tunnel setup (this is the right skill)
- `dual-model-sop` — full dual-model architecture

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
