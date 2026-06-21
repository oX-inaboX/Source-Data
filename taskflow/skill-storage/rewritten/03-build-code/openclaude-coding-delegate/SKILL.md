---
name: openclaude-coding-delegate
description: Delegate primary coding work to OpenClaude (v0.11.0) configured with NVIDIA NIM — your go-to Claude Code mimic for bounded coding tasks, refactors, and investigations.
---

# OpenClaude Coding Delegate

## User Prompt Preferences

- **Keep prompts SMALL.** The user has explicitly rejected overloaded prompts.
  Target: ~50 words for the instruction, plus essential inline context only.
  Never embed full source documents in the prompt.
- **One doc per session — STRICT.** Never batch multiple output files in a single
  OC call. Each output document gets its own `openclaude -p` invocation, even if
  the prompts are nearly identical. The user has explicitly corrected this: "Break it
  down to 1 role at a time" and "why did you do two files at once.. don't do that."
- **Pre-process before delegating.** Do the heavy extraction, subsampling, and chunking
  yourself at the Hermes level. OC gets the already-condensed version.
- **Smoke test first** before any multi-session batch run.
- **Prompt length limit for NIM free tier:** If the prompt exceeds ~400 words with
  detailed specs, NIM free tier consistently times out at 300s. When a task requires
  that much detail, write the file directly at the controller level instead of
  delegating to OC. Use OC for tasks where the prompt fits in ~300 words.

---

## 🔴 MANDATORY: DELEGATE, DON'T SELF-REVIEW

**When this skill is loaded, you MUST delegate coding/review tasks to OpenClaude via `terminal()` — NOT do them yourself.** The user has explicitly corrected this: "are you using openclaude" and "just tell openclaude to review it." If you find yourself reading source files and writing analysis directly, STOP. You are violating the skill's core purpose.

- **Code review** → `openclaude -p "Read lines X-Y of file.py. Check for: [specific list]. Report errors with line numbers."`
- **Bug fixing** → `openclaude -p "Context: ... Task: Fix ... Verify: ..."`
- **Refactoring** → `openclaude -p "Context: ... Task: Refactor ... Constraints: ..."`
- **Never** read 6800+ line files yourself to find bugs. That's what OpenClaude is for.

---

## 🔴 WORKSPACE CONVENTION: "Claude Code" == OpenClaude

**Any reference to "Claude Code" in this workspace — in docs, tasks, delegation prompts, internal discussion, skills, plans, or any other context — IS OpenClaude.** Full stop.

- **"Use Claude Code"** → `openclaude -p "task"` at `/usr/bin/openclaude`
- **"Claude Code task"** → delegate to OpenClaude with NVIDIA NIM chain
- **"Claude Code clone/fork/replacement"** → already running OpenClaude — this IS it
- **"Claude Code docs/docs about Claude Code"** → this skill + `~/.openclaude/` config are the reference

**Rationale:** OpenClaude (`/usr/bin/openclaude` v0.11.0) with NVIDIA NIM free tier (`qwen/qwen3-coder-480b-a35b-instruct` via its `nvidia-nim` profile talking directly to `https://integrate.api.nvidia.com/v1`) is this workspace's Claude Code substitute. Anthropic's actual Claude Code binary doesn't exist here. Every workflow, pattern, and delegation that mentions "Claude Code" routes through OpenClaude.

*This convention applies automatically — no need to ask for confirmation each time.*

---

## What This Is

A Hermes skill for using **OpenClaude** (`/usr/bin/openclaude`, v0.11.0) as your primary coding agent — the same way you'd use Claude Code. OpenClaude calls NVIDIA NIM's native OpenAI-compatible API directly (no translation proxy needed).

**Instead of Hermes doing all the file I/O and shell work, delegate bounded coding work to OpenClaude.** Keeps your context clean, offloads heavy reasoning, and uses your existing OpenClaude provider chain.

---

## Decision Tree for Jynx (When to Route)

