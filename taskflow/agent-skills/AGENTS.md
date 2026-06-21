# AGENTS.md

This file provides guidance to AI coding agents (Claude Code, Cursor, Copilot, Antigravity, etc.) when working with code in this repository.

## Repository Overview

A collection of skills for AI coding agents, governed by the **taskflow** meta-skill. Skills are packaged instructions and scripts that extend agent capabilities with strict workflow enforcement.

## Primary Workflow: Taskflow

The `taskflow` meta-skill (`skills/taskflow/SKILL.md`) is the primary orchestrator. It replaces ad-hoc slash commands with a deterministic skill-routing system.

### Core Rules

- If a task matches a skill, you MUST invoke it
- Skills are located in `skills/<skill-name>/SKILL.md`
- Never implement directly if a skill applies
- Always follow the skill instructions exactly (do not partially apply them)
- The **Whiteboard Rule** is always active: local = volatile, remote = truth, never write to production or staging
- The **Ponytail Ladder** fires before every line of code you write, change, or plan: YAGNI → stdlib → native platform → installed dep → one line → minimum code. Full rules: `skills/ponytail/SKILL.md`.

### Intent → Skill Mapping

The agent must automatically map user intent to skills:

- Feature / new functionality → `spec-driven-development`, then `incremental-implementation`, `test-driven-development`
- Planning / breakdown → `planning-and-task-breakdown`
- Bug / failure / unexpected behavior → `debugging-and-error-recovery`
- Code review / Refactoring / simplification → `code-review-and-quality`
- API or interface design → `api-and-interface-design`
- UI work → `frontend-ui-engineering`
- Preparing to code → `state-isolation` (mandatory before any code writes)
- New/unfamiliar codebase → `repo-structure`
- Quality gate → `unslop` (score 0 required before task completion)

### Bundle Routing

When a task matches a recurring workflow pattern, route to a bundle instead of individual skills:

- Start of day / new session / orientation → `/bundle daily-kickoff`
- Building a new feature / implementing → `/bundle feature`
- Code review / cleanup / refactoring → `/bundle code-hygiene`
- Bug investigation / debugging / fixing → `/bundle debug-fix`

Bundles are defined in `bundles/<name>.yaml`. The bundle skill (`skills/bundle/SKILL.md`) governs execution via the triage→approve→execute protocol. See the bundle skill for the full selection matrix.

### Lifecycle Mapping

The agent must internally follow this lifecycle:

- DEFINE → `interview-me`, `idea-refine`, `spec-driven-development`
- PLAN → `planning-and-task-breakdown`
- PREP → `state-isolation`, `repo-structure`
- BUILD → `incremental-implementation` + `test-driven-development` + `ponytail` (always-on constraint)
- VERIFY → `debugging-and-error-recovery`
- REVIEW → `code-review-and-quality` + `unslop`
- SHIP → `shipping-and-launch`

### Execution Model

For every request:

1. Determine if any skill applies (even 1% chance)
2. Invoke the appropriate skill
3. Follow the skill workflow strictly
4. Only proceed to implementation after required steps (spec, plan, state-isolation) are complete

### Anti-Rationalization

The following thoughts are incorrect and must be ignored:

- "This is too small for a skill"
- "I can just quickly implement this"
- "I'll gather context first"
- "We don't need a branch for this"
- "The unslop check can wait"
- "I'll add the abstraction now so we don't have to later" (YAGNI — ponytail ladder rung 1)
- "A real project needs a proper architecture for this" (A 30-line file is the proper architecture)
- "I'll add a library for this" (Does the platform already do it? ponytail ladder rung 3)

## Orchestration: Personas, Skills, and the Taskflow

This repo has three composable layers:

- **Skills** (`skills/<name>/SKILL.md`) — workflows with steps and exit criteria. The *how*.
- **Personas** (`agents/<role>.md`) — roles with a perspective and an output format. The *who*.
- **Taskflow** (`skills/taskflow/SKILL.md`) — the meta-skill that routes intent to skills. The *when*.

Composition rule: **the user (or taskflow) is the orchestrator. Personas do not invoke other personas.** A persona may invoke skills.

The only multi-persona orchestration pattern endorsed is **parallel fan-out with a merge step** — used to run `code-reviewer`, `security-auditor`, and `test-engineer` concurrently and synthesize their reports.

See [docs/agents.md](docs/agents.md) for the decision matrix and [references/orchestration-patterns.md](references/orchestration-patterns.md) for the full pattern catalog.

## Creating a New Skill

See [docs/skill-anatomy.md](docs/skill-anatomy.md) for the full specification. Key requirements:

- Directory under `skills/` with kebab-case name
- `SKILL.md` with YAML frontmatter (`name` and `description` fields)
- Description starts with what the skill does, followed by "Use when" trigger conditions
- Standard sections: Overview, When to Use, Process, Common Rationalizations, Red Flags, Verification
