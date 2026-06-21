# agent-skills

This is the agent-skills project — a collection of production-grade engineering skills for AI coding agents, governed by the **taskflow** meta-skill.

## Project Structure

```
skills/       → Core skills (SKILL.md per directory)
  taskflow/   → Meta-skill: primary workflow orchestrator
  state-isolation/ → Whiteboard Rule enforcement (branch isolation)
  repo-structure/  → Repository auditing and REPO_MAP.md generation
  unslop/     → Deterministic AI slop detection and eradication
agents/       → Reusable agent personas (code-reviewer, test-engineer, security-auditor, web-performance-auditor)
hooks/        → Session lifecycle hooks (injects taskflow on session start)
references/   → Supplementary checklists (testing, performance, security, accessibility)
docs/         → Setup guides for different tools
```

## Skills by Phase

**Define:** interview-me, idea-refine, spec-driven-development
**Plan:** planning-and-task-breakdown
**Prep:** state-isolation, repo-structure
**Build:** incremental-implementation, test-driven-development, context-engineering, source-driven-development, doubt-driven-development, frontend-ui-engineering, api-and-interface-design
**Verify:** browser-testing-with-devtools, debugging-and-error-recovery
**Review:** code-review-and-quality, unslop, code-simplification, security-and-hardening, performance-optimization
**Ship:** git-workflow-and-versioning, ci-cd-and-automation, deprecation-and-migration, documentation-and-adrs, observability-and-instrumentation, shipping-and-launch

## Conventions

- Every skill lives in `skills/<name>/SKILL.md`
- YAML frontmatter with `name` and `description` fields
- Description starts with what the skill does (third person), followed by trigger conditions ("Use when...")
- Every skill has: Overview, When to Use, Process, Common Rationalizations, Red Flags, Verification
- References are in `references/`, not inside skill directories
- Supporting files only created when content exceeds 100 lines
- The `taskflow` meta-skill is the primary entry point — it routes all intent to the correct skill
- The **Whiteboard Rule** is always enforced: `state-isolation` must run before any code modification
- The **Unslop Gate** is always enforced: `unslop` must score 0 before any task is marked complete

## Boundaries

- Always: Follow the skill-anatomy.md format for new skills
- Never: Add skills that are vague advice instead of actionable processes
- Never: Duplicate content between skills — reference other skills instead
- Never: Write code on production or staging without state-isolation
- Never: Mark a task complete with unslop score > 0
