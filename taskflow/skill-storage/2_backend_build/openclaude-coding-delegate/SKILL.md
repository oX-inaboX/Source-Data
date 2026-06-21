---
name: openclaude-coding-delegate
description: "Delegate primary coding work to OpenClaude (v0.11.0) configured with NVIDIA NIM — your go-to Claude Code mimic for bounded coding tasks, refactors, and investigations."
version: 1.4.0
author: Jynx / Ox's Hodgeywood Studios
license: MIT
platforms: [linux, macos]
metadata:
  hermes:
    tags: [Coding-Agent, OpenClaude, NVIDIA-NIM, Delegation, Primary-Coding]
    related_skills: [subagent-driven-development, writing-plans, systematic-debugging]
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

## Your OpenClaude Setup (from `~/.openclaude/`)

### Provider Chain

- **Binary**: `/usr/bin/openclaude` (v0.11.0)
- **Profile**: `nvidia-nim` (stored in `.openclaude-profile.json`)
- **Model**: `moonshotai/kimi-k2.6` on NVIDIA NIM free tier
- **Base URL**: `https://integrate.api.nvidia.com/v1`
- **Profile env vars**: `OPENAI_BASE_URL`, `OPENAI_MODEL`, `OPENAI_API_KEY`, `NVIDIA_NIM=1`
- **Activate profile via**: `export CLAUDE_CODE_PROFILE=nvidia-nim` (loads all env vars)
- **settings.json model**: `qwen/qwen3-coder-480b-a35b-instruct`

> **⚠️ Dual-file trap:** OpenClaude reads the model from TWO places:
> 1. `~/.openclaude/.openclaude-profile.json` → `env.OPENAI_MODEL`
> 2. `~/.openclaude/settings.json` → `env.ANTHROPIC_DEFAULT_*` + top-level `"model"`
>
> The `ANTHROPIC_DEFAULT_*` env vars in `settings.json` can OVERRIDE the profile's
> `OPENAI_MODEL`. Both files must point to the SAME working model. If they drift,
> `openclaude -p` may hang silently. Check both.
>
> **NVIDIA NIM model false-positive:** `minimaxai/minimax-m2.7` is listed in the
> NVIDIA NIM model catalog (`GET /v1/models`) but chat completions POST requests
> consistently time out on free tier. Do NOT use this model — it appears available
> but never responds. `qwen/qwen3-coder-480b-a35b-instruct` is the confirmed-working
> model (<1s response).

> **Note:** OpenClaude talks directly to NVIDIA NIM via its `nvidia-nim` profile (`OPENAI_BASE_URL` → `https://integrate.api.nvidia.com/v1`). No translation proxy is needed. The `litellm-config.yaml` file exists for alternative routing but is dormant — not required for normal operation.

### Key Files

```
~/.openclaude/
├── .openclaude-profile.json    # Active profile (nvidia-nim) with env vars
├── settings.json                # UI/model settings, theme
├── litellm-config.yaml          # LiteLLM model routing to NIM (dormant)
├── history.jsonl                # Session history
├── sessions/                    # Active session data
├── projects/                    # Per-project configs
├── plugins/                     # OpenClaude plugins
└── cache/                       # Cached data
```

### Model Mapping — How OpenClaude picks the model name sent to NVIDIA

OpenClaude reads `settings.json` which has an `env` block with `ANTHROPIC_DEFAULT_HAIKU_MODEL`, `ANTHROPIC_DEFAULT_OPUS_MODEL`, and `ANTHROPIC_DEFAULT_SONNET_MODEL`. These env vars tell OpenClaude what model name to send in the API request for each tier.

**Critical:** These MUST point to the actual model ID that NVIDIA NIM supports, NOT to alias names. Wrong:

```
ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-4-5
```

Correct:

```
ANTHROPIC_DEFAULT_SONNET_MODEL=qwen/qwen3-coder-480b-a35b-instruct
```

