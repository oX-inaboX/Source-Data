# OpenCode Setup

Install the taskflow skill system into OpenCode for deterministic workflow enforcement without slash commands.

## Overview

OpenCode supports custom `/commands` but has no native plugin system or automatic skill routing. Taskflow achieves parity through:

- A strong system prompt (`AGENTS.md`) at the project root
- The built-in `skill` tool for skill invocation
- Intent-driven skill discovery from the `skills/` directory
- Three hard gates: state-isolation, repo-structure, unslop

This creates an **agent-driven workflow** where skills are selected and executed automatically based on natural language intent. No manual command invocation required.

---

## Installation

### 1. Link or copy skills into your project

**Option A: Symlink (recommended)**

```bash
cd /path/to/your/project

# Link the entire skills directory
ln -s /home/ox/Projects/Source-Data/taskflow/agent-skills/skills ./skills
echo 'skills' >> .gitignore

# Copy AGENTS.md (this one gets committed)
cp /home/ox/Projects/Source-Data/taskflow/agent-skills/AGENTS.md ./AGENTS.md
```

**Option B: OpenCode skills directory**

If OpenCode supports a `~/.opencode/skills/` or `.opencode/skills` directory:

```bash
ln -s /home/ox/Projects/Source-Data/taskflow/agent-skills/skills \
      .opencode/skills
```

### 2. Ensure these files are visible to OpenCode

| File | Location | Purpose |
|------|----------|---------|
| `AGENTS.md` | Project root | Lifecycle mapping, gates, anti-rationalization |
| `skills/taskflow/SKILL.md` | `skills/` dir | Meta-skill orchestrator |
| `skills/state-isolation/SKILL.md` | `skills/` dir | Whiteboard Rule |
| `skills/repo-structure/SKILL.md` | `skills/` dir | Repo auditing |
| `skills/unslop/SKILL.md` | `skills/` dir | Quality gate |

No additional configuration required.

---

## How It Works

### Intent → Skill Routing

OpenCode does not have slash commands like `/spec` or `/plan`. Instead, `AGENTS.md` instructs the agent to internally map every request:

| You say | Agent routes to |
|---------|----------------|
| "Build a feature" | `spec-driven-development` → `planning-and-task-breakdown` → `state-isolation` → `incremental-implementation` |
| "Fix this bug" | `state-isolation` → `debugging-and-error-recovery` → `test-driven-development` → `unslop` |
| "Review this code" | `code-review-and-quality` → `unslop` |
| "Design a system" | `spec-driven-development` |
| "This codebase is messy" | `repo-structure` |

### Lifecycle Mapping (Implicit Commands)

The development lifecycle is encoded in `AGENTS.md`:

```
DEFINE → interview-me, idea-refine, spec-driven-development
PLAN  → planning-and-task-breakdown
PREP  → state-isolation, repo-structure
BUILD → incremental-implementation + test-driven-development
VERIFY → debugging-and-error-recovery
REVIEW → code-review-and-quality + unslop + code-simplification
SHIP  → shipping-and-launch
```

### Skill Invocation

For every request, the agent:

1. Checks if any skill applies (even 1% chance)
2. Invokes the `skill` tool to read the SKILL.md
3. Follows the skill workflow strictly
4. Only proceeds to implementation after required steps are complete

---

## Gate Enforcement

OpenCode relies on model compliance for gate enforcement. Reinforce with these lines in `AGENTS.md` (already included):

```
### Anti-Rationalization

The following thoughts are incorrect and must be ignored:

- "This is too small for a skill"
- "I can just quickly implement this"
- "We don't need a branch for this"
- "The unslop check can wait"
```

### State Isolation

The agent must run git commands before any code modification:

```bash
git status                              # Check for dirty state
git checkout staging && git pull origin staging  # Sync truth
git checkout -b agent/<task-slug>        # Isolate
```

If terminal execution is unavailable in OpenCode, the agent outputs the commands and waits for you to paste the results.

### Unslop Gate

After any file is written:

```bash
python skills/unslop/scripts/unslop-scanner.py <filepath> --human
```

Score must be **0** before the task is marked complete.

---

## Usage Examples

### Feature Development

```
User: "Add authentication to this app"

Agent behavior:
1. Invokes spec-driven-development → produces SPEC.md
2. Invokes planning-and-task-breakdown → produces tasks/plan.md
3. Invokes state-isolation → cuts agent/add-auth branch
4. Invokes repo-structure → generates REPO_MAP.md (first time only)
5. Invokes incremental-implementation → builds slice by slice
6. Invokes test-driven-development → RED/GREEN per slice
7. Invokes code-review-and-quality → self-review
8. Invokes unslop → scanner must return 0
9. Commits and reports ready for merge
```

### Bug Fix

```
User: "This endpoint is returning 500 errors"

Agent behavior:
1. Invokes state-isolation → cuts agent/fix-500-errors branch
2. Invokes debugging-and-error-recovery → reproduce → localize → fix → guard
3. Invokes test-driven-development → prove-it test
4. Invokes unslop → verify clean
5. Commits
```

---

## Limitations

- No native slash commands — handled via intent mapping
- No plugin system — handled via `AGENTS.md` + skill directory structure
- Gate enforcement depends on model compliance (no hard runtime hooks)
- If the model skips a gate, tell it: *"You skipped state-isolation. Run it now."*

---

## Summary

OpenCode + taskflow = fully agent-driven engineering workflow via:

- `AGENTS.md` at project root (routing rules + gates)
- `skills/` directory (all skill SKILL.md files)
- Natural language intent mapping (no commands to memorize)
- Three hard gates enforced by agent compliance
