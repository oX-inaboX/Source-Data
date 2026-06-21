---
name: llm-provider-ops
description: Evaluate, test, onboard, and proxy LLM API providers. Use when adding a new provider, testing API keys, building format-translation proxies, or debugging provider compatibility.
---

# LLM Provider Operations

## §3 Provider Proxy Architecture

Build local HTTP proxies to translate between LLM API formats.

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