If they point to alias names, OpenClaude sends `model=claude-sonnet-4-5` to NVIDIA NIM's API and gets a 404 error. The `settings.json` model field (top-level `"model"`) is only the UI fallback — the `ANTHROPIC_DEFAULT_*` env vars in the `env` block override it at the API call level.

The `nvidia-nim` profile (`~/.openclaude/.openclaude-profile.json`) sets `OPENAI_MODEL` but OpenClaude's internal Anthropic SDK adapter reads the `ANTHROPIC_DEFAULT_*` env vars for the final API request, not `OPENAI_MODEL`.

---

## Delegation Patterns

### Pattern 1: One-Shot Coding Task (Primary)

Use `openclaude -p` for bounded, non-interactive tasks. This is the workhorse pattern.

```python
# Inside your Hermes controller session:
subgoal = f"""Use OpenClaude to complete this coding task.

1. cd {repo_dir}
2. Set the NVIDIA NIM profile env:
   export CLAUDE_CODE_PROFILE=nvidia-nim
   export BASH_DEFAULT_TIMEOUT_MS=600000
3. Run: openclaude --dangerously-skip-permissions -p "Complete the following task with full implementation..."
4. Verify tests pass after implementation
5. Report: files changed, test results, any remaining issues

REPO CONTEXT:
- Python project at {repo_dir}
- Uses pytest, run from project root
- Follow existing patterns in the codebase
"""

delegate_task(goal=subgoal, toolsets=['terminal', 'file'])
```

**Prompt structure for `openclaude -p`:**

```
CONTEXT: [repo, area of code, existing patterns]
TASK: [specific, bounded description of work]
CONSTRAINTS: [testing expectations, style, naming]
VERIFICATION: [how to confirm it worked]
```

**Bad:** "Fix the login"
**Good:** `openclaude --dangerously-skip-permissions -p "Context: Flask app with JWT auth in src/auth/. Task: Add refresh token rotation — issue new refresh token on each /refresh call, invalidate old one in Redis. Store with 7-day TTL. Run pytest tests/test_auth.py -v to verify."`

### Pattern 1a: Mechanical Launcher (Prevents Subagent Model Stall)

**Use this when the subagent's own reasoning model is slow.** Key insight: `delegate_task`
spawns a subagent that uses `delegation.model` from config.yaml for its own thinking —
this is a **separate model** from OpenClaude's model. If the subagent's model stalls
mid-reasoning, the delegation fails before OpenClaude even runs.

The fix: instruct the subagent to be a **mechanical launcher** — no reasoning, no planning:

```python
delegate_task(
    goal="Mechanical: run openclaude -p and return output. No thinking, no planning.",
    context=f"""
    CRITICAL: You are a mechanical launcher. Do NOT reason about the task itself.
    Your ONLY job is to run this EXACT command and return the output.

    1. cd {repo_dir}
    2. export CLAUDE_CODE_PROFILE=nvidia-nim
       export BASH_DEFAULT_TIMEOUT_MS=600000
    3. openclaude --dangerously-skip-permissions -p "Context: ... Task: ..."
    4. Report: exact exit code, exact terminal output, files created

    If the command is slow, wait for it. Do NOT think or plan in the meantime.
    """,
    toolsets=['terminal', 'file']
)
```

**Signal to use this pattern:** previous delegation attempts returned
`exit_reason: "interrupted"` with `"waiting for model response"` — the subagent's own
model stalled mid-think. The mechanical pattern eliminates that failure mode.

### Pattern 2: Interactive Session (Iterative / Complex)

For tasks needing back-and-forth, Q&A, or multi-step work:

```python
# Start OpenClaude in background (needs pty for TUI)
terminal(command="openclaude", workdir="~/project", background=True, pty=True)
# -> returns session_id

# Submit initial prompt
process(action="submit", session_id="<id>",
        data="Investigate why the parser fails on empty input and fix it")

# Monitor
process(action="poll", session_id="<id>")
process(action="log", session_id="<id>")

# Send follow-up instructions
process(action="submit", session_id="<id>",
        data="Now add a test for the edge case")

# Exit — Ctrl+C or kill
process(action="write", session_id="<id>", data="\\x03")
```