```
Coding request received
│
├─ Quick one-shot edit / bounded feature (1-5 files)
│   → Pattern 1: delegate_task → openclaude --dangerously-skip-permissions -p "task"
│     (default model: qwen3-coder-480b via NVIDIA NIM)
│
├─ Multi-step / investigatory / needs Q&A
│   → Pattern 2: Background TUI session
│     Start openclaude in pty, submit prompts iteratively
│
├─ Continue existing work
│   → Pattern 3: openclaude -c
│
├─ Needs custom reviewer / specialist agent
│   → Pattern 4: openclaude -p --agents '{"name": {...}}'
│
└─ Entire plan from writing-plans skill
    → Compose: write plan → delegate each task to openclaude -p
      via subagent-driven-development review pipeline
```

---

## Common Flags & Options

- **`-p "prompt"`** — One-shot, non-interactive output (Claude Code style)
- **`-c` / `--continue`** — Resume last session in current directory
- **`--model <name>`** — Override model (maps through profile env vars)
- **`--agent <name>`** — Select agent (default or custom via `--agents`)
- **`--add-dir <path>`** — Allow tool access to additional directories
- **`--dangerously-skip-permissions`** — Bypass permission prompts (sandbox only)
- **`--bare`** — Minimal mode: skip hooks, LSP, plugins, auto-memory
- **`--append-system-prompt "..."`** — Add extra instructions to system prompt
- **`--allowedTools "Bash(git:*) Edit"`** — Restrict tool access

---

## Integration with Subagent-Driven Development

When pairing OpenClaude delegation with the `subagent-driven-development` review pipeline:

1. **Plan** with `writing-plans` skill → markdown plan
2. **Implement** each task via Hermes → delegate_task → openclaude -p
3. **Review** spec compliance and code quality via delegate_task subagents (file-only reviews)
4. **Verify** full test suite, then final integration review

Each implementation subagent gets context like:
```
Use OpenClaude to implement Task 3 from the plan:
[full task text]

1. cd <repo>
2. openclaude -p "Context: ... Task: ... Constraints: ..."
3. Verify with tests
```

---

## Pitfalls

- **`delegate_task` mechanical launcher often fails for OpenClaude:** When using
  `delegate_task` to launch `openclaude -p`, the subagent's own model (e.g.,
  nemotron-3-super-120b:free) may fail to properly format the `openclaude -p`
  command string — it drops mangled quotes, omits `--dangerously-skip-permissions`,
  or wraps the prompt incorrectly. The result is `exit code 1` with "Input must be
  provided either through stdin or as a prompt argument" or silent hangs.
  **Fix:** For document generation tasks, call `terminal()` directly from the
  controller session instead of using `delegate_task`. Reserve `delegate_task`
  mechanical launcher for cases where the subagent is doing its own reasoning
  about code, not just shelling out to OC.
- **Subagent delegation model is separate from OpenClaude's model** — `delegation.model`
  in config.yaml controls the **subagent's brain** (the Hermes subagent that launches
  OpenClaude via `delegate_task`). This is a DIFFERENT model from whatever OpenClaude
  uses via NVIDIA NIM. If the subagent's own model is slow on OpenRouter free tier,
  the delegation returns `exit_reason: "interrupted"` with `"waiting for model response"`
  even though OpenClaude itself works fine. **Fix:** use Pattern 1a (Mechanical Launcher)
  to strip subagent reasoning.
- **`minimaxai/minimax-m2.7` is a false-positive on NVIDIA NIM free tier** — It appears
  in `GET /v1/models` but POST to chat completions consistently times out (HTTP 000).
  Do NOT use this model. `qwen/qwen3-coder-480b-a35b-instruct` is confirmed working.
- **`settings.json` `ANTHROPIC_DEFAULT_*` can override the profile** — Even if
  `.openclaude-profile.json` has the right `OPENAI_MODEL`, the `settings.json` env block
  has `ANTHROPIC_DEFAULT_HAIKU/OPUS/SONNET_MODEL` which OpenClaude's internal
  Anthropic SDK adapter reads for the final API request. If these point to a different
  model (or a broken one like minimax-m2.7), the profile setting is silently overridden.
  Both files must be kept in sync.
