---
name: multi-agent-task-orchestrator
description: Route tasks to specialized AI agents with anti-duplication, quality gates, and 30-minute heartbeat monitoring
---

# Multi-Agent Task Orchestrator

## Overview

A production-tested pattern for coordinating multiple AI agents through a single orchestrator. Instead of letting agents work independently (and conflict), one orchestrator decomposes tasks, routes them to specialists, prevents duplicate work, and verifies results before marking anything done. Battle-tested across 10,000+ tasks over 6 months.

## When to Use This Skill

- Use when you have 3+ specialized agents that need to coordinate on complex tasks
- Use when agents are doing duplicate or conflicting work
- Use when you need audit trails showing who did what and when
- Use when agent output quality is inconsistent and needs verification gates

## Best Practices

- Always define NOT-blocks for every agent (what they must refuse to do)
- Use SQLite for the task registry (lightweight, no server needed)
- Set similarity threshold at 55% for anti-duplication (lower = too many false positives)
- Require evidence-based quality gates (not just agent claims)
- Log every delegation with: task ID, agent, scope, deadline, verification command

## Common Pitfalls

- **Problem:** Orchestrator starts doing work instead of delegating
  **Solution:** Add explicit NOT-blocks and role boundaries

- **Problem:** Two agents modify the same file simultaneously
  **Solution:** Task registry with file-level locking and queue system

- **Problem:** Agent claims "done" without actual changes
  **Solution:** Quality gate checks git diff before accepting completion

- **Problem:** Tasks pile up without progress
  **Solution:** 30-minute heartbeat catches stale assignments and reassigns

## Related Skills

- `@code-review` - For reviewing code changes after delegation
- `@test-driven-development` - For ensuring quality in agent output
- `@project-management` - For tracking multi-agent project progress

## Limitations

- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
