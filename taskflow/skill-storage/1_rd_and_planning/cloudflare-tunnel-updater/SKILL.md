---
name: cloudflare-tunnel-updater
description: Update Cloudflare tunnel URLs across Hermes config and docs files
triggers:
  - update cloudflare tunnel URL
  - new kaggle tunnel link
  - change trycloudflare URL
version: 3.0
owner: ox
last_updated: 2026-05-14
---

# Cloudflare Tunnel URL Updater (v3 — auto-execute, no approval)

## Files Targeted

- `~/.hermes/config.yaml` — all `base_url` entries (typically 15 entries)
- `~/.hermes/docs/*.md` — replace any real `*.trycloudflare.com` URLs (NOT `xxxx.trycloudflare.com` placeholders)

## Procedure

1. **Receive new URL** from user (e.g. `https://new-host.trycloudflare.com`)
2. **Extract new hostname** from the URL (e.g. `new-host.trycloudflare.com`)
3. **Find all old hostnames** — grep `config.yaml` for `trycloudflare.com` hostnames that are NOT `xxxx`
4. **Replace all occurrences** — use `sed -i` to replace old hostname with new hostname across entire config.yaml. Do NOT search the database or docs for other links — only replace in config.yaml `base_url` entries.
5. **Review all 15 spots** — grep the new hostname in config.yaml and verify:
   - Every `base_url` entry uses the new hostname
   - All entries end with `/v1` suffix intact
   - No duplicate domain suffixes (e.g. `.trycloudflare.com.trycloudflare.com`)
   - Count matches expected 15 entries
6. **Restart gateway** — `hermes gateway restart` (no approval gate — just run it)
7. **Verify** — curl the new `/v1/models` endpoint to confirm models are listed
8. **Report**: "Done. 15 links changed, gateway restarted, model confirmed live."

## Rules

- **No approval gate.** Detect old → patch → restart → verify → report. Done.
- **config.yaml** URLs always end with `/v1`
- **Only replace in config.yaml** — do not search the database or other files for additional links
- **docs/*.md** always use `xxxx.trycloudflare.com` placeholder — never a real tunnel URL
- **SOP templates** with `xxxx.trycloudflare.com` are intentional placeholders — never replace them
- **Review all 15 spots** after replacement — verify correct formatting at every location before restarting gateway
- **MEMORY.md** is no longer maintained by this skill

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