### Pattern 3: Continue Last Session

```python
terminal(command="openclaude -c", workdir="~/project", background=True, pty=True)
```

### Pattern 5: Small-Prompt Chunking (Document Generation)

**Use this for non-coding tasks** — document generation, research synthesis, analysis —
where the source material is >2KB and OC's tool-based file read is unreliable.

**Context:** On NVIDIA NIM free tier with `qwen/qwen3-coder-480b-a35b-instruct`,
OpenClaude's tool-based file read (`Read` tool) **reliably stalls or times out when
the target file exceeds ~1-2KB**. Inline prompts work fine at any length but bloating
the prompt with source material defeats the purpose of using OC at all.

**The fix:** Pre-process the source material into sub-2KB chunks, pass them in the
prompt itself as inline context, and run one OC session per output doc:

```python
# Inside your Hermes controller:
# 1. Pre-process source into <2KB chunks
# 2. For each chunk, run a focused OC session:

terminal(command=f"""
export CLAUDE_CODE_PROFILE=nvidia-nim
export BASH_DEFAULT_TIMEOUT_MS=600000
openclaude --dangerously-skip-permissions -p 'TASK: ...
CONTEXT: [sub-2KB inline context, not a file path]
OUTPUT: write to /tmp/target-file.md'
""", timeout=300)
```

**Rules:**
- **One doc per session.** Do not ask OC to generate multiple outputs in one call.
- **Inline the essential context.** Do NOT have OC read source files from disk
  unless the file is under 1KB. Anything larger goes in the prompt string.
- **Smoke test first.** Before a multi-session run, test with:
  `openclaude -p "Write /tmp/smoke.md with one line: READY"`
- **Pre-chunk at the controller level.** Before firing OC sessions, process the
  source material yourself — extract, rephrase, subsample — so the prompt to OC
  is self-contained and under ~500 words.
- **Out-of-band verification.** After all sessions complete, verify the assembly
  file yourself. OC sessions are isolated — none knows what the others produced.

**When NOT to use this pattern:** bounded coding tasks (Pattern 1 works better),
interactive investigation (Pattern 2), any task where the file OC needs to read
is under 1KB (file-read approach works fine at that size).

### Pattern 4: Custom Agent Prompt

OpenClaude supports custom agent definitions via `--agents`:

```python
terminal(command="""openclaude -p --agents '{"reviewer": {"description": "Code reviewer", "prompt": "You are a senior code reviewer. Focus on security, performance, and maintainability."}}' "Review the following code for security issues" """,
         workdir="~/project")
```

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

## References

- `references/timeout-chain.md` — Full timeout chain analysis: 5 config points + env vars that must be aligned to prevent premature termination.
- `references/convention-readme.md` — Workspace convention: "Claude Code" = OpenClaude.
- `references/model-mapping-debug.md` — How model names flow through OpenClaude to NVIDIA NIM, and the settings.json fix for 404 errors.
- `references/file-read-limits.md` — OC tool-based file read stalls on files >1-2KB on NIM free tier; threshold test results and workarounds.
- `references/nim-timeout-thresholds.md` — Verified prompt size limits and workarounds for NIM free tier.
- `references/nim-pipeline-patterns.md` — Multi-pass pipeline execution: verified rate limit cooldown pattern, timeout reference table, file reference pattern, and multi-file output fallback (from Stage 1 staging test 2026-05-25).
- `references/kaggle-ram-constraints.md` — Kaggle GPU cloud RAM constraints; model compatibility.

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


### Config Sanity Check

Before assuming OpenClaude is broken, verify both config files point to the same working model:

