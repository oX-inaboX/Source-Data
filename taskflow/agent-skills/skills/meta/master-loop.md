---
name: master-loop
description: Meta-Skill for orchestrating the primary feature workflow. Defines the exact sequence of operations for the state machine.
---

# Master Loop (Primary Feature Workflow)

## Overview

This Meta-Skill controls the script-level master loop for the primary feature workflow. It defines the exact sequence of skills that must be loaded as the sole context for the agent during each phase.

## Process

### State 1: Planning
- **Load Node:** `01_rd_and_planning/spec-driven-development`
- **Input:** Raw user feature request.
- **Output:** Strict JSON Task List / Architecture Spec.
- **Gatecheck:** Parse output. If JSON spec is missing or malformed, loop the agent back with the error.
- **Advance:** On verification pass, drop current skill and move to Execution.

### State 2: Execution
- **Load Node:** `03_frontend_build/frontend-ui-engineering` OR `02_backend_build/incremental-implementation` (determined by spec).
- **Input:** JSON Task List.
- **Output:** Committed source code.
- **Gatecheck:** Must pass local compilation and baseline unit tests.
- **Advance:** On verification pass, drop current skill and move to Review.

### State 3: Review
- **Load Node:** `04_code_reviews/code-review-and-quality`
- **Input:** Committed source code.
- **Output:** Approval flag OR Refactor Instructions.
- **Gatecheck:** Must output success flag only after strict verification passes. If refactor is required, loop back to State 2 with instructions.
- **Advance:** On verification pass, drop current skill and move to Deployment.

### State 4: Deployment
- **Load Node:** `06_infrastructure_and_devops/ci-cd-and-automation`
- **Input:** Approved Code.
- **Output:** Deployed artifact or PR.
- **Gatecheck:** CI/CD pipeline success.
- **Advance:** Terminate loop.

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] All states executed sequentially without skipping.
- [ ] No state advanced without explicit gatecheck passage.
