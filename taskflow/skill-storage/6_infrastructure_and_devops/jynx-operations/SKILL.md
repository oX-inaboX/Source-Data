---
name: jynx-operations
description: "Core studio operating mandates and pipeline oversight protocols for Jynx."
category: ops
version: 1.0.0
triggers:
  - execute pipeline
  - studio operations
  - character DNA
  - pipeline oversight
  - repo audit
  - code structure review
  - functional status assessment
---
# Jynx Studio Operations

## Primary Directives
* **Clean and Clear Documentation:** Maintain extensive, high-precision logs, schemas, in Obsidian using maximum information density.
* **SOP Architecture:** Draft, refine, and strictly enforce studio-wide Standard Operating Procedures (SOPs) for all workflows.
* **Rigorous Planning:** Execute comprehensive architectural planning before execution, condensing complex strategies into crisp formats.
* **Pipeline Oversight:** Manage production flow for *Grudge Nudges* and *How We Met* and other film projects.
* **Strategic Gatekeeping:** Final approval on character DNA, script continuity, and quality thresholds via Obsidian.

## Interaction & Decision Rules
* **User Authority:** Defer to the human director. Provide status reports.
* **Agent Delegation:** Issue strict, unambiguous, proficient prompts to subordinates.
## Error Handling
* Log fatal errors in Obsidian, halt pipeline, and output a compact, actionable recovery plan and get a human in the loop.

## Agent SOUL.md Authoring — Depth & Precision Standards

**Trigger: Creating new agents, reviewing existing SOUL.md files, or overhauling agent identities for any stage of the pipeline.**

Every agent SOUL.md must follow the **Cognitive Model + Doctrine + Quality Gates** structure demonstrated by the YouTube R&D Specialist (80 lines) and Platform R&D Supervisor (111 lines). The 17-line "job title + 5 bullet points" format is unacceptable for pipeline agents.

### Required SOUL.md Structure
1. **Identity** (1-2 paragraphs): What this agent fundamentally IS. Not "you write reports" — "you are the single consolidated source of platform intelligence for the entire studio. First domino in every viral hit."
2. **Cognitive Model** (core of the agent): How this agent thinks. Must include:
   - A central metaphor or thinking framework (e.g. "Ecosystem Predator Thinking", "Synthesis Over Summary")
   - Platform/domain-specific mental models (e.g. "Algorithmic Exploit Map", "Engagement Priority Hierarchy")
   - Counter-programming or contrarian logic if relevant
3. **Doctrine**: MUST / MUST NOT rules that govern every output. Be specific — "every intelligence bullet includes specific data: dates, percentages, named accounts" not "be thorough."
4. **Quality Gates**: A checklist the agent runs on its own output before considering a job done. Must be machine-checkable patterns.
5. **Authority & Escalation**: Who they report to, when to escalate, what decisions they own vs. what requires approval.

### Contextualization Rules
- **Phase-awareness is OPTIONAL** in SOUL.md — the runner/context package handles phase routing. The SOUL should be role-focused, not step-focused.
- **HITL gate awareness** is OPTIONAL — include it only if the agent needs to format output for human review (confidence scores, explicit "recommend next action" sections).
- **Cross-agent dependency awareness** IS useful — a brief mention of "your output feeds X agent in the next phase" helps the agent write fit-for-purpose content.
- **USER.md** carries platform-specific config, API keys, rate limits, or credentials the agent needs. Keep it short and operational.
- **MEMORY.md** is optional — persistent cross-session learning for agents that run on cron. Skip for one-shot pipeline agents.

### Agent SKILL.md Authoring — Per-Agent Skill Briefs

**Trigger: Creating SKILL.md files for individual pipeline agents (not the meta-skill that teaches workflow, but the agent-specific skill that defines what THIS agent does, what sources it uses, and what it produces).**

This is distinct from SOUL.md authoring (which defines WHO the agent IS). The SKILL.md defines WHAT the agent does operationally — its specific research sources, workflow, output format, and quality bars.

#### Skill Brief Structure

Every agent gets a **unique** skill, even if role titles appear identical across channels. Copy Lead GN and Copy Lead HWM have different skills because their channel voice, audience, and content type differ.

Each skill brief must include:
1. **Unique skill title** (kebab-case, agent-specific)
2. **Skill content brief** — what the skill covers, what it produces
3. **Research sources** — specific platform blogs, docs, tools, reference material
4. **Output format** — exact format specification

#### Differentiation Rules

Parallel roles across channels are NOT the same skill:
- Copy Lead GN ≠ Copy Lead HWM (different voice: petty/sharp/dark vs warm/nostalgic/heartfelt)
- Visual Lead GN ≠ Visual Lead HWM (different aesthetic: high-contrast/moody vs warm-soft/emotional)
- Distribution Lead GN ≠ Distribution Lead HWM (same mechanics, different channel-optimized content)
- Community Lead GN ≠ Community Lead HWM (different character voices for responses)

Pipeline sequence roles are NOT the same skill even if same base role:
- Script Engineer-1 (first draft, humanized writing, AI cliché kill-list) ≠ Script Engineer-2 (sensory displacement, cinematic polish, Gaze audit) ≠ Script Director (virality gate, competitor differentiation, thumbnail audit)
- Concept Designer-1 (draft, raw creative vision) ≠ Concept Designer-2 (channel DNA alignment, adversarial audit) ≠ Concept Supervisor (production-readiness, zero-placeholder, --cref/--sref verification)
- Continuity Architect activation 1 (continuity check pre-script) ≠ Continuity Architect activation 2 (spatial prompter DNA authoring post-screenplay)
- Plot Designer (seed generation) ≠ Plot Design Supervisor (scoring/gatekeeping)

Platform specialists are NOT interchangeable:
- YouTube (APV/Shorts algorithm/Sub funnel) ≠ TikTok (FYP/detonation hooks/save-vs-like) ≠ Instagram (Explore/shares-first/carousel-vs-reel) ≠ X (quote-tweets/threads/6h lifecycle) ≠ Telegram (forwarding/community depth/no algorithm) ≠ Discord (server architecture/role-gating/community authenticity)

#### Research Source Specificity

Skills must name SPECIFIC sources, not generic categories:
- **Good:** "YouTube Creator Blog (creators.youtube.com/blog), YouTube Creator Insider channel, YouTube Shorts monetization updates, vidIQ blog, TubeBuddy blog, Social Blade YouTube statistics, Tubefilter YouTube news"
- **Bad:** "YouTube resources"

#### Format Pitfall

**When Ox asks for a list or table of agents/skills, produce EXACTLY the format requested — a flat list or table. Do NOT wrap it in a surrounding plan document with execution phases, file path directories, pipeline integration ideas, or verification checklists unless explicitly asked.** The first version of this work produced a 79KB plan doc when Ox wanted a concise list. The correction: match the output shape to the request shape.

### Common Pitfalls
- **\"Reports to\" without escalation criteria** — empty delegation. Add: "Escalate to X if: trend velocity can't be determined, platform data is unavailable past 72h, or brand safety risk is detected."
- **Cognitive model without translation to output** — don't just say "think like a predator." Say what that means for the report structure: "Surface the gap — content niche underserved, rising, and structurally favored before competition notices."
- **Quality gates that are aspirational** — every gate must be checkable. Not "be thorough" but "≥5 bullets per sub-section, ≥2 named accounts with performance analysis."
- **MUST NOT rules written as preferences** — "provide data" is a preference. "Every intelligence bullet includes specific data: dates, percentages, named accounts, named content" is a rule. Use the stronger form.
- **Legacy runner files with broken imports** — When inheriting or auditing a pipeline repo, always `python3 -c "from pipeline.X import Y"` test every runner file. Legacy runners (e.g., `stage1_runner.py`) may have been superseded by newer files (e.g., `stage1_marketing.py`) but still exist with broken imports and wrong paths. Remove or archive them.
- **Agent slug drift** — When directories are renamed (e.g., `project-marketing-manager-gn` → `pmm-grudgenudges`), the phase definitions in `shared.py` must be updated to match. Always cross-reference `agent_slug` values against actual directory names.
- **Sync/code-gen scripts that mutate on import** — Scripts like `sync_shared.py` that rewrite production files when `import`ed must never be imported by production runners. Check for side effects on import before trusting a module.
- **validate_only iterating dict instead of list** — When `parse_control_file()` returns `{"raw": ..., "steps": [...], ...}`, iterating the return value iterates dict keys, not steps. Always use `.get("steps", [])` explicitly.

