---
name: subagent-driven-development
description: Execute plans via delegate_task subagents (2-stage review). Use when you have an implementation plan (from writing-plans skill or user requirements).
---

# Subagent-Driven Development

## Overview

Execute implementation plans by dispatching fresh subagents per task with systematic two-stage review.

**Core principle:** Fresh subagent per task + two-stage review (spec then quality) = high quality, fast iteration.

## When to Use

Use this skill when:
- You have an implementation plan (from writing-plans skill or user requirements)
- Tasks are mostly independent
- Quality and spec compliance are important
- You want automated review between tasks

**vs. manual execution:**
- Fresh context per task (no confusion from accumulated state)
- Automated review process catches issues early
- Consistent quality checks across all tasks
- Subagents can ask questions before starting work

## Task Granularity

**Each task = 2-5 minutes of focused work.**

**Too big:**
- "Implement user authentication system"

**Right size:**
- "Create User model with email and password fields"
- "Add password hashing function"
- "Create login endpoint"
- "Add JWT token generation"
- "Create registration endpoint"

## Red Flags — Never Do These

- **Delegate simple file operations** — `cp`, `mv`, `write_file`, `patch`, `unlink` should be done in the parent session. Subagents often time out or produce silent failures on basic file tasks (timeout after 600s on copy operations in this session). If the task is "copy file A to path B", do it yourself in 2 seconds — don't spend a minute dispatching and 10 minutes waiting.
- Start implementation without a plan
- Skip reviews (spec compliance OR code quality)
- Proceed with unfixed critical/important issues
- Dispatch multiple implementation subagents for tasks that touch the same files
- Make subagent read the plan file (provide full text in context instead)
- Skip scene-setting context (subagent needs to understand where the task fits)
- Ignore subagent questions (answer before letting them proceed)
- Accept "close enough" on spec compliance
- Skip review loops (reviewer found issues → implementer fixes → review again)
- Let implementer self-review replace actual review (both are needed)
- **Start code quality review before spec compliance is PASS** (wrong order)
- Move to next task while either review has open issues

## Efficiency Notes

**Why fresh subagent per task:**
- Prevents context pollution from accumulated state
- Each subagent gets clean, focused context
- No confusion from prior tasks' code or reasoning

**Why two-stage review:**
- Spec review catches under/over-building early
- Quality review ensures the implementation is well-built
- Catches issues before they compound across tasks

**Cost trade-off:**
- More subagent invocations (implementer + 2 reviewers per task)
- But catches issues early (cheaper than debugging compounded problems later)

## Example Workflow

```
[Read plan: docs/plans/auth-feature.md]
[Create todo list with 5 tasks]

--- Task 1: Create User model ---
[Dispatch implementer subagent]
  Implementer: "Should email be unique?"
  You: "Yes, email must be unique"
  Implementer: Implemented, 3/3 tests passing, committed.

[Dispatch spec reviewer]
  Spec reviewer: ✅ PASS — all requirements met

[Dispatch quality reviewer]
  Quality reviewer: ✅ APPROVED — clean code, good tests

[Mark Task 1 complete]

--- Task 2: Password hashing ---
[Dispatch implementer subagent]
  Implementer: No questions, implemented, 5/5 tests passing.

[Dispatch spec reviewer]
  Spec reviewer: ❌ Missing: password strength validation (spec says "min 8 chars")

[Implementer fixes]
  Implementer: Added validation, 7/7 tests passing.

[Dispatch spec reviewer again]
  Spec reviewer: ✅ PASS

[Dispatch quality reviewer]
  Quality reviewer: Important: Magic number 8, extract to constant
  Implementer: Extracted MIN_PASSWORD_LENGTH constant
  Quality reviewer: ✅ APPROVED

[Mark Task 2 complete]

... (continue for all tasks)

[After all tasks: dispatch final integration reviewer]
[Run full test suite: all passing]
[Done!]
```

## Remember

```
Fresh subagent per task
Two-stage review every time
Spec compliance FIRST
Code quality SECOND
Never skip reviews
Catch issues early
```

**Quality is not an accident. It's the result of systematic process.**

## Further reading (load when relevant)

When the orchestration involves significant context usage, long review loops, or complex validation checkpoints, load these references for the specific discipline:

- **`references/context-budget-discipline.md`** — Four-tier context degradation model (PEAK / GOOD / DEGRADING / POOR), read-depth rules that scale with context window size, and early warning signs of silent degradation. Load when a run will clearly consume significant context (multi-phase plans, many subagents, large artifacts).
- **`references/gates-taxonomy.md`** — The four canonical gate types (Pre-flight, Revision, Escalation, Abort) with behavior, recovery, and examples. Load when designing or reviewing any workflow that has validation checkpoints — use the vocabulary explicitly so each gate has defined entry, failure behavior, and resumption rules.

Both references adapted from gsd-build/get-shit-done (MIT © 2025 Lex Christopherson).

## Additional Reference: Sequential SME Pipeline

When the multi-agent workflow is a **sequential research pipeline** (not parallel implementation), use `references/sequential-sme-pipeline.md`. That pattern covers:
- One-directional agent chain (SME → SMS → Inception)
- Sequential execution for resource efficiency
- Append-only platform reports with history review
- Supervisor aggregation with overwrite semantics

## Trigger Conditions (Expanded)

This skill covers TWO distinct multi-agent patterns. Check which applies:

| Context | Pattern | See |
|---------|---------|-----|
| Implementation tasks (build features, write tests, refactor) | Parallel subagent dispatch with 2-stage review | Main skill body above |
| Research tasks across platforms/domains (platform SME reports, market research) | Sequential SME pipeline | `references/sequential-sme-pipeline.md` |

**Sequential SME trigger signals:** The workflow involves N specialized agents each reading their own historical reports, writing a new dated report, and exiting cleanly. A supervisor aggregator runs LAST only after all agents complete. Key phrase: "one after another" or "SME" (Subject Matter Expert) in the task description.

**Examples:**
- ✅ "Run TikTok, Instagram, and YouTube SMEs one after another, then aggregate"
- ✅ "Daily social media platform research — 9 platforms sequentially"
- ✅ "SME supervisors aggregate findings after all SMEs complete"
- ❌ "Implement feature X with parallel subagents and review" (→ main body above)

**This skill (subagent-driven-development)** governs parallel implementation subagents with two-stage review. The SME pipeline is a different pattern — both are multi-agent, but the delegation model and failure modes are different.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
