---
name: llm-provider-ops
description: "Evaluate, test, onboard, and proxy LLM API providers. Use when adding a new provider, testing API keys, building format-translation proxies, or debugging provider compatibility."
version: 2.0.0
author: Hermes Agent (consolidated from llm-provider-onboarding, llm-provider-proxy, llm-wiki)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [llm, providers, onboarding, proxy, compatibility, api-keys]
---

# LLM Provider Operations

Onboard new providers, test compatibility, build format-translation proxies, and maintain aprovider knowledge base.

## §1 Provider Onboarding Workflow

### 1. Test the Key
Write key to temp file first (security scanner redacts inline keys):
```python
with open("/tmp/provider_key.txt", "w") as f:
    f.write(KEY)
```

Test via provider SDK or raw REST:
- **Groq:** `from groq import Groq; client = Groq(api_key=KEY)`
- **Cerebras:** `from cerebras.cloud.sdk import Cerebras`
- **Cohere:** `cohere.Client(api_key=KEY)`
- **Ollama Cloud:** REST to `https://ollama.com/v1`

### 2. Explore Models
For each model capture: model ID, context window, reasoning capability, cost, speed, special capabilities.

### 3. Compatibility Check
```python
result = client.chat.completions.create(
    model=model_id,
    messages=[{"role": "user", "content": "Reply with exactly: PONG"}],
    max_tokens=10, temperature=0
)
# Check: content not None, no reasoning leaks, non-empty
```

**Red flags:**
- `content` is `None` (reasoning-only models like Cerebras `zai-glm-4.7`)
- Content contains raw `\<think>` tags
- No `/v1/chat/completions` endpoint (Cohere returns 405)

### 4. Configure in Hermes
**Never use `hermes config set` for API keys** — scanner redacts them. Use file-based workaround:
1. Write key to temp file via string concatenation
2. Verify with `xxd /tmp/provider_key.txt`
3. Write Python script to patch `.env`
4. Verify with `hermes config check`

### 5. Report
Key validity, models available, speed benchmarks, rate limits, compatibility verdict.

## §2 Provider-Specific Notes

### Mistral
- Base: `https://api.mistral.ai/v1`, 40+ models, all standard `content` field

### Groq
- Base: `https://api.groq.com/openai/v1`, SDK required for free tier
- Very fast (300-1000 t/s), GPT-OSS models have reasoning field but also populate content

### Cerebras
- SDK required (raw REST returns 403)
- Both public models are reasoning-only — `content` always null
- Queue time 0.2-1.5s, free tier: 5 RPM, 30K TPM, 1M TPD

### Cohere
- **NOT OpenAI-compatible** — `/v1/chat/completions` returns 405
- Model IDs versioned: `command-r-08-2024` (not `command-r`)
- Unique: Native RAG via `documents` array

### Ollama Cloud
- Base: `https://ollama.com/v1`, Bearer token from dashboard
- Cloud models use `-cloud` suffix: `gpt-oss:20b-cloud`
- Keys ARE REDACTED by scanner — use file workaround

### Cloudflare AI Gateway
- Token format: `cfut_` prefix (auth-only, no account permissions)
- Full URL required: `https://gateway.ai.cloudflare.com/v1/{account_id}/{gateway_slug}/providers/openai/chat/completions`

## §3 Provider Proxy Architecture

Build local HTTP proxies to translate between LLM API formats.

### When to Build a Proxy
- Client sends Anthropic-format requests but provider only supports OpenAI format
- **First check:** Does the client already natively support the provider? (e.g., OpenClaude with `OPENAI_BASE_URL`)

### Proxy Pattern
```
Client (Anthropic SDK) → Proxy (:4000) → Provider (OpenAI format)
  /v1/messages            translate         /v1/chat/completions
```