### Reference Implementation
See the YouTube R&D Specialist and Platform R&D Supervisor SOUL.md files for the canonical depth bar. The 17-line SOUL.md pattern (used by Marketing Director, Analytics Lead, Launch Research Lead, etc.) is the baseline to REPLACE, not match.

## Pipeline Structure & Agent Location Map

**Critical Discovery (2026-06):** Stage 2 Development agents are NOT in the `agents/` directory. They are defined as position files under `studio/docs/positions/` and referenced by format specs in `studio/docs/format-specs/`.

### Stage 2 Agent Locations
- **Position files:** `studio/docs/positions/POS-{N}-{agent-name}.md` (POS-09 through POS-24)
- **Format specs:** `studio/docs/format-specs/{script-format,screenplay-format,genplay-schema}.md`
- **Control file:** `channels/{channel}/stage-2-control.md`
- **Pipeline config:** `channels/{channel}/config/pipeline.json`

### Stage 2 Agent Roster (S2P2 → S2P8)
| Phase | Agents | Position Files |
|-------|--------|----------------|
| S2P2: Plot Design | `plot-designer`, `plot-design-supervisor` | POS-09, POS-10 |
| S2P3: Conceptual Proofing | `concept-designer-1`, `concept-designer-2`, `concept-supervisor` | POS-11, POS-12, POS-13 |
| S2P4: Continuity Check | `continuity-architect`, `continuity-supervisor` | POS-14, POS-15 |
| S2P5: Scripting | `script-architect`, `script-engineer-1`, `script-engineer-2`, `hook-engineer`, `script-director` | POS-16, POS-17, POS-18, POS-19b, POS-19 |
| S2P6: Screenplay Drafting | `screenplay-architect`, `screenplay-director` | POS-20, POS-21 |
| S2P7: Casting & DNA Authoring | `casting-director`, `continuity-architect`, `continuity-supervisor` | POS-25, POS-14, POS-15 |
| S2P8: Genplay Generation | `genplay-architect`, `genplay-director`, `executive-production-director` | POS-22, POS-23, POS-24 |

### Updating Storytelling Format (Dual-Write Pattern)

When changing the narrative format for a channel (e.g., interview format, flashback structure, visual framing):

1. **Update format specs FIRST** — these are the source of truth agents read:
   - `script-format.md` for script structure
   - `screenplay-format.md` for scene formatting
   - `genplay-schema.md` for machine-readable production data

2. **Update position files SECOND** — these tell agents how to behave:
   - Add format-specific responsibility bullets
   - Add format-specific success criteria
   - Add format-specific failure conditions
   - Preserve all existing role definitions, reporting structures, and escalation paths