- **qwen3-coder-480b is SLOW** on free NVIDIA NIM tier (480B parameters). A `-p` task
  that processes 5+ files can take 2-5 minutes. Be patient.
- **File-read tool stalls on files >1-2KB** — OpenClaude's `Read` tool (which reads files from
  disk) reliably times out or hangs when the target file exceeds approximately 1-2KB on this
  NIM tier. **Do NOT** have OC read large files from disk in `-p` mode. Instead, inline the
  essential content directly in the prompt string, or pre-process the source material into
  sub-2KB chunks before passing to OC. Verified thresholds: 160B = PASS, 1.7KB = interrupted,
  5KB = timeout, 27KB = interrupted. Smoke test (`openclaude -p "Write /tmp/smoke.md with READY"`)
  is a reliable way to confirm the pipeline is alive before starting a multi-session run.
- **Timeout chain is long** — 5 values must all be aligned or delegation fails silently:
  - `terminal.timeout` (config.yaml) — Hermes terminal commands
  - `terminal.lifetime_seconds` (config.yaml) — persistent shell lifespan
  - `code_execution.timeout` (config.yaml) — code_exec tool
  - `delegation.child_timeout_seconds` (config.yaml) — subagent lifetime
  - `BASH_DEFAULT_TIMEOUT_MS` env var — OpenClaude's internal bash timeout
  - Set all to **600s (10 min)** minimum. If any one fires early, the whole delegation chain breaks.
- **`openclaude -p` is non-interactive** — it won't ask questions. Make your prompt self-contained with full context.
- **OpenClaude uses PTY for TUI** — background sessions need `pty=True`.
- **Don't share workdirs** across parallel OpenClaude sessions. Use temp dirs or separate branches.
- **Session history grows** — `~/.openclaude/history.jsonl` accumulates. Prune periodically if needed.
- **NVIDIA NIM has rate limits** on free tier. 503 errors are retried internally with exponential backoff (3 retries, 2-10s delay). Sustained heavy use may hit limits.
- **OpenClaude talks directly to NVIDIA NIM** — the `nvidia-nim` profile sets `OPENAI_BASE_URL` directly at `https://integrate.api.nvidia.com/v1`. No translation proxy is in the path. If you find proxy configs in the openclaude directory, check `.openclaude-profile.json` to trace the real request path before debugging them.
- **The env vars** from `.openclaude-profile.json` (`OPENAI_BASE_URL`, etc.) are set when using OpenClaude's profile system. When invoking from a subagent terminal, you may need to export them explicitly or use the `--model` flag directly.
- **NIM free tier timeout thresholds** — See `references/nim-timeout-thresholds.md` for verified prompt size limits and workarounds. Key: keep prompts under 300 words, one file per call, write directly if prompt exceeds threshold.
- **NIM rate limit after consecutive heavy calls** — After 3-4 consecutive `openclaude -p` calls with large context, NIM free tier consistently times out at 600s. **Fix:** insert a 30s `sleep` between heavy passes. See `references/nim-pipeline-patterns.md` for the verified cooldown pattern and full timings table from the 2026-05-25 staging run.
- **`--bare` flag does NOT reduce NIM timeout pressure** — The `--bare` flag skips OC's local hooks/plugins but doesn't reduce the API request size or NIM processing time. Don't rely on it to fix timeouts.
- **Multi-file entity creation: write directly, don't delegate** — Tasks that require creating 3+ output files in one call (e.g., CALDNA: 3 CDNA + 2 LDNA + report) consistently timeout on NIM free tier. **Fix:** Write multi-file outputs directly at the controller level using `write_file`/`patch`. Reserve OC `-p` for single-file generation tasks.
- **File reference pattern for large specs** — When a task requires a large format spec (100+ lines), write a condensed reference file to `/tmp/` and point OC to it instead of inlining. Example: `write_file('/tmp/spec-ref.md', condensed_spec)` then prompt: "Read /tmp/spec-ref.md". This keeps the prompt under the 300-word threshold while giving OC full spec access.
- **NIM free tier `[context]` warning flood** — On `qwen/qwen3-coder-480b-a35b-instruct`, OpenClaude floods the terminal output with hundreds of `[context] Warning: model not in integration model metadata` lines. This is **normal and harmless** — it does NOT mean the model is broken or timing out. The actual review output appears AFTER the flood of warnings. Do not abort or re-run; wait for the real output to appear. The model processes the request despite the warnings.

