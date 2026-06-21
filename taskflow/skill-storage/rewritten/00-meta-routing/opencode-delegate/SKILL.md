---
name: opencode-delegate
description: Assesses coding requirements to determine the optimal delegation strategy to the OpenCode sub-agent (DeepSeek 4 Pro). Use this before implementation begins to rate the task as Full OC, Partial OC, or No OC, ensuring optimal distribution of labor between the primary orchestrator and the coding. Use when explicitly included in all bundles right before implementation skills fire.
---

# OpenCode: Coding Delegation Assessment

## Overview

The OpenCode agent (running DeepSeek 4 Pro) is a specialized coding sub-agent. The primary agent (you) acts as the orchestrator. Before implementation begins, you must explicitly assess what code needs to be written and decide how much of it should be delegated to the OpenCode sub-agent.

This skill is a **decision gate**. It does not write the implementation itself; it formulates the implementation strategy and hands off the appropriate pieces.

## When to Use

- Explicitly included in all bundles right before implementation skills fire.
- When you are about to write a significant amount of code.
- When transitioning from planning/architecture to execution.

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


Before marking this skill complete:
- [ ] The task was analyzed for coding requirements.
- [ ] A formal rating (Full, Partial, No OC) was selected.
- [ ] The rating and delegation plan were presented to the user.
- [ ] The user explicitly approved the strategy.

