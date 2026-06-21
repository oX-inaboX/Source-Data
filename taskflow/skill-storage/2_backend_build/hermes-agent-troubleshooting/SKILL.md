---
name: hermes-agent-troubleshooting
description: "Debug Hermes Agent issues: 403 errors, API key exhaustion, credential pool, auxiliary feature failures, log analysis."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [debugging, hermes-agent, api-errors, 403, credentials, auxiliary-features]
    related_skills: [debugging-hermes-tui-commands, systematic-debugging, python-debugpy]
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

## Investigation Steps

### 1. Check the Error Logs

Hermes maintains two key log files:

```
~/.hermes/logs/errors.log      # WARNING/ERROR messages only
~/.hermes/logs/agent.log        # Full agent activity log
~/.hermes/logs/agent.log-{N}-{DATE}  # Rotated logs
```

The `errors.log` shows only failures:
```
2026-05-02 02:45:41,184 WARNING agent.title_generator: Title generation failed: Error code: 403 - {'status': 403, 'title': 'Forbidden', 'detail': 'Authorization failed'}
```

### 2. Check auth.json for Credential Status

Credentials and their status are tracked in:
```
~/.hermes/auth.json
```

Key fields to check:
- `last_status`: "exhausted" means the key got 403 errors
- `last_error_message`: the actual error
- `source`: where the key comes from (env:var, file:path, etc.)

Example exhausted entry:
```json
{
  "id": "ee5e20",
  "label": "NVIDIA_API_KEY",
  "auth_type": "api_key",
  "source": "env:NVIDIA_API_KEY",
  "access_token": "nvapi-...",
  "last_status": "exhausted",
  "last_error_message": "Error code: 403 - {'status': 403, 'title': 'Forbidden', 'detail': 'Authorization failed'}",
  "base_url": "https://integrate.api.nvidia.com/v1"
}
```

### 3. Check config.yaml for Provider Settings

```
~/.hermes/config.yaml
```

The `auxiliary` section (lines ~144-209) configures each auxiliary feature:
- `provider: auto` — uses the default provider from model config
- `provider: ''` — disabled
- `provider: name` / `base_url: url` / `api_key: key` — explicit configuration

### 4. Verify Environment Variables

```bash
echo $NVIDIA_API_KEY  # or relevant API key env var
```

Keys in `auth.json` come from:
- `env:VARNAME` — environment variable
- `file:path` — file containing the key
- `keyring:service` — system keyring

## Common Issues and Fixes

### Issue: 403 from NVIDIA API (or any provider)

**Symptoms:** `Error code: 403 - {'status': 403, 'title': 'Forbidden', 'detail': 'Authorization failed'}`

**Cause:** API key is invalid, expired, or exhausted (rate limit / quota hit).

**Fix Options:**

1. **Disable the failing feature** (quick workaround):
   In `~/.hermes/config.yaml`, set the feature's provider to empty:
   ```yaml
   title_generation:
     provider: ''   # disables title generation
   ```

2. **Get a new API key** (proper fix):
   - NVIDIA: https://org.ngc.nvidia.com/ → Account → API Keys
   - Update via: `hermes config set NVIDIA_API_KEY <new-key>`

3. **Reset exhausted status** (if key is valid but was temporarily exhausted):
   Edit `~/.hermes/auth.json` and remove the `"last_status": "exhausted"` line, or delete the entry entirely and restart Hermes.

### Issue: Credential Pool Marked Key as Exhausted

**Symptoms:** Logs show `credential pool: marking NVIDIA_API_KEY exhausted (status=403)`

**Cause:** The credential pool automatically marks keys that return 403 as exhausted and rotates to the next available key. If all keys are exhausted, requests fail.

**Fix:**
1. Get a fresh API key from the provider
2. Update the credential in `auth.json` or the env var
3. Delete the exhausted entry from `auth.json` and restart, OR use `hermes config set` to update

### Issue: Auxiliary Feature Uses Wrong Provider

**Symptoms:** Feature fails even though main model works.

**Cause:** Auxiliary features like `title_generation`, `vision`, `session_search`, etc. can have independent provider settings that override the default.

**Fix:** Check the `auxiliary.<feature>.provider` setting in `config.yaml`. If set to `auto`, it uses the main model provider. If empty (`''`), the feature is disabled.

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

## References

- `references/403-nvidia-title-generation-fix.md` — session transcript: 403 from NVIDIA API for title_generation, root cause was malformed/exhausted API key, fix was disabling the feature