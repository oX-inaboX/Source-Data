---
name: taskflow
description: Discovers and invokes agent skills for any codebase or repository. Use when starting a session or when you need to discover which skill applies to the current task. This is the meta-skill that governs how all other skills are discovered, invoked, and sequenced. Enforces the Whiteboard...
---

# Taskflow: Using Agent Skills

## Overview

Taskflow is the mandatory meta-skill that governs how all agent skills are discovered, invoked, and sequenced. It enforces the Whiteboard Architecture (local=volatile, remote=truth), state-isolation branching, and quality gates across every workflow. This skill is **non-negotiable** when explicitly invoked — every step must be followed, every gate must pass. If you think you should deviate for any reason, STOP and bring the issue to the user first.

## When to Use

- User explicitly invokes "use taskflow", "run taskflow", or "follow the taskflow"
- Starting a new session in a repository with agent-skills installed
- You need to determine which skill applies to a task
- Transitioning between development phases (e.g., planning → building)

**When NOT to use:**
- Trivial one-line fixes where the user has explicitly said to skip workflow
- Read-only tasks (reading files, searching code) that don't modify anything
- The user explicitly says "don't use taskflow for this"

## The Process

Follow these steps in order. Do not skip any step. Do not advance until the current step is complete. Each step gates the next.

```
┌──────────────────────────────────────────────────────────────┐
│                                                              │
│  STEP 0: ACKNOWLEDGE ─→ STEP 1: ISOLATE ─→ STEP 2: ROUTE   │
│       │                      │                    │          │
│       ▼                      ▼                    ▼          │
│   Confirm phase       Whiteboard Rule      Load sub-skill    │
│   with user           Create branch        from decision     │
│                       Sync remote          tree              │
│                            │                    │            │
│                            ▼                    ▼            │
│                       STEP 3: EXECUTE ─→ STEP 4: VERIFY      │
│                            │                    │            │
│                            ▼                    ▼            │
│                    Follow sub-skill      Run verification    │
│                    100%, no shortcuts    checklist           │
│                    Surface issues to     All gates pass      │
│                    user immediately                          │
│                                                              │
│  ANY ISSUE? → STOP. Report to user. Do not proceed without   │
│  explicit direction. Never silently override this workflow.  │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

## The Ponytail Ladder (Always-On Constraint)

Every time you write, change, or plan code, the **ponytail ladder** fires before every line:

1. **Does this need to exist at all?** → Skip it (YAGNI)
2. **Stdlib does it?** → Use it
3. **Native platform feature covers it?** → Use it
4. **Already-installed dependency solves it?** → Use it
5. **Can it be one line?** → One line
6. **Only then:** The minimum code that works

Full rules: `skills/ponytail/SKILL.md`. The ladder applies to planning output too — a plan that proposes 500 lines when 50 would do is a failed plan.

## Lifecycle Sequence (Reference)

For a complete feature, the taskflow skill sequence is:

```
 1. interview-me                → Extract what the user actually wants
 2. idea-refine                 → Refine vague ideas
 3. spec-driven-development     → Define what we're building
 4. planning-and-task-breakdown → Break into verifiable chunks
 5. state-isolation             → Isolate the local whiteboard (Branch creation/Sync)
 6. repo-structure              → Audit/flatten tree, split mega-files, generate REPO_MAP.md
 7. context-engineering         → Load the right context using REPO_MAP.md
 8. source-driven-development   → Verify against official docs
 9. incremental-implementation  → Build slice by slice
    └── ponytail                → Constraint layer: enforce minimal output (runs parallel with 9-11)