---

## Pattern 6: Kaggle GPU Cloud OpenClaude (Local Orchestration)

**Use this when the user asks to code with OpenClaude and the Kaggle pipeline is available.**

This is a local orchestration layer that runs OpenClaude against models hosted on Kaggle's dual T4 GPUs, tunneled back via cloudflared + ntfy.

**Important:** `qwen3.6:35b` **does not run** on Kaggle's dual T4 (OOM on system RAM). The working model is `qwen3:8b`. See `references/kaggle-ram-constraints.md` for details.

## Relation to Other Skills

- **`opencode`** — Uses OpenCode CLI (different tool, different provider config)
- **`subagent-driven-development`** — Multi-agent 2-stage review pipeline — composes WITH this skill
- **`writing-plans`** — Creates plans that this skill executes
- **`systematic-debugging`** — Use when OpenClaude encounters a bug it can't solve — follow root-cause before fix

## Pitfalls

- **`delegate_task` mechanical launcher often fails for OpenClaude:** When using
  `delegate_task` to launch `openclaude -p`, the subagent's own model (e.g.,
  nemotron-3-super-120b:free) may fail to properly format the `openclaude -p`
  command string — it drops mangled quotes, omits `--dangerously-skip-permissions`,
  or wraps the prompt incorrectly. The result is `exit code 1` with "Input must be
  provided either through stdin or as a prompt argument" or silent hangs.
  **Fix:** For document generation tasks, call `terminal()` directly from the
  controller session instead of using `delegate_task`. Reserve `delegate_task`
  mechanical launcher for cases where the subagent is doing its own reasoning
  about code, not just shelling out to OC.
- **Subagent delegation model is separate from OpenClaude's model** — `delegation.model`
  in config.yaml controls the **subagent's brain** (the Hermes subagent that launches
  OpenClaude via `delegate_task`). This is a DIFFERENT model from whatever OpenClaude
  uses via NVIDIA NIM. If the subagent's own model is slow on OpenRouter free tier,
  the delegation returns `exit_reason: "interrupted"` with `"waiting for model response"`
  even though OpenClaude itself works fine. **Fix:** use Pattern 1a (Mechanical Launcher)
  to strip subagent reasoning.
- **`minimaxai/minimax-m2.7` is a false-positive on NVIDIA NIM free tier** — It appears
  in `GET /v1/models` but POST to chat completions consistently times out (HTTP 000).
  Do NOT use this model. `qwen/qwen3-coder-480b-a35b-instruct` is confirmed working.
- **`settings.json` `ANTHROPIC_DEFAULT_*` can override the profile** — Even if
  `.openclaude-profile.json` has the right `OPENAI_MODEL`, the `settings.json` env block
  has `ANTHROPIC_DEFAULT_HAIKU/OPUS/SONNET_MODEL` which OpenClaude's internal
  Anthropic SDK adapter reads for the final API request. If these point to a different
  model (or a broken one like minimax-m2.7), the profile setting is silently overridden.
  Both files must be kept in sync.
- **qwen3-coder-480b is SLOW** on free NVIDIA NIM tier (480B parameters). A `-p` task
  that processes 5+ files can take 2-5 minutes. Be patient.