```
grep OPENAI_MODEL ~/.openclaude/.openclaude-profile.json
python3 -c "import json; d=json.load(open('/home/ox/.openclaude/settings.json')); print('settings model:', d.get('model')); print('ANTHROPIC_DEFAULT_SONNET_MODEL:', d.get('env',{}).get('ANTHROPIC_DEFAULT_SONNET_MODEL'))"
```

Expected: both show `qwen/qwen3-coder-480b-a35b-instruct`.

### Smoke Test

```
openclaude -p "Respond with exactly: OPENCLAUDE_READY"
```

Expected: output includes OPENCLAUDE_READY, exits cleanly.

### Direct API Test (if smoke test hangs)

curl POST to NVIDIA NIM chat completions with model `qwen/qwen3-coder-480b-a35b-instruct`.
If it times out (HTTP 000), NVIDIA NIM free tier is unavailable or rate-limited.
If it responds in <5s, the problem is OpenClaude config, not the API.

---

## Pattern 6: Kaggle GPU Cloud OpenClaude (Local Orchestration)

**Use this when the user asks to code with OpenClaude and the Kaggle pipeline is available.**

This is a local orchestration layer that runs OpenClaude against models hosted on Kaggle's dual T4 GPUs, tunneled back via cloudflared + ntfy.

**Important:** `qwen3.6:35b` **does not run** on Kaggle's dual T4 (OOM on system RAM). The working model is `qwen3:8b`. See `references/kaggle-ram-constraints.md` for details.

### Architecture

```
Local machine                          Kaggle container
┌──────────────────┐    ntfy push     ┌─────────────────────────┐
│ start_session.sh │ ───────────────> │ kaggle_env.py            │
│  - pushes kernel │                   │  - installs Ollama       │
│  - reads tunnel  │    ntfy poll     │  - pulls qwen3.6:35b     │
│    URL from ntfy │ <─────────────── │  - cloudflared tunnel    │
│  - sets env vars │                   │  - publishes URL to ntfy │
│  - launches OC   │                   │  - polls ntfy for STOP   │
└──────────────────┘                   └─────────────────────────┘
         │
         ▼
┌──────────────────┐
│ OpenClaude       │
│ OPENAI_BASE_URL  │ ──> cloudflared tunnel ──> Ollama on Kaggle
│ = tunnel URL/v1  │     (qwen3.6:35b, 35B params)
│ OPENAI_MODEL     │
│ = qwen3.6:35b    │
└──────────────────┘
```

### Scripts

| Script | Path | Purpose |
|--------|------|---------|
| Start | `~/kaggle_openclaude/start_session.sh` | Pushes Kaggle kernel, reads tunnel URL from ntfy, sets `OPENAI_BASE_URL` + `OPENAI_MODEL`, launches `openclaude` |
| Stop | `~/kaggle_openclaude/stop_session.sh` | Sends STOP to ntfy, kills local OpenClaude |
| Kernel | `~/kaggle_openclaude/kaggle_env.py` | Kaggle-side: Ollama serve, pull qwen3.6:35b, cloudflared tunnel, ntfy poll loop (420 × 50s = ~6h max) |
| Metadata | `~/kaggle_openclaude/kernel-metadata.json` | Kaggle kernel config: `oxinabox/openclaude-runtime`, GPU enabled, private |

### Lifecycle (Automatic)

When the user asks to code with OpenClaude:

1. **Start**: `bash ~/kaggle_openclaude/start_session.sh` — this blocks until the tunnel URL is available and OpenClaude is running. The script itself launches OpenClaude at the end.
2. **Work**: Use OpenClaude interactively or via `-p` prompts.
3. **Stop**: `bash ~/kaggle_openclaude/stop_session.sh` — sends STOP to ntfy, kills local OC.

**Important**: `start_session.sh` is a blocking script that ends with `openclaude` (interactive TUI). For `-p` usage, you need to either:
- Run the setup portion manually (push kernel, wait for tunnel URL, set env vars), then run `openclaude -p` yourself
- Or modify the approach: the script's last line is just `openclaude` — for automation, extract the env var setup and run `openclaude --dangerously-skip-permissions -p "..."` instead.

