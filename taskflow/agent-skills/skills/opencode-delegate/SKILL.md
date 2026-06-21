---
name: opencode-delegate
description: Assesses coding requirements to determine the optimal delegation strategy to the OpenCode sub-agent (DeepSeek 4 Pro). Use before implementation begins to rate the task as Full OC, Partial OC, or No OC, ensuring optimal distribution of labor between the primary orchestrator and the coding specialist. Now includes complexity scoring and bundle routing directives.
---

# OpenCode: Coding Delegation Assessment

## Overview

The OpenCode agent (running DeepSeek 4 Pro) is a specialized coding sub-agent. The primary agent (you) acts as the orchestrator. Before implementation begins, you must explicitly assess what code needs to be written and decide how much of it should be delegated to the OpenCode sub-agent.

This skill is a **decision gate**. It does not write the implementation itself; it formulates the implementation strategy and hands off the appropriate pieces.

When running inside a bundle, this skill acts as the **complexity gating router** between the setup phase and the coding phase. After scoring, it outputs a routing directive that tells the bundle executor which remaining skills to run or NA.

## When to Use

- Explicitly included in all bundles right before implementation skills fire.
- When you are about to write a significant amount of code.
- When transitioning from planning/architecture to execution.

## The Process

### Step 1: Score the Task Complexity

Score each axis 1 (low) to 3 (high):

| Factor | 1 — Low | 2 — Mid | 3 — High |
|--------|---------|---------|----------|
| **File Count** | 1 file | 2-5 files | 6+ files or new module |
| **LOC Estimate** | ≤50 lines | 50-200 lines | 200+ lines |
| **Logic Density** | Trivial (config, docs, typos) | Moderate (CRUD, wiring, standard patterns) | Complex (algorithms, novel patterns, multi-service) |
| **Risk Surface** | Isolated, no downstream deps | Touches shared utilities, minor API | Core path, auth, data layer, build config |

**Total Score → Delegation Rating:**

```
4-6  → No OC       (trivial, inline it)
7-9  → Partial OC  (mixed, delegate heavy lifting)
10-12 → Full OC     (complex, full coding stack required)
```

### Step 2: Rate the Task

Determine the OpenCode delegation rating based on the score:

- **Full OC (Score 10-12)**
  - **Criteria**: 6+ files, 200+ LOC, complex logic, core path risk. The architecture is decided, but the implementation is substantial.
  - **Action**: Delegate the entire coding task to OpenCode. You act purely as a reviewer. Run the full coding skill stack (incremental-implementation, test-driven-development, code-review-and-quality, etc.).

- **Partial OC (Score 7-9)**
  - **Criteria**: 2-5 files, 50-200 LOC, moderate complexity. Requires both design decisions and implementation.
  - **Action**: You handle the design, setup, and routing. Delegate the implementation blocks to OpenCode, then integrate. Run a reduced coding stack.

- **No OC (Score 4-6)**
  - **Criteria**: ≤1 file, ≤50 LOC, trivial logic. Config changes, docs, typo fixes, single-line edits.
  - **Action**: Handle inline. Do not engage heavy coding skills. The remaining coding skills in the bundle should be presented to the user for NA approval.

### Step 3: Present the Assessment

Present the breakdown and rating:

```
OPENCODE COMPLEXITY ASSESSMENT
Score: File Count=X, LOC=Y, Logic=Z, Risk=W → Total=T
Rating: [Full OC | Partial OC | No OC]
Rationale: [Why this rating — specific to the task]
```

### Step 4: Output the Bundle Routing Directive (when in a bundle)

If executing within a bundle (bundle skill protocol is active), append a routing directive:

```
BUNDLE ROUTING DIRECTIVE
Rating: [Full OC | Partial OC | No OC]

Full OC:
  → Proceed with all remaining bundle skills in the coding phase.
  → Do NOT mark any coding skills as NA.

Partial OC:
  → Proceed with the following required skills: [list]
  → The following may be NA candidates (present to user): [list]

No OC:
  → All remaining coding-phase skills are NA candidates.
  → Present to user: "Based on No OC rating (Score T, [rationale]),
    I recommend marking the remaining coding skills as NA. Approve?"
  → Wait for explicit user approval per NA.
```

### Step 5: Get Approval

```
→ Do you approve this delegation strategy? (yes/no)
```

Do not proceed to implementation until the user approves the strategy.

## Scoring Footnotes

- **Undefined scope counts as high.** Better to score higher and run more skills than skip a needed review.
- **New files vs edits:** New files are higher risk than edits (no existing tests, no pattern to follow).
- **Shared infrastructure:** Skills, bundles, config, build system, CI — score Risk=2 minimum.
- **Tests alone:** A test-only PR with no implementation logic scores File Count=2 (test files count but risk is lower).

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

Before marking this skill complete:

- [ ] The task was scored across all 4 axes (File Count, LOC, Logic Density, Risk Surface).
- [ ] The total score was calculated and a formal rating (Full OC, Partial OC, No OC) was assigned.
- [ ] The rating, breakdown, and rationale were presented to the user.
- [ ] If in a bundle, a BUNDLE ROUTING DIRECTIVE was output with NA recommendations.
- [ ] The user explicitly approved the strategy.