- **File-read tool stalls on files >1-2KB** — OpenClaude's `Read` tool (which reads files from
  disk) reliably times out or hangs when the target file exceeds approximately 1-2KB on this
  NIM tier. **Do NOT** have OC read large files from disk in `-p` mode. Instead, inline the
  essential content directly in the prompt string, or pre-process the source material into
  sub-2KB chunks before passing to OC. Verified thresholds: 160B = PASS, 1.7KB = interrupted,
  5KB = timeout, 27KB = interrupted. Smoke test (`openclaude -p "Write /tmp/smoke.md with READY"`)
  is a reliable way to confirm the pipeline is alive before starting a multi-session run.
- **Timeout chain is long** — 5 values must all be aligned or delegation fails silently:
  - `terminal.timeout` (config.yaml) — Hermes terminal commands
  - `terminal.lifetime_seconds` (config.yaml) — persistent shell lifespan
  - `code_execution.timeout` (config.yaml) — code_exec tool
  - `delegation.child_timeout_seconds` (config.yaml) — subagent lifetime
  - `BASH_DEFAULT_TIMEOUT_MS` env var — OpenClaude's internal bash timeout
  - Set all to **600s (10 min)** minimum. If any one fires early, the whole delegation chain breaks.
- **`openclaude -p` is non-interactive** — it won't ask questions. Make your prompt self-contained with full context.
- **OpenClaude uses PTY for TUI** — background sessions need `pty=True`.
- **Don't share workdirs** across parallel OpenClaude sessions. Use temp dirs or separate branches.
- **Session history grows** — `~/.openclaude/history.jsonl` accumulates. Prune periodically if needed.
- **NVIDIA NIM has rate limits** on free tier. 503 errors are retried internally with exponential backoff (3 retries, 2-10s delay). Sustained heavy use may hit limits.
- **OpenClaude talks directly to NVIDIA NIM** — the `nvidia-nim` profile sets `OPENAI_BASE_URL` directly at `https://integrate.api.nvidia.com/v1`. No translation proxy is in the path. If you find proxy configs in the openclaude directory, check `.openclaude-profile.json` to trace the real request path before debugging them.
- **The env vars** from `.openclaude-profile.json` (`OPENAI_BASE_URL`, etc.) are set when using OpenClaude's profile system. When invoking from a subagent terminal, you may need to export them explicitly or use the `--model` flag directly.
- **NIM free tier timeout thresholds** — See `references/nim-timeout-thresholds.md` for verified prompt size limits and workarounds. Key: keep prompts under 300 words, one file per call, write directly if prompt exceeds threshold.
- **NIM rate limit after consecutive heavy calls** — After 3-4 consecutive `openclaude -p` calls with large context, NIM free tier consistently times out at 600s. **Fix:** insert a 30s `sleep` between heavy passes. See `references/nim-pipeline-patterns.md` for the verified cooldown pattern and full timings table from the 2026-05-25 staging run.
- **`--bare` flag does NOT reduce NIM timeout pressure** — The `--bare` flag skips OC's local hooks/plugins but doesn't reduce the API request size or NIM processing time. Don't rely on it to fix timeouts.
- **Multi-file entity creation: write directly, don't delegate** — Tasks that require creating 3+ output files in one call (e.g., CALDNA: 3 CDNA + 2 LDNA + report) consistently timeout on NIM free tier. **Fix:** Write multi-file outputs directly at the controller level using `write_file`/`patch`. Reserve OC `-p` for single-file generation tasks.
- **File reference pattern for large specs** — When a task requires a large format spec (100+ lines), write a condensed reference file to `/tmp/` and point OC to it instead of inlining. Example: `write_file('/tmp/spec-ref.md', condensed_spec)` then prompt: "Read /tmp/spec-ref.md". This keeps the prompt under the 300-word threshold while giving OC full spec access.
- **NIM free tier `[context]` warning flood** — On `qwen/qwen3-coder-480b-a35b-instruct`, OpenClaude floods the terminal output with hundreds of `[context] Warning: model not in integration model metadata` lines. This is **normal and harmless** — it does NOT mean the model is broken or timing out. The actual review output appears AFTER the flood of warnings. Do not abort or re-run; wait for the real output to appear. The model processes the request despite the warnings.

---



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