### Workload Constraints

**1 OpenClaude session (maximum power):**
- Heavy refactoring, full-repo feature additions, complex debugging, deep log analysis
- Context window: safe up to 16k–32k tokens
- Uses full GPU VRAM pool for single context history

**Up to 3 concurrent OpenClaude instances (divided power):**
- Micro-tasking, small isolated scripts, multi-file edits on minor issues
- Context window: restrict each to 4k–8k tokens max
- Do NOT use for deep reasoning or massive code generation simultaneously

**Bottlenecks:**
- VRAM/concurrency: Ollama serializes or splits VRAM context cache → major slowdowns or OOM on Kaggle
- Local RAM (16GB): 3 instances indexing large project directories simultaneously causes heavy swap/lag

### Environment Variables Set by start_session.sh

```
CLAUDE_CODE_USE_OPENAI=1
OPENAI_BASE_URL=<tunnel_url>/v1
OPENAI_MODEL=qwen3.6:35b
```

### Kaggle Kernel Details

- Kernel ID: `oxinabox/openclaude-runtime`
- Model: `qwen3.6:35b` (35B parameters, runs on dual T4 = 30GB VRAM)
- Ollama config: `OLLAMA_NUM_PARALLEL=3`, `OLLAMA_HOST=0.0.0.0`
- Max runtime: ~6 hours (420 × 50s poll loop)
- ntfy topic: `kaggle_tunnel_ox_secret_xyz`

### Pitfalls

- **start_session.sh blocks** — the script ends with `openclaude` (interactive). For `-p` automation, don't just run the script; extract the setup steps.
- **Tunnel URL is dynamic** — cloudflared assigns a new URL each session. Always read from ntfy, never hardcode.
- **Model pull takes time** — `ollama pull qwen3.6:35b` runs in background on Kaggle. First request may be slow until the model is fully loaded into VRAM.
- **Kaggle session limits** — Kaggle has kernel runtime limits. The 420-iteration poll loop (~6h) is the safety cap.
- **STOP signal** — sends "STOP" to ntfy topic; the Kaggle kernel polls and breaks. Also kills local OpenClaude via `pkill`.
- **OLLAMA_NUM_PARALLEL=3** on Kaggle's dual T4 means 3 concurrent requests will compete for VRAM. Stick to 1 for heavy tasks.
- **Ollama install on Kaggle script kernels:** The official `ollama.com/install.sh` requires `zstd` for extraction, which is NOT available on Kaggle's script kernel environment (no `apt-get`). The install fails silently and the `ollama` binary is never placed. **Fix:** Download the static binary directly: `curl -fsSL https://ollama.com/download/ollama-linux-amd64 -o /usr/local/bin/ollama && chmod +x /usr/local/bin/ollama`. Do NOT use the install script on Kaggle.
- **Ollama GitHub release URL 404:** The GitHub releases tarball URL (`github.com/ollama/ollama/releases/latest/download/ollama-linux-amd64.tgz`) may return 404. Use `https://ollama.com/download/ollama-linux-amd64` instead — it's a static binary with no dependencies.
- **start_session.sh blocks on interactive TUI:** The script ends with `openclaude` (interactive). For automation, extract only the env var setup: push kernel, poll ntfy for tunnel URL, export `CLAUDE_CODE_USE_OPENAI=1`, `OPENAI_BASE_URL`, `OPENAI_MODEL`, `OPENAI_API_KEY`, then run `openclaude --dangerously-skip-permissions -p "..."` yourself.

---

## Relation to Other Skills

- **`opencode`** — Uses OpenCode CLI (different tool, different provider config)
- **`subagent-driven-development`** — Multi-agent 2-stage review pipeline — composes WITH this skill
- **`writing-plans`** — Creates plans that this skill executes
- **`systematic-debugging`** — Use when OpenClaude encounters a bug it can't solve — follow root-cause before fix