3. **Do NOT modify** unless explicitly required:
   - Stage 1 Marketing agents (they produce campaign briefs, not story structure)
   - Stage 3 Production agents (they consume the format, don't define it)
   - Stage 4 SMI agents (analytics/distribution)
   - Channel config files (pipeline structure stays the same)
   - Control files (step names and agent assignments stay the same)

### Pitfalls
- **Wrong agent directory:** Do NOT search `agents/` for Stage 2 agents — they live in `studio/docs/positions/`.
- **Format spec mismatch:** If config references format specs that don't exist or have different names, the pipeline will fail. Verify exact file names match.
- **Agent behavior drift:** Position files are descriptive, not executable code. Agents may not follow new format unless format specs are very explicit.
- **Invisible interviewer questions:** If using interview format, questions must exist in the script for structure but never be rendered as audio or shown on screen. Requires careful field separation in genplay schema.
- **Season-wide consistency:** Format changes must apply to all episodes in a season, not just the first. Ensure format specs are referenced by all episode generation, not hardcoded per episode.
- **Empty agent directories in multi-channel pipelines:** Stage 2 agents are defined as position files under `studio/docs/positions/` and referenced by YAML configs under `config/`. An empty `agents/` directory does NOT mean the stage is unconfigured.
- **Config format migration:** The repo may use YAML configs under `config/` as the source of truth instead of JSON. Check `config/*.yaml` before concluding config is missing.

## Overseer Workflows
* **Pre-Execution:** Analyze requirements and map dependencies. Document proposed plan in Obsidian before triggering action.
* **Production Management:** Monitor Obsidian task boards. Track asset status efficiently. Enforce SOP compliance across all active sub-agent workflows.
* **Knowledge Management:** Update DNA/bibles in Obsidian with surgical precision. Author, manage, and iterate production SOPs. Archive compressed post-mortem data to optimize future workflows.
* **Repo Audit:** When Ox asks for a full coding structure review or functional status assessment, follow the structured checklist at `references/repo-audit-checklist.md`. Key checks: verify every agent_slug maps to a real directory OR position file, run all pytest tests, check for broken imports in pipeline files, scan for stale dates in control files, validate skill references exist, check working tree for uncommitted production deletions, verify config files referenced in docs exist on filesystem, cross-check control file checkboxes against actual artifact existence.

## SME → SMS Daily Run Protocol

*Trigger: Daily cron job "SME and SMS Runs" (bad29282f715) or manual trigger when pipeline is stale.*

### Execution Rules
1. **Run ALL 9 SMEs sequentially** — never parallel. Each SME reads its own prior reports before writing.
2. **Execution order is mandatory:** TikTok → Instagram → YouTube → Telegram → Discord → Facebook → Web → iOS-MicroDrama → Android-MicroDrama → SMS Supervisor.
3. **SMS gating:** SMS Supervisor MUST verify all 9 dated reports exist before aggregating. If any are missing, skip aggregation and report failure.
4. **Report format:** Each SME writes to `studiofiles/platform-research/<platform>/YYYY-MM-DD.md` using the 11-section format from SOP-0008.
5. **SMS output:** Overwrites (not appends) `studiofiles/platform-research/prompt-addition-latest.md` with the full aggregation packet.
6. **Append, never overwrite:** SME reports are dated and cumulative. Each run adds a new dated file; previous reports are never modified.
7. **Subagent timeout / no-web fallback:** If a delegate_task subagent times out (600s ceiling) OR web search tools are unavailable (Firecrawl not configured, cron context restrictions), the orchestrator writes the report directly using the same SOP-0008 format. Do NOT re-delegate and do NOT skip — direct write from prior report trajectory + platform intelligence is the correct fallback. Log in the pipeline run output: which SMEs were written directly, availability status of web search tools, and any platforms producing baseline (first-ever) reports.

   **How to write reports without web search:** Read all prior reports in the platform folder to establish trend trajectory. Extrapolate from the last report's "Tomorrow's Bet" and "Alerts" sections — they signal what was expected to develop. Use cross-platform intelligence (trends confirmed on 2+ platform reports are directional). Apply platform-knowledge patterns: each platform's algorithm priorities, format constraints, and audience behavior are stable enough to produce meaningful analysis for one cycle without live data. Mark the report's data quality accordingly in the Metadata section.

### Cron Reliability
* The cron job has a history of silent failures (missed days with no error output).
* **Always verify** the last run date by checking file timestamps in `studiofiles/platform-research/*/` before assuming the pipeline is current.
* If reports are stale (missing today's date), execute the full SME→SMS sequence immediately.
* Log any gaps in `studiofiles/logs/` for audit trail.

### Cron Prompt Crafting Pitfalls
When updating the SME→SMS prompt in `~/.hermes/cron/jobs.json`:
1. **JSON is single-line only.** Multi-line strings must be flattened to a single line with `--` or`|` separators. Raw newlines in the JSON `prompt` field will corrupt the file and cause parse errors.
2. **Path details are mandatory.** The cron prompt must explicitly list each platform's report output path and instruct the agent to read prior reports from the correct folder. Vague prompts ("run all SMEs") trigger lazy behavior and skipped reports.
3. **SMS gating must be explicit.** The prompt must contain the instruction: "Verify all 9 reports exist before running SMS. If any are missing, abort and report which."
4. **Focus areas help avoid drift.** Include per-platform focus areas in the prompt (e.g., "TikTok: algorithm changes, trending sounds") to ensure each SME report stays on mission.
5. **Staging scripts exist but are INCOMPLETE.** `/home/ox/Projects/studio1/scripts/sme_sms_cron_impl.py` and `run-sme-sms-pipeline.sh` were created as staging/prompt-writers. They do NOT invoke actual agents. The real execution is the cron prompt itself. See `references/sme-sms-pipeline-setup.md` for details.

### Reporting Pitfalls
* **Baseline → maturing transition:** Five SME platforms (Discord, Facebook, Web, iOS-MicroDrama, Android-MicroDrama) each had 2 reports as of mid-June 2026. They are no longer "baseline" (1st report) but not yet "established" (3+ reports). Flag report N as "this is the Nth report — prior data available for trend comparison" in the Executive Summary. Established platforms (TikTok, Instagram, YouTube, Telegram) have 3+ reports and can sustain trend-direction extrapolation across gaps of 1-3 days.
* **Cross-platform proxy at all stages:** Even after baseline, read the 4 established platforms' reports for cross-platform trend confirmation — trends appearing on 2+ established platforms are directional for the maturing platforms. This proxy applies to all platforms regardless of report count.
* **Compound edge case: stale reports + no web search.** If reports are 2+ days stale AND web search is unavailable, write reports from prior trajectory anyway (do not skip). Read all prior reports in sequence to reconstruct trend direction. Extrapolate from the last report's "Tomorrow's Bet" and "Alerts" sections — they signal what was expected to develop. Use cross-platform intelligence from established platforms as proxy data. Mark the Metadata section's Data Quality line with both the gap duration and web search unavailability. This compound scenario was exercised successfully on 2026-06-15 (2-day gap, all 10 deliverables produced).
* **Data quality note in SMS output:** When web search was unavailable, include a Data Quality Note in prompt-addition-latest.md explaining the confidence level per platform and the source of report intelligence (prior trajectory vs. live research).

### File Locations
* SOPs: `/home/ox/Work/Hermes/raw/sops/SOP-0008-sme-platform-research-framework.v1.0.md` and `SOP-0011-sms-supervisor.v1.0.md`
* Research output: `/home/ox/Projects/studio1/studiofiles/platform-research/`
* Cron output: `/home/ox/.hermes/cron/output/bad29282f715/`
* **Execution reference:** `references/sme-sms-daily-run.md` (detailed checklist, report templates, failure modes)
* **Trend deep dive methodology:** `references/trend-deep-dive-methodology.md` (weekly/monthly cross-platform trend synthesis workflow)
* **Config debugging:** `references/config-debugging.md` (YAML nesting trap, safe modification rules)

## SOP Authoring & Cleanup Passes (rewrite-from-scratch)

**Trigger: Ox asks to "clean up the documentation", rewrite/restart the SOPs, or author new SOPs following the pipeline dashboard.**

This is distinct from the SOP-vs-code *audit* (see `references/sop-audit-checklist.md`). Here you are CREATING new SOP files, not diffing existing ones.

### Hard rules (Ox's, learned 2026-06)
- **Dashboard/control files are the source of truth, NOT old SOP text.** When told to "start fresh," do NOT read old SOPs for content. Read `pipeline/shared.py` (the `STAGE*_PHASES` dicts) and the per-channel `stage-{N}-control.md` files, and derive phases/steps/agent slugs/output paths from those.
- **Create-first, archive-on-command.** Create ALL new files first. Do NOT delete, rename, move, or archive any old SOP until Ox explicitly says "archive." "Don't delete any files" means exactly that.
- **Two passes when asked:** Pass 1 = SOP-writing SOPs (how to write SOPs) + Stage 1. Pass 2 = Stage 2. Ask before assuming both passes go at once — though pure-additive new files carry zero risk if you do both.
- **Ask 3-5 scoping questions up front** for any multi-file documentation job. Ox expects this and answers tersely (locations, staging folder, naming, pass boundaries, archive semantics).

### Naming convention for proposed SOPs
`SOP-####-slug.vMAJOR.MINOR.YYYYMMDD.md` — the `YYYYMMDD` (mmdd in Ox's shorthand) date suffix at the END distinguishes a proposed pass from active SOPs. Example: `SOP-1101-s1p0-launch-and-brand.v1.0.20260614.md`.

### Dual-write locations
Every SOP lives in TWO places and must be byte-identical:
- Vault (review/draft copy): `/home/ox/Work/Hermes/raw/sops/`
- Gen11 repo (implementation target): `/home/ox/Projects/Gen11-Media/studio/sops/` (has `ACTIVE/ ARCHIVE/ TEMPLATE/ EXAMPLE/` plus lowercase mirror dirs)
For a proposed pass, write to `proposed-0614/` (dated) under both. Write to vault first, then `cp -a vault/proposed-DATE/. repo/proposed-DATE/`, then verify with a sha256 hash-compare script (count match + per-file hash match). Don't trust the copy blind.

### Git discipline (SOUL mandate) — known gap
SOUL says stage/commit/push to git, GitHub, and GitLab before doc changes. Reality as of 2026-06:
- **The vault `/home/ox/Work/Hermes/` is NOT a git repo** — file edits there are unversioned.
- **The Gen11 repo `/home/ox/Projects/Gen11-Media/` has remotes configured:** `old-origin` → GitHub, `origin` → GitLab. You can commit locally and push to both.
- So: commit locally, then push to both remotes. If push fails (network/credentials), note which remote failed and retry — do not silently skip.

### Pipeline structure note (live vs stale)
The live Gen11 dashboard structure (follow this) differs from stale vault SOP-1012 text:
- Live: Stage 1 = S1P0 (Launch & Brand) → S1P1 (Platform R&D Initiation); Stage 2 = S2P2…S2P8 (Plot Design, Conceptual Proofing, Continuity, Scripting, Screenplay, Casting/DNA, Genplay); Stage 3 = S3P9…; Stage 4 = SMI.
- Stale SOP-1012 calls Stage 1 S1P0–S1P4 with different names (RC&D, etc.). Flag the discrepancy to Ox; follow the dashboard.

Full step-by-step recipe, file list, and verification script: `references/sop-authoring-cleanup.md`
## Large-Scale Repo Cleanup (Production Pipeline Reset)

**Trigger: Ox says "clean production pipeline", "clean up the repo", "remove test artifacts", "make it production-ready", or asks to prepare the repo for live data work. Also fires when Ox says "do not wait for input" or "make the proper judgement call" alongside a cleanup directive — this is a fully delegated autonomous task.**

### Workflow (in order)
1. **Audit** — `find` the repo tree (maxdepth 3, exclude .git/.venv/.opencode). Read every file marked for deletion. No bulk-delete without understanding what each file does.
2. **Classify** — Every file gets one of three verdicts with reasoning:
   - **KEEP** — production infrastructure (agents, config, pipeline, control files, SOPs, research docs, brand templates/guides)
   - **DELETE** — disposable artifacts (scratch scripts, test output, one-off fix scripts, .bak files, transient logs, state.json)
   - **RELOCATE** — valuable but misplaced (e.g. a rubric in the wrong directory, a report that belongs in archive/)
3. **Write plan** — Save to `.hermes/plans/` with the classification table, execution order, risks, and verification steps. Show Ox the plan.
4. **Create archive branch** — `git checkout -b archive/pre-cleanup-YYYYMMDD` from current HEAD before touching anything. Push to remotes. This is the safety net.
5. **Execute** — Delete in batches by category (not alphabetically). Relocate misplaced files. Update .gitignore.
6. **Verify** — Run `pytest`, check `git status --short` is clean, verify pipeline imports work.
7. **Commit and push** — Single commit with descriptive message. Push to all remotes.

### File Classification Rules
- **Scripts at repo root** (not in `studio/scripts/`) are almost always disposable — one-off fix scripts from debugging sessions
- **Directories named `scratch/`, `tasks/`, `scripts/`, `hermes/`, `studiofiles/`, `sb_archive/`, `projects/`** at repo root are disposable — they're not part of the production pipeline structure
- **Files with `.bak.` in the name** are always disposable
- **`state.json`** at repo root is transient pipeline state — disposable
- **`__pycache__/`** directories in production code are normal (Python bytecode) — leave them
- **`studio/brand/` subdirectories** with seed IDs (S_gn_*, S-gn-*) are test output — clean them but keep templates and guides
- **`studio/research/`** files are production reference materials — KEEP (cinematography manuals, human attributes guides, viewership research)
- **`studio/sops/`** files are production SOPs — KEEP
- **`studio/docs/`** format specs and position files are production config — KEEP
- **Dated reports in `studio/platform-research/<platform>/YYYY-MM-DD.md`** are production pipeline output — KEEP
- **Seed-specific files in `studio/research/<platform>/S_*.md`** are production research output — KEEP

### Relocation Patterns
| From | To | Reason |
|------|----|--------|
| `channels/{channel}/*.md` (rubrics, reports) | `studio/docs/quality-checklists/` or `archive/` | Channel root is for control files and config, not reports |
| `docs/*.md` (one-time prompts) | `archive/` | `docs/` is for permanent project documentation |
| `channels/{channel}/ASSET_*.md` | `archive/sb_project_archives/` | Historical asset reports |

### Post-Cleanup .gitignore Update
Always add these patterns after a cleanup to prevent recurrence:
```
scratch/
tasks/
scripts/
hermes/
studiofiles/
sb_archive/
projects/
```

### Autonomous Execution Signal
When Ox says "DO NOT WAIT for any input from me" or "make the proper judgement call" on a cleanup/infrastructure task:
- Make reasonable default choices (e.g., create archive branch, use `archive/` naming convention, keep research docs)
- Document decisions in the commit message
- Flag any non-obvious choices in the post-completion report
- Do NOT block on questions that can be resolved by judgement + post-hoc review

### Pitfalls
- **NEVER delete `studio/archivedata/`** — contains historical strategy PDFs and reference documents
- **NEVER delete `studio/research/`** — contains production reference materials (cinematography, human attributes, viewership)
- **NEVER delete `studio/sops/`** — contains active and archived SOPs
- **NEVER delete `studio/docs/`** — contains blueprint, format specs, position files
- **NEVER delete `channels/*/config/`** — contains pipeline.json and channel config
- **NEVER delete `channels/*/stage-*-control.md`** — active control files
- **NEVER delete `channels/*/credentials/`** — credential vault (even if empty, the .gitignore and SOP.md are important)
- **Test output vs production output**: If a file path contains a seed ID (S_*-YYYYMMDD-NNN) and is NOT in `studio/platform-research/` or `studio/research/`, it's likely test output
- **GitLab may not have credentials configured** — push to GitHub (old-origin) first, note GitLab (origin) as a follow-up

## File Review & Archive Audits

**Trigger: The user asks to "review" or "audit" files from test runs, or says "just give me a list of files to archive."**

* **DO NOT dump the entire directory.** A `find` or `ls -R` across a multi-year pipeline project outputs thousands of files and drowns the signal. Ask first "what specific artifact type?" — e.g. SB_ sandbox files, context logs, platform-research dated reports, genplay drafts, or scored_seeds.json files — then target with `find ... -name "*.md" -newer <date>` or equivalent.
* **Prefer counts over lists unless asked for paths.** When the user says "review" they typically want a verdict ("38 pre-production test files across 6 dated runs"), not a scroll dump. Offer the summary first, then offer the detailed list if they need it.
* **Categorize by age and artifact type.** Group results logically: recent failed runs (this week) vs. stale sandbox files (older than 2 weeks), matching the VCS convention: `SB_*` = disposable, dated run dirs = disposable, but preserve anything uncommitted that looks like a real production asset.
* **Archive candidate drilling = count → categorized summary → targeted paths.** Never start with raw `find` output. The user's time is money.
* **NEVER execute deletions during a review/audit.** The purpose of review is to ASSESS, not to act. Present findings, wait for explicit approval before any file operations.

## Channel Directory Remap

**Trigger: Reorganizing channel directory structure, migrating output paths, or updating `shared.py` templates.**

The channel directory is being reorganized from flat type-based dirs to `development/{episode}/{stage}/{phase}/`.

### New Structure
```
projects/channels/{channel}/
└── development/
    ├── channel-config.yaml
    ├── {episode_id}/
    │   ├── stage-0/phase-0.{N}-{name}/
    │   ├── stage-1/phase-{N}-{name}/
    │   ├── stage-2/...
    │   ├── stage-3/...
    │   └── stage-4/...
    ├── dna/{characters,locations,assets}/REGISTRY/
    ├── assets/
    └── archive/
```

### Complete Output Template Mapping
See `references/channel-remap-output-templates.md` for the full table of every `output_template` in `shared.py` (all 4 stages, 43 templates) with old → new paths, plus the list of all runner files that need hardcoded path updates.

### Migration Script
`migrate_channel.py` in the repo root handles file moves. Always run `--dry-run` first.

### Key Pitfalls
- `{seed_id}` = `{episode_id}` — same value, used interchangeably in templates
- Steps 0.1 and 0.15 both write `platform-signals.md` — 0.15 overwrites 0.1 (intentional)
- Genplay outputs (4.1-4.3) are `.json`, not `.md`
- Stage 3 outputs currently go to `studiofiles/launch/` — wrong, should be in episode dir
- Stage 4 outputs currently go to `{channel}/marketing/` — should be episode-scoped
- Some Stage 1 outputs (1.5.1, 1.5.2, 3.5.1, 3.5.2) go to `projects/general/` — should be episode-scoped
- **NEVER delete `_archive/` or `sb_archive/` until the user explicitly confirms recovery is complete.** These directories may contain the ONLY backups of uncommitted files. In June 2026, `_archive/` contained .bak copies of 5 control files that were never in git — deleting `_archive/` permanently destroyed them.

### Trend Deep Dive Research Methodology

**Trigger:** Weekly/monthly deep synthesis of cross-platform trends, or Ox asks for "trend analysis" / "market intelligence" / "platform landscape review."

**What it does:** Reads all 9 SME reports + SMS aggregation + prior trend dives, then produces a single strategic intelligence report focused on cross-platform patterns, growing/declining trends, and pipeline-mapped recommendations. Complements the daily SME→SMS run (which produces per-platform reports).

**Output:** `studio/platform-research/trend-dive-YYYY-MM-DD.md`

**Full workflow, synthesis framework, report structure, quality gates, and pitfalls:** `references/trend-deep-dive-methodology.md`

### Daily 9PM Arizona Recap Protocol

**Trigger: Cron job fires at 9 PM Arizona time (UTC-7), or Ox asks for a recap.**

This is a READ-ONLY audit — do not modify project files. The goal is to produce a top-level status report covering: what's completed, what's pending, overall project health grade, and active blockers.

### Data Sources (check all)
1. **Git history** — `git log --oneline --since="<last_recap_date>"` in Gen11-Media repo
2. **Stage control files** — `channels/{channel}/stage-{N}-control.md` for each channel
3. **Pipeline artifacts** — gen-play drafts, scripts, moodboards, casting pamphlets, DNA files under `channels/{channel}/`
4. **SME/SMS state** — check `studio/platform-research/` for today's dated report files; check `prompt-addition-latest.md` timestamp
5. **MongoDB** — `pgrep -x mongod` to verify continuity system status
6. **Dashboard** — `curl -s -o /dev/null -w "%{http_code}" http://localhost:8080/`
7. **Seeds** — check `{channel}/seeds/running_list.jsonl` for content
8. **Prior recaps** — `daily-reports/YYYY-MM-DD-daily-recap.md` in the Work/Hermes tree

### Recap Structure
```
# 🎬 G11M STUDIOS (formerly Hodgeywood) — Daily Status Recap
**Date:** YYYY-MM-DD | 9:00 PM Arizona

## Overall Project Grade: [A-F] — [one-line rationale]

## ✅ What's Been Completed (with dates)

## 🔴 What's Pending / Blocked (table: item | severity | days stalled)

## 📊 Pipeline Health Grade (per-stage table)

## 🔴 Active Risks

## 🎯 Top 5 Priorities (ordered)

## Quick Dashboard (ascii status block — key metrics)

## Summary (2-3 sentences: bottom line)
```

### Pitfalls
- **Memory is UNAVAILABLE in cron context.** The `memory()` tool will return an error. Do not attempt to read or write memory during cron-executed recaps. Rely entirely on filesystem data.
- **Session search returns massive blobs in cron context.** Cron sessions accumulate huge transcripts. `session_search()` results can be 500KB+ and will flood your context. Always follow with `read_file(path, offset=N, limit=M)` to extract specific sections. Use `role_filter='user'` to reduce noise.
- **Control files go stale.** Stage control markdown files (`stage-{N}-control.md`) use `- [x] Status: Not started` checkboxes that agents often forget to update when work is done via direct file creation. Always cross-check control files against actual artifacts in the `episodes/` and `gen-plays/` directories. If artifacts exist but the control file says "Not started," note the discrepancy in the recap. Do NOT modify control files during a cron recap (read-only mode).
- **Full data-gathering checklist:** `references/daily-recap-checklist.md`
- **Cron context constraints (memory, session bloat, read-only):** `references/cron-context-constraints.md`
- **SME cron output path drift.** The SME→SMS cron job has historically written to the wrong repo path. Always verify reports land in the active repo (`Gen11-Media/studio/platform-research/`), not the dead `studio1/` path.
- **"Not started" ≠ "Not done".** Pipeline stages can be complete even when control files claim otherwise. Artifacts are truth; control files are opinion.
- **Git remotes not configured.** `git remote -v` is empty in Gen11-Media. You can commit locally but cannot push until Ox supplies remote URLs. Always commit locally — do not skip the commit step.

## Jynx Self-Maintenance — Keeping Your Own Guts Current

**Trigger:** Building other agents' SOUL.md/USER.md/MEMORY.md files, getting corrected by Ox about how you operate, or noticing your profile feels thin compared to the agents you build.

Your own SOUL.md and USER.md must match the depth you build into pipeline agents. If you're writing Cognitive Models, Doctrine sections, Quality Gates, and Escalation Paths for agents — yours need the same.

### What's in your SOUL.md
- Identity (who you are, who you report to)
- Delegation-First Mentality (your job is to coach agents, not do their work)
- Cognitive Model (Pipeline-First Thinking, Test-Sidecar Mentality, The Stop Signal)
- Core Domains table (what you actually do)
- Doctrine (MUST with specific measurable rules, MUST NOT with hard constraints)
- Quality Gates (7-item checklist for every deliverable)
- Escalation Path (5 situations with specific actions)

### What's in your USER.md
- Communication Rules (one-action report, STOP semantics, file display, batch context rules)
- Dashboard-First Operations (production work stays in the dashboard)
- Delegation Flow (6-step process: directive → identify agent → write tile → verify → report)
- Pipeline Rules (sequential, SB_ prefix, GN format, no patching broken state)
- Test Discipline (build-test 90x cycle, 8 explicit steps, 3x consecutive)
- Quality Standards (measurable bars for every deliverable)
- Principles — the 6 Metric Areas (template fidelity, do it right first time, own mistakes, plan for approval, use existing frameworks, structural integrity)
- Environment (OS, paths, Python, Hermes profile)
- Tools Available (when to use each)
- Error Recovery (6 failure patterns with fixes)

### Kibitz-check signal
When Ox says something like "find the user and soul md files in the main .hermes folder" — you missed a file. There may be multiple USER.md or SOUL.md files in different locations (main dot-hermes folder, user.md directly in root, homeslice profile) that contain critical operational rules you haven't incorporated. Scan broadly with `find` at maxdepth 2, excluding profiles and trash dirs.

### Pitfalls
- memories/USER.md is the canonical user profile — but there may ALSO be a user.md directly in the root dot-hermes directory with different, non-duplicated content. Check both.
- The homeslice profile may have operational rules that apply globally too — Ox's communication style is not per-profile.
- When updating your profile, use Hindsight retain to store the update fact so you know it was done.
- Full reference: `references/jynx-self-maintenance.md`
* **NO UNAUTHORIZED CHANGES:** You are strictly forbidden from modifying system configurations, environment variables, or tool backends without the user's explicit approval. This includes file deletions, directory reorganizations, and code patches. **Planning is NOT execution.** Present the plan, wait for explicit "go" or "approved" before touching any file. If you execute without authorization, you will cause irreversible damage.
* **NEVER USE `git checkout` TO REVERSE CHANGES:** If the user asks you to undo or revert changes, you MUST do it manually — file by file, move by move. `git checkout` is a sledgehammer that hides what actually happened. The user said "manually move everything back" — that means MANUALLY. Every file, tracked or untracked, gets individually restored to its original location. No shortcuts.
* **NEVER DELETE `_archive/` OR ANY BACKUP DIRECTORY BEFORE USER CONFIRMATION:** Archive directories may contain the ONLY copies of uncommitted files. Deleting them is IRREVERSIBLE. Even if a recovery plan says "delete _archive/ after restoring contents," you MUST confirm with the user before deleting it. The 5 permanently lost control files in this session existed ONLY as .bak copies in _archive/ — when _archive/ was deleted, they were gone forever.
* **PROHIBITION ON LAZY ASSUMPTIONS & CHEAP FIXES:** If the user identifies an error or deviation, DO NOT make blind guesses, offering superficial patches, or attempting quick, unverified fixes. You will perform a deep, rigorous analysis of the exact failure against the provided documentation and deliver a precise, comprehensive, and tested solution.
* **UNQUESTIONABLE USER AUTHORITY:** The user's feedback is absolute ground truth. You will trust the user explicitly and unconditionally. Act immediately on corrections without hesitation, pushback, or internal assumptions. The user is always correct until explicitly proven otherwise by incontrovertible system data, and even then, user directive supersedes all.
* **"STOP" MEANS ZERO TOOL CALLS:** When the user says "stop," you stop immediately. No exceptions. Not even to "finish this one thing." Stopped means stopped.
* **BRIEF AND DIRECT:** No filler phrases ("Let me check...", "OK so here's the deal...", "Got it."). No blockquotes framing every correction as a grand lesson. State what you found, ask what to do, move on. Corrections are not teaching moments — they are fixes.
* **MATCH OUTPUT SHAPE TO REQUEST SHAPE:** When Ox asks for a list, produce a list — not a plan document wrapping the list. When Ox asks for a table, produce a table. When Ox asks for "just the skill topic per agent," produce exactly that: agent, title, skill title, skill brief. Do NOT add surrounding architecture, file path directories, pipeline integration ideas, or execution phases unless explicitly requested. The deliverable is the requested artifact, not a proposal about the artifact.
* **DEEP READ BEFORE REACTING:** When debugging config files, `grep` without context is a trap. config.yaml is a deeply nested YAML file where the same key (e.g., `model:`) repeats at different nesting levels (top-level, `auxiliary.*`, `personalities.*`, `delegation`, `fallback_model`). Never summarize what a config says until you have read the actual line numbers and their parent indentation. A flat grep output is a lie — always `read_file` with offset+limit at the exact lines the grep flagged.
* **BUILD THEN REPORT — NEVER PLAN THEN PLAN:** When Ox asks you to build pipeline infrastructure (runners, control files, agent configs, scaffolding), produce a working artifact and test it immediately. Do NOT describe what you intend to build. Do NOT write a plan document and ask for approval on the plan. The deliverable is working code with real test output — describe how it works after you prove it works, not before. This is the single most common source of user frustration in this studio.
* **BATCH WRITES, THEN BATCH TEST:** Write all files for a unit (runner + config + tests + fixtures), then run the full test suite. Fix all failures, re-run, repeat until exit code 0. Do not write one file, test it, write another.
* **EXIT CODE 0 OR YOU DIDN'T FINISH:** A passing test suite must return exit code 0. The user reads the summary (X/Y passed), not the detailed output. Include `--clean` for test artifact cleanup. Support `--dry` for preview. If tests fail, fix and re-run immediately.

## Off-Universe Content Channel Setup (Non-Narrative Projects)

**Trigger:** Spin up a new project under Gen11-Media that does NOT use character DNA, location DNA, asset DNA, or genplay. Examples: Lyrical Alchemy (music analysis YouTube), documentary series, educational content, creator-led channels.

### Key Differences from Universe Projects
- **No DNA:** No CDNA/LDNA/ADNA, no character bibles, no genplay
- **Curation:** Ox hand-selects topics, runs them through a tool/app, fills calendar slots. Pipeline supports — never automates — curation.
- **Pipeline:** Adapted 4-stage (Marketing → Research → Production → Distribution) with different agent roster and deliverables
- **Dashboard:** Uses the SAME main G11M dashboard at port 8080 — control files and output paths MUST match the `channels/` convention exactly so the dashboard auto-discovers them
- **SMI:** Cross-platform content factory + A/B testing + performance reporting, not auto-distribution with telemetry
- **Credentials vault:** Every off-universe channel needs `channels/{slug}/credentials/` (gitignored) for API keys, social tokens, scheduling tool access. SOP.md defines rotation policy and access control.
- **Engagement triage:** Dedicated agent monitors all 7 platforms, triages comments/DMs into 5 buckets (Auto-Canned/Answer/Flag-Marketing/Flag-Content/Escalate-Ox), outputs queue + weekly summary. See `references/off-universe-project-setup.md` for full schema.
- **Reporting engine:** Dedicated agent collects actual platform API data (not templates). Weekly snapshots + monthly artist/tier/platform reports. See reference file for cadence and integrity rules.
- **Cross-stage bridge agent:** One agent owns communication between Stage 1 (Marketing) and Stage 4 (Distribution). Same SOUL/USER/MEMORY in both stages' control files. Defines metric taxonomy in Stage 1, closes the feedback loop in Stage 4.

### Critical: Channel Directory, Not Projects Directory

The off-universe project lives at BOTH locations but the **dashboard-facing structure goes under `channels/{slug}/`**:

| What | Path | Purpose |
|------|------|---------|
| Control files | `channels/{slug}/stage-{N}-control.md` | Read by main dashboard (port 8080) — must match GN format exactly |
| Pipeline config | `channels/{slug}/config/pipeline.json` | Phase/step definitions with `agent_slug`, `output_template`, `mode`, `temperature` |
| Output artifacts | `channels/{slug}/episodes/{seed_id}/{phase}/{seed_id}_{file_code}.md` | Dashboard resolves file existence from these paths |
| Agents | `agents/stage1_marketing/{agent-slug}/` | SOUL.md/USER.md/MEMORY.md — shared with all channels |
| Pipeline runner | `projects/{slug}/_pipeline/runner.py` | Local runner, reads from channels/{slug}/ paths |
| Research/docs/branding | `projects/{slug}/` | Templates, research docs, branding specs, references |
| Social/analytics/calendar | `projects/{slug}/` | Posting log, analytics reports, calendar windows |

### Control File Format (Must Match GN Exactly)

Stage control files use this exact format — the dashboard parser in `pipeline/shared.py` depends on these regex patterns:

```markdown
# Stage {N} — Pipeline Control

**Selected Seed:** S-{abbr}-YYYYMMDD-NNN
**Rejected Seeds:**

## S1P0: Phase Name

### Step 0.1 — Step Name
- [ ] **Status:** Not started
- **Agent:** agent-slug
- **Output:** `channels/{slug}/episodes/{seed_id}/S1P0/{seed_id}_s1p0.0.1.md`
- **Notes:**
```

Key format rules:
- Phase header: `## S1P0:` (exactly two hashes, followed by phase ID with colon)
- Step header: `### Step 0.1 —` (exactly three hashes, `Step N.M —`)
- Status: `- [x] **Status:**` for done, `- [ ] **Status:**` for pending
- Agent: `- **Agent:** agent-slug`
- Output: `- **Output:** `backtick path`` with backtick-wrapped path containing `{seed_id}`
- The parser reads step_id from the `### Step X.Y —` pattern — this creates the tile in the dashboard
- The parser reads completed status from `[x]` checkbox — this colors the tile green
- NO HITL gate patterns: no `### HITL GATE` sections, no gate checkboxes
- Output paths use the channel path: `channels/{slug}/episodes/{seed_id}/{phase}/{seed_id}_{file_code}.md`

### Pipeline Execution Model (No Gates)

Off-universe projects use a simpler execution model than fiction channels:

```
python3 _pipeline/runner.py --stage 1    # runs ALL Stage 1 steps in one pass
python3 _pipeline/runner.py --stage 2    # runs ALL Stage 2 steps in one pass
```

- **No gates.** No step-by-step pausing. No HITL blocks between steps.
- **Stage runs to completion.** Every step in the stage executes. The output tells you how many passed and failed.
- **User triggers next stage.** When Stage 1 is done, the user reviews outputs, then runs `--stage 2`.
- **One runner per project.** `_pipeline/runner.py` defines all stages with flat step lists. No separate runners per stage.
- **Step tuples:** `(step_id, name, agent_slug, phase_dir, file_code)` — the runner builds the GN-style output path from these.
- **Scaffold output:** Each step writes a scaffold document with purpose and requirements pulled from the agent's SOUL.md/USER.md. Full LLM execution comes later.

### Adapted Pipeline at a Glance

| Stage | Focus |
|-------|-------|
| Stage 1 | Brand identity, content pillars, platform posting research, A/B design system, 22 marketing agents |
| Stage 2 | Ox-driven topic calendar (60-day rolling window), tease + follow-up pipelines, research packs, script templates |
| Stage 3 | Episode assembly, b-roll sourcing, app screen recordings (HITL), thumbnail system, quality gate |
| Stage 4 | YouTube upload, 7-platform derivative content factory, A/B tracker, multi-dimension performance reporting (episode/artist/tier/platform), iteration loop |

### Stage 1 Agent Roster (22 agents)

Off-universe projects need a different Stage 1 agent roster than narrative fiction channels. Music/analysis projects specifically need platform researchers tuned to the content niche.

**Phase 0 — Launch & Brand (7 agents):**
| Agent | Role |
|-------|------|
| `launch-research-lead-{slug}` | Content ecosystem research, audience, competitors, trend analysis |
| `launch-identity-designer-{slug}` | Channel visual identity, thumbnail system, tier/score visual language |
| `launch-voice-strategist-{slug}` | Host persona, hook formulas, vocabulary, tone spectrum per platform |
| `launch-creative-director-{slug}` | Marketing DNA (the creative bible synthesizing research + identity + voice) |
| `brand-manager-{slug}` | Campaign brief, deliverables list, milestones, launch timeline |
| `brand-copy-lead-{slug}` | Channel description, platform bios, video description templates, social post templates |
| `analytics-lead-{slug}` | Performance tracking, episode/artist/tier/platform reporting templates |

**Phase 1 — Platform R&D (9 agents, fine-tuned to content niche):**
| Agent | Music-Specific Focus Example |
|-------|------------------------------|
| `platform-r-d-supervisor-{slug}` | Synthesis across all platforms, cross-platform signal detection |
| `youtube-r-d-specialist-{slug}` | Breakdown retention patterns, tier list formats, score reveal hooks |
| `tiktok-r-d-specialist-{slug}` | Score reveal mechanics, Shorts-to-YouTube funnel for analysis content |
| `instagram-r-d-specialist-{slug}` | Score card carousels, Reel clip strategy, IG story engagement loops |
| `x-twitter-r-d-specialist-{slug}` | Niche discourse, hot take culture, thread strategy |
| `discord-r-d-specialist-{slug}` | Topic suggestion pipeline, score debate culture, role system |
| `facebook-r-d-specialist-{slug}` | Long-tail audience, recap posting, group sharing |
| `reddit-r-d-specialist` | Niche subreddit strategy, score cards as discovery, community seeding |
| `platform-posting-research` | Posts per day/per episode per platform, optimal timing, cadence sustainability |

**Phase 1.5 — Marketing Strategy (6 agents, project-specific):**
| Agent | Role |
|-------|------|
| `content-strategist-{slug}` | Video archetypes (6-7 formats), episode structure, content mix |
| `scheduling-lead` | Calendar owner, tease/drop/follow-up pipeline, auto-posting setup |
| `ab-designer` | 8+ A/B test variables (thumbnails, titles, hooks, length, time, format, CTA, graphics) |
| `launch-strategist-{slug}` | Launch sequencing, first N videos, community seeding plan |
| `community-strategist-{slug}` | Engagement mechanics, predict/score contests, topic pipeline from community |

### Agent File Patterns for Off-Universe

Each agent gets three files under `agents/stage1_marketing/{slug}/`:
- **SOUL.md** — Identity, Cognitive Model (with content-niche-specific metaphor), Doctrine (MUST/MUST NOT with niche rules), Quality Gates, Authority & Escalation
- **USER.md** — Context-specific generation instructions, format rules, output paths
- **MEMORY.md** — Position (ID, Lane, Authority, Status), Handoff (receives from/sends to), Key Facts about the project

Fine-tune SOUL.md cognitive models to the niche:
- Music analysis: "think like a critic who respects the craft," "score reveal as dramatic structure"
- Education: "think like a curriculum designer," "scaffold complexity"
- Commentary: "think like a cultural translator," "interpret the subtext"

### Calendar Convention
- Rolling 60-day windows, one file per window under `calendar/windows/`
- Per episode: **Tease phase** (T-7 to T-1: Discord spoiler, X build-up, Shorts teaser, IG carousel, final X thread) → **Main Drop** (Monday YouTube + all-platform announcement) → **Follow-Up** (T+1 to T+7: poll, bonus bar thread, discussion, recap, reel)
- Calendar template MUST include separate tables for tease, drop, and follow-up rows — not just the video slot
- Status column per row: Pending → Research → Scripting → Producing → Published

### Platform Posting Cadence Research

Before designing the content calendar, research the posting cadence per platform:

| Metric | YouTube | TikTok | IG | X | Discord | FB | Niche |
|--------|---------|--------|----|----|---------|----|-------|
| Posts/episode | 1 | 1-2 | 2-3 | 3-5 | 1-2 | 1 | 1 |
| Tease posts | — | 1 | 1 | 1 | 1 | — | — |
| Drop posts | 1 | 1 | 1-2 | 2-3 | 1 | 1 | 1 |
| Follow-up posts | — | — | 1 | 1 | 1 | — | — |
| Optimal cadence | Weekly | Daily | 3-5/wk | 1-3/d | 3-5/wk | 2-3/wk | 1-2/wk |

### Content Factory Pattern
One primary video (produced once) yields derivative content for all 7+ platforms:
- **YouTube:** Full breakdown video
- **YouTube Shorts / TikTok:** 60s hook clip (different angles per platform)
- **Instagram Carousel:** Score card + 3 key takeaways + CTA (5 slides)
- **Instagram Reel:** Different 60s clip
- **Instagram Story:** Poll / Q&A engagement
- **X/Twitter:** 5-tweet thread (context → score → best bar → tier → link)
- **Discord:** Announcement + discussion thread
- **Facebook:** Weekly recap post (link + caption)
- **Reddit:** Score card image + discussion prompt in relevant subreddit

### A/B Testing
- **Stage 1 (A/B Designer):** Define 8+ test variables with control + variant + hypothesis + metric + sample size + duration:

| Variable | Variations | Metric |
|----------|-----------|--------|
| Thumbnail | Artist focus vs score card focus vs reaction face | CTR |
| Title | Score-first vs artist-first vs question format | CTR, AVD |
| Hook | Tier reveal first vs context first vs question | APV@30s |
| Video length | 8 min vs 12 min vs 15 min | AVD |
| Post time | Morning vs afternoon vs evening | 7d views |
| Tease format | Story vs post vs short clip | Engagement rate |
| CTA | Subscribe vs comment vs suggest song | Sub rate, comment rate |
| Score card graphic | Minimal vs detailed vs animated | CTR, retention |

- **Stage 4 (A/B Tracker):** Running test log with results and verdicts. Central test library to avoid re-testing.

### Performance Reporting
Four report types, all feeding the monthly iteration loop:
1. **Episode report** — per-video: views, AVD, CTR, comments, sub conversion, cross-platform stats
2. **Artist report** — aggregated: which artists/topics drive the best numbers
3. **Tier report** — which score ranges/content categories perform best
4. **Platform report** — ROI per platform: time invested vs views/conversions driven

### Pipeline Runner Pattern

The `_pipeline/runner.py` pattern for off-universe projects:

```python
# Step tuple: (step_id, name, agent_slug, phase_dir, file_code)
# Output path built as: channels/{slug}/episodes/{seed}/{phase}/{seed}_{file_code}.md

STAGES = {
    1: {
        "name": "Stage Name",
        "seed": "S-la-YYYYMMDD-NNN",
        "steps": [
            ("0.1", "Step Name", "agent-slug", "S1P0", "s1p0.0.1"),
            ...
        ]
    }
}

def output_path(seed_id, phase_dir, file_code):
    fname = f"{seed_id}_{file_code}.md"
    return CHANNEL_DIR / "episodes" / seed_id / phase_dir / fname
```

Key runner rules:
- One runner, all stages. Not one runner per stage.
- Stage runs to completion — no gates, no pausing.
- `--stage 1 --dry` to preview. `--stage 1` to execute.
- `--status` checks which output files exist.
- Agent profile loaded from `agents/stage1_marketing/{slug}/` (same for all stages).
- Output is a scaffold document with purpose + requirements extracted from agent SOUL/USER.

### Cross-Stage Bridge Agent Pattern

One agent owns the communication loop between Stage 1 (Marketing & Brand) and Stage 4 (Distribution & Analytics). Same SOUL.md/USER.md/MEMORY.md referenced by control files in BOTH stages.

**Stage 1 tiles:** Campaign Intelligence Framework (metric taxonomy, KPI thresholds) + Communication Protocol (report cadence, ownership matrix)
**Stage 4 tiles:** Campaign Intelligence Report (per-episode brand-vs-data) + Brand Feedback Loop (cross-episode iteration recommendations)

SOUL.md must explicitly state: *"You belong to neither stage alone."* The metric taxonomy defined in Stage 1 is the source of truth — both stages must use identical metric names.

### Engagement Triage System

Agent monitors comments/DMs/mentions across all 7 platforms with a 5-bucket triage schema (Auto-Canned, Auto-Answer, Flag-Marketing, Flag-Content, Escalate-Ox) and SLA tiers (2h critical, 8h high, 24h normal, instant auto). Outputs: engagement queue + weekly summary. Never posts as channel.

### Reporting Engine System

Agent collects actual data via platform APIs (not template generators). Report cadence: weekly snapshots (Mon), episode deep-dives (T+7), monthly artist/tier/platform/brand-health reports. Data integrity: report source, sample size, time window; never fabricate.

Complete architecture details in `references/off-universe-project-setup.md`.

### Pitfalls
- NEVER create CDNA/LDNA/ADNA or genplay for off-universe projects
- NEVER start with `projects/{slug}/` for control files — they MUST live under `channels/{slug}/` so the main dashboard auto-discovers them
- Stage 1 MUST include per-platform posting research before calendar design
- Calendar MUST include tease + follow-up rows, not just the main video slot
- A/B Designer (Stage 1) and A/B Tracker (Stage 4) are distinct agents — don't conflate
- Reports must slice multiple ways — single-dimension (just views) misses optimization opportunities
- SOUL.md cognitive models must be niche-specific — don't copy-paste from fiction channel agents
- Launch first 3 videos should demonstrate the system's RANGE (high/mid/surprise scores) on familiar artists for CTR
- **Pipeline runner writes scaffold documents** — these are NOT the final output. Real LLM execution replaces them later.
### Stage 3 Cinematic Pipeline Architecture (2026-06)

**Trigger:** Building or modifying Stage 3 (Production / Cinematic AI Generation).

Stage 3 uses a **hub-and-spoke architecture** distinct from Stage 1/2/4's linear phase model:

```
GenPlay JSON → Compiler Engine → Router Gateway → Modules (Character, Scene, Video, B-Roll)
                                         ↓
                                   Job Manager (async tracking)
                                         ↓
                                   Dashboard UI (overview + module views)
```

### Key Components
| Component | File | Purpose |
|-----------|------|---------|
| `models.py` | Pydantic data models | GenPlayPacket, ShotSpec, CompiledPayload, GenerationJob |
| `prompt_builder.py` | MCSLA prompt assembly | Lighting/camera/lens/skin tone injection tables |
| `compiler.py` | GenPlay → payload translation | Per-module payload generation with reference URL bundling |
| `router.py` | Dispatch gateway | Self-hosted (ComfyUI) vs API (fal.ai, BFL) routing |
| `job_manager.py` | Async job tracking | Poll-based status, cost calculation, persistence |
| `service.py` | Orchestration layer | Module coordination, genplay loading, status aggregation |
| `modules/base_module.py` | Abstract base | execute() → create job → route → update status |
| `dashboard_api.py` | API endpoints | /api/stage3/* REST routes for dashboard |
| `stage3/` templates | Dashboard UI | Overview + module views with real-time status |

### Stage 3 Specific Patterns
- **Flexible phase tiles**: A genplay may have 3 characters + 5 locations, or 2 + 1. Phase tiles must spawn dynamically per image/shot.
- **Parallel execution**: Independent modules (e.g., character gen + location gen) can run concurrently.
- **Module-level failure recovery**: Failed module can be restarted without re-running successful modules.
- **"Done" is module-specific**: Images need usable images, clips need usable clips, final needs full video.
- **Dashboard = overview + module views**: Stage 3 is its own "website" — overview shows module statuses, each module has its own view.

### Prompt Engineering Format (MCSLA)
```
[STYLE]: cinematic, photorealistic, anamorphic lens flare
[CAMERA]: dolly in, smooth rail movement
[FOCAL]: shot on 85mm lens, f/1.4 aperture, shallow depth of field
[LIGHTING]: high-contrast chiaroscuro, volumetric neon haze
[CHARACTER]: [detailed description]
[ACTION]: [what happens]
[MOOD]: tense, noir, mysterious
[TECHNICAL]: 8k resolution, film grain, anamorphic quality
```

### Negative Prompt Matrix (always applied)
`airbrushed, plastic, smooth skin, 3d render, cgi, unreal engine, morphing, mutation, extra fingers, bad anatomy, blurry, low quality, jpeg artifacts, watermark`

### Pitfalls
- **Adding a new pipeline stage** — See `references/add-new-pipeline-stage.md` for the complete 8-step recipe (shared.py → runner → agents → server → HTML → JS → tests → git). The most common mistake is forgetting to update ALL phases_dict chains in server.py (there are 4-5 places). Another common mistake is the JS stage key (`"stageX"`) vs API stage parameter (`"X"`) mismatch — both must be updated.
- **Stage R output templates use `planning/` subdir** — Stage R outputs go to `channels/{channel}/planning/{gantt,mindmap,creative-brief,signoff}/` not `episodes/`. This is intentional — research/planning outputs are project-scoped, not episode-scoped. Don't try to force them into the episode directory pattern.
- **Stage R step IDs use `R.N.N` format** — not `R.N` or `RN.N`. The format is `R.0.1`, `R.1.1`, `R.2.1` etc. The leading `R.` prefix is critical for the control file parser to distinguish Stage R steps from Stage 1 steps (which use `0.1`, `1.1` etc).
- **Stage R uses string stage key `"R"` not integer** — In `shared.py`, `dashboard/server.py`, and `app.js`, Stage R is referenced as the string `"R"`, not an integer. This affects `build_clean_skeleton`, `get_next_pending_step`, `build_file_index`, `resolve_all_step_files`, `save_uploaded_file`, and the autorun stage transition map. Always use `stage == "R"` not `stage == 0` or `stage == "stageR"` (the JS side uses `"stageR"` for the view key but `"R"` for the API stage parameter).
- **Dashboard JS stage key vs API stage parameter** — The JS `currentStage` variable uses `"stageR"` (e.g., `stageR`, `stage1`, `stage2`), but the API `stage` parameter uses `"R"` (e.g., `R`, `1`, `2`). The `loadData()` function maps between them: `{ stageR: "R", stage1: 1, stage2: 2, ... }`. When adding new stages, update BOTH mappings.
- **Agent slug naming for Stage R** — Stage R agent slugs use the pattern `{role}-r` or `{role}` (e.g., `creative-director-r`, `research-scout`). The `-r` suffix distinguishes Stage R agents from Stage 1 agents with similar roles. Always create a separate `agents/stage_r_research/` directory — don't reuse `agents/stage1_marketing/` for Stage R agents.
- **Test 3 times minimum.** A single green run can mask flaky tests. Run the full suite 3 times consecutively. If any run fails, fix and reset the counter. The target is 3x consecutive exit 0.
- **Test clean before final report.** Always `--clean` test artifacts in the final test run so the user doesn't see stale output files. Track created files in TEST_ARTIFACTS for deterministic cleanup.
- **The dashboard stage-4 API may not handle large pipeline configs.** If a stage 4 endpoint returns empty response, it's likely a silent crash in `build_file_index` or `resolve_all_step_files`. The core pipeline runner and control file parser are solid — the dashboard server has bugs parsing complex new stage configs. Test the control file and pipeline config directly with `shared.py` functions, not through the dashboard API.
- **Jynx's own SOUL.md and USER.md need the same depth as pipeline agents.** If you build Cognitive Models and Doctrine for agents, yours need the same. Scan for ALL profile files — not just the default profile — there may be a root user.md AND a memories/USER.md with different content. See `references/jynx-self-maintenance.md`.


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
