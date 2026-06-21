---
name: opencode-delegate
description: Assesses coding requirements to determine the optimal delegation strategy to the OpenCode sub-agent (DeepSeek 4 Pro). Use this before implementation begins to rate the task as Full OC, Partial OC, or No OC, ensuring optimal distribution of labor between the primary orchestrator and the coding specialist.
---

# OpenCode: Coding Delegation Assessment

## Overview

The OpenCode agent (running DeepSeek 4 Pro) is a specialized coding sub-agent. The primary agent (you) acts as the orchestrator. Before implementation begins, you must explicitly assess what code needs to be written and decide how much of it should be delegated to the OpenCode sub-agent.

This skill is a **decision gate**. It does not write the implementation itself; it formulates the implementation strategy and hands off the appropriate pieces.

## When to Use

- Explicitly included in all bundles right before implementation skills fire.
- When you are about to write a significant amount of code.
- When transitioning from planning/architecture to execution.

## The Process

### Step 1: Analyze the Pending Implementation

Review the spec, the plan, and the context gathered so far. Identify exactly what needs to be written:
1. Are we building scaffolding/boilerplate?
2. Are we implementing complex algorithmic logic?
3. Are we writing tests?
4. Are we making architectural decisions or just following them?

### Step 2: Rate the Task

Determine the OpenCode delegation rating based on the analysis:

- **Full OC (Code Required Rating: 100%)**
  - **Criteria**: Pure implementation. The architecture is decided, the plan is clear, and the task is generating boilerplate, tests, CRUD operations, or standard migrations.
  - **Action**: Delegate the entire coding task to OpenCode. You act purely as a reviewer.
  
- **Partial OC (Code Required Rating: 50%)**
  - **Criteria**: Mixed task. Requires both architectural decisions/routing and implementation.
  - **Action**: You handle the design, setup, and routing. You delegate the heavy lifting (the actual logic blocks) to OpenCode, then integrate its output.
  
- **No OC (Code Required Rating: 0%)**
  - **Criteria**: No new code is being generated. The task is planning, investigation, debugging analysis, documentation, or trivial 1-2 line fixes.
  - **Action**: You handle the task entirely. Do not wake up OpenCode.

### Step 3: Present and Get Approval

Present your rating and reasoning to the user:

```
OPENCODE ASSESSMENT
Rating: [Full OC | Partial OC | No OC]
Rationale: [Why this rating was chosen based on the task]

If Partial/Full OC:
Delegation Plan: [What exactly will be sent to OpenCode]

→ Do you approve this delegation strategy? (yes/no)
```

Do not proceed to implementation until the user approves the strategy.

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


Before marking this skill complete:
- [ ] The task was analyzed for coding requirements.
- [ ] A formal rating (Full, Partial, No OC) was selected.
- [ ] The rating and delegation plan were presented to the user.
- [ ] The user explicitly approved the strategy.
