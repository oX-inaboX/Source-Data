---
name: plan
description: "Plan mode: write markdown plan to .hermes/plans/, no exec."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [planning, plan-mode, implementation, workflow]
    related_skills: [writing-plans, subagent-driven-development]
---

# Plan Mode

Use this skill when the user wants a plan instead of execution.

## Core behavior

For this turn, you are planning only.

- Do not implement code.
- Do not edit project files except the plan markdown file.
- Do not run mutating terminal commands, commit, push, or perform external actions.
- You may inspect the repo or other context with read-only commands/tools when needed.
- Your deliverable is a markdown plan saved inside the active workspace under `.hermes/plans/`.

## Output requirements

Write a markdown plan that is concrete and actionable.

Include, when relevant:
- Goal
- Current context / assumptions
- Proposed approach
- Step-by-step plan
- Files likely to change
- Tests / validation
- Risks, tradeoffs, and open questions

If the task is code-related, include exact file paths, likely test targets, and verification steps.

## Save location

Save the plan with `write_file` under:
- `.hermes/plans/YYYY-MM-DD_HHMMSS-<slug>.md`

Treat that as relative to the active working directory / backend workspace. Hermes file tools are backend-aware, so using this relative path keeps the plan with the workspace on local, docker, ssh, modal, and daytona backends.

If the runtime provides a specific target path, use that exact path.
If not, create a sensible timestamped filename yourself under `.hermes/plans/`.

## Interaction style

- If the request is clear enough, write the plan directly.
- If no explicit instruction accompanies `/plan`, infer the task from the current conversation context.
- If it is genuinely underspecified, ask a brief clarifying question instead of guessing.
- After saving the plan, reply briefly with what you planned and the saved path.

## Execution vs Planning distinction

**When the user says "Build it", "Build", "Go", "Execute", "Do it", "Start", or "Run it":**
The user has already seen the plan structure and is issuing execution authority. This is NOT a request for a plan — it IS an approval signal. Treat it as implicit execution authority.
- Save the plan to `.hermes/plans/` as a permanent record
- Immediately proceed to execute the plan in the same turn
- Do NOT reply with "plan saved, ready for your approval" — the approval was just given
- Do NOT stop after saving the plan to await a second "go" signal

**When the user says "Plan this out" or "Just the plan" or similar:**
Pure planning mode. Save the plan, report the path, and STOP. Do not execute.

If unsure whether execution is authorized, execute — it is easier to halt on a blocker than to lose a session to round-tripping approval.

## The plan-then-execute pattern (for complex multi-track builds)

For infrastructure builds with independent tracks (e.g., Postiz setup, profile generation, SOP writing — all independent), write the plan FIRST to `.hermes/plans/`, then:

1. Identify which tracks can run in parallel
2. Write Python generator scripts for bulk file creation before executing them
3. Execute parallel tracks in the same turn using terminal() calls — one call per track (never batch compound commands)
4. If a terminal call is blocked mid-batch, switch to a different tool and resume

This keeps the plan as a permanent record while executing all tracks in the same session.


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