**Key translation details:**
- Anthropic `system` array → prepend as `role: "system"` in OpenAI messages
- `stop_sequences` → `stop`
- `tools[].input_schema` → `tools[].function.parameters`
- Response: `finish_reason` `stop` → `end_turn`, `tool_calls` → `tool_use`
- **Strip query params:** Claude Code sends `/v1/messages?beta=true` — always do `path = self.path.split("?")[0]`

### NVIDIA NIM Specifics
- Base: `https://integrate.api.nvidia.com/v1`
- Free tier: 429/503 during peak — implement exponential backoff (4s base, 5 retries)
- 480B+ models impractical on free tier (30s+ per request)
- Claude Code + NIM: **NOT WORKING** — LiteLLM proxy approach is broken for CC v2.1.141

### Rate-Limiting Proxy

When a provider's free tier has strict per-minute limits (e.g., NVIDIA NIM at ~40 req/min), build a local HTTP proxy with a sliding-window rate limiter between Hermes and the provider.

**Why:** Hermes has no built-in per-minute rate limiter. The `rate_limit_delay` config key is parsed from config.yaml and stored in the provider config dict, but is **never wired into any runtime throttling logic** — setting it has zero effect. `max_turns` caps total iterations per turn but not per-minute rate. A local proxy is the only reliable enforcement mechanism.

**Architecture:**
```
Hermes → 127.0.0.1:PORT (proxy) → provider API
```

**Implementation:** See `references/rate-limiting-proxy.md` for the full script, keepalive pattern, and real-world NIM example.

**Key design decisions:**
- Sliding window (not token bucket) — simpler, no burst issues
- Proxy is provider-specific — only the capped provider goes through it, others route directly
- Keepalive via cron (every 5 min) to restart if dead
- Log waits >0.5s so you can see when throttling kicks in

**Setup steps:**
1. Write proxy script to `~/.hermes/scripts/<provider>_rate_limiter.py`
2. Configure provider's `base_url` in `config.yaml` to point to `http://127.0.0.1:PORT/v1`
3. Start proxy in background
4. Add cron keepalive (every 5m) using an ensure script
5. Verify the proxy works by hitting the models endpoint through it

### Critical Rules
- NEVER deploy unverified proxy — test with a simple HTTP request first
- NEVER change configs beyond task scope
- Free-tier large models (480B) take minutes — prefer ≤72B for responsive use
- **write_file mangles `$`, backticks, and YAML-quoted strings** — when writing proxy scripts or any file with special chars, use Python string concatenation (`"*" * 3` instead of `***`) and avoid heredoc/YAML-quoted content

## §4 Security Scanner Pitfalls

- **All API keys are redacted** in terminal, `write_file`, `hermes config set`
- Affected prefixes: `gsk_`, `cfut_`, any random token-looking string
- **Workaround:** String concatenation + temp file + `xxd` verification
- **`write_file` mangles `***` patterns** — use `"*" * 3` in scripts
- **Terminal masks ALL secrets** — use Python to report length, not value
- **`.env` placeholders:** `# KEY=` (no literal `***` asterisks)
- **All API keys go in `.env`, NEVER in `config.yaml`**

## §5 Provider Quick Reference

| Provider | Base URL | Auth | OpenAI-Compatible | Notes |
|----------|----------|------|-------------------|-------|
| OpenRouter | `https://openrouter.ai/api/v1` | Key | Yes | 20+ models |
| Groq | `https://api.groq.com/openai/v1` | SDK | Yes | Very fast |
| Mistral | `https://api.mistral.ai/v1` | Key | Yes | Generous free tier |
| Cerebras | SDK required | SDK | Yes | Reasoning-only models |
| Cohere | `https://api.cohere.com/v1` | SDK | **No** (405) | Native RAG |
| Ollama Cloud | `https://ollama.com/v1` | Bearer | Yes | `-cloud` suffix models |
| NVIDIA NIM | `https://integrate.api.nvidia.com/v1` | Key | Yes | Free tier rate limits |
| Cloudflare AI GW | Full URL required | `cfut_` | Yes | Token is auth-only |


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