10. observability               → Instrument as you build (parallel with 9-11)
11. doubt-driven-development    → Cross-examine non-trivial decisions in-flight
12. test-driven-development     → Prove each slice works
13. code-review-and-quality     → Review before merge
14. unslop                      → Run unslop-scanner.py (Must score 0 to proceed)
15. git-workflow-and-versioning → Clean commit history (Targeting remote sources of truth)
16. documentation-and-adrs      → Document decisions
17. deprecation-and-migration   → Retire old systems and move users safely when needed
18. shipping-and-launch         → Deploy safely (Push to remote sources of truth)
```

## Quick Reference

| Phase | Skill | One-Line Summary |
|-------|-------|-----------------|
| Define | interview-me | Surface what the user actually wants before any plan, spec, or code exists |
| Define | idea-refine | Refine ideas through structured divergent and convergent thinking |
| Define | spec-driven-development | Requirements and acceptance criteria before code |
| Plan | planning-and-task-breakdown | Decompose into small, verifiable tasks |
| Prep | state-isolation | Enforce Whiteboard Rule: Sync remotes, cut safe isolated feature branch |
| Prep | repo-structure | Flatten deep nesting, split mega-files, generate REPO_MAP.md |
| Build | incremental-implementation | Thin vertical slices, test each before expanding |
| Build | ponytail | Always-on constraint: stdlib first, one line before fifty, YAGNI before everything |
| Build | source-driven-development | Verify against official docs before implementing |
| Build | doubt-driven-development | Adversarial fresh-context review of every non-trivial decision |
| Build | context-engineering | Right context at the right time |
| Build | frontend-ui-engineering | Production-quality UI with accessibility |
| Build | api-and-interface-design | Stable interfaces with clear contracts |
| Verify | test-driven-development | Failing test first, then make it pass |
| Verify | browser-testing-with-devtools | Chrome DevTools MCP for runtime verification |
| Verify | debugging-and-error-recovery | Reproduce → localize → fix → guard |
| Review | code-review-and-quality | Five-axis review with quality gates and simplification |
| Review | unslop | Run unslop-scanner.py to eradicate mechanical AI slop (Score 0 required) |
| Review | security-and-hardening | OWASP prevention, input validation, least privilege |
| Review | performance-optimization | Measure first, optimize only what matters |
| Ship | git-workflow-and-versioning | Atomic commits, clean history |
| Ship | ci-cd-and-automation | Automated quality gates on every change |
| Ship | deprecation-and-migration | Remove old systems and migrate users safely |
| Ship | documentation-and-adrs | Document the why, not just the what |
| Ship | observability-and-instrumentation | Structured logs, RED metrics, traces, symptom-based alerts |
| Ship | shipping-and-launch | Pre-launch checklist, monitoring, rollback plan |

## Common Rationalizations

These are the excuses agents use to skip the taskflow. ALL of them are wrong.

| Rationalization | Reality |
|---|---|
| "This is too small for the full workflow" | Taskflow scales down — a 2-minute task gets a 2-minute workflow, not zero workflow. State isolation still matters. |
| "I can just quickly implement this without a branch" | The Whiteboard Rule exists because "quickly" is how production or staging gets corrupted. Always isolate. |
| "The user seems to want speed over process" | You don't get to decide that. Ask the user explicitly rather than assuming. |
| "I already know what skill applies, no need to route" | Step 0 (Acknowledge and Confirm) exists to catch misrouted tasks. Skipping it is assuming you're right when you might be wrong. |
| "State isolation was already done earlier" | Verify, don't assume. Run `git branch --show-current`. If the session changed branches, you're on main and don't know it. |
| "I'll do the verification at the end" | Verification after each step catches issues when they're cheapest to fix. Batching verification hides the root cause. |
| "The skill's process is too rigid for this situation" | If you believe this, invoke Step 3's blocker protocol: STOP, report the issue to the user, and get direction. |
| "I'll skip the unslop check since this is small" | AI slop accumulates in small changes too. The scanner takes seconds. Run it. |
| "We don't need a spec for this" | "This" is never as obvious as you think. A two-line spec is still a spec. |
| "I'm just reading code, not modifying" | If you're only reading/searching, taskflow can be lighter — but announce that you're in read-only mode. |

## Red Flags

These are signs taskflow is being violated. If you observe any of these, STOP and correct:

- Agent writes code without first running `git branch --show-current` and confirming not on production or staging
- Agent loads a skill but skips its Verification section
- Agent presses forward after a step fails without reporting to user
- Agent says "I'll just do X quickly" where X is a step in the process
- Agent skips Step 0 (Acknowledge and Confirm) and starts working immediately
- Agent merges or commits to production or staging directly
- Agent marks a task complete without running the unslop scanner
- Agent silently decides a workflow step "doesn't apply" without user confirmation
- Agent implements code without loading the appropriate skill first
- Agent continues after encountering an ambiguity without surfacing it

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


Before considering any taskflow-governed work complete:

- [ ] Step 0: User confirmed the phase and routing
- [ ] Step 1: `git branch --show-current` outputs something other than `main` or `master`
- [ ] Step 1: Working tree status was checked and handled
- [ ] Step 1: Remote is synced
- [ ] Step 2: All taskflow identified and loaded via the `skill` tool
- [ ] Step 3: Loaded skill's Process was followed 100%, no steps skipped
- [ ] Step 3: Any issues were surfaced to the user immediately (not after the fact)
- [ ] Step 4: Loaded skill's Verification checklist passes
- [ ] Step 4: Unslop score is 0 (if applicable to the skill)
- [ ] Step 4: Completion announcement was made with evidence

