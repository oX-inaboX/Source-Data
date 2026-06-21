---
name: kanban
description: "Hermen Kanban board: orchestration playbook and worker pitfalls. Use when decomposing work into Kanban tasks or when spawned as a Kanban worker."
version: 2.0.0
author: Hermes Agent (consolidated from kanban-orchestrator, kanban-worker)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [kanban, multi-agent, orchestration, workflow]
---

# Kanban

Hermes Kanban board orchestration and worker operations.

## §1 Orchestrator Playbook

### Step 0: Discover Available Profiles
**Never invent profile names.** The dispatcher silently drops unknown assignees.
```bash
hermes profile list
```
Or ask the user: "What profiles do you have set up?"

### When to Use the Board
Create Kanban tasks when: multiple specialists needed, work should survive crashes, user might interject, parallel subtasks possible, review/iteration expected, audit trail matters.

### Anti-Temptation Rules
- **Do not execute the work yourself** — create a Kanban task and assign it
- **Split multi-lane requests** before creating cards
- **Run independent lanes in parallel** — no parent links unless true dependency
- **Never create dependent work as independent ready cards** — use `parents=[...]`

### Decomposition Pattern
```python
t1 = kanban_create(title="research: topic A", assignee="researcher", body="...")
t2 = kanban_create(title="research: topic B", assignee="researcher", body="...")
t3 = kanban_create(title="synthesize findings", assignee="analyst", body="...", parents=[t1, t2])
```

### Goal-Mode Cards (Persistent Workers)
```python
kanban_create(
    title="Translate full docs site",
    body="Acceptance: every page translated, no English left.",
    assignee="translator",
    goal_mode=True,
    goal_max_turns=15,
)
```

### Recovering Stuck Workers
1. **Reclaim** — abort running worker, reset to `ready`
2. **Reassign** — switch to different profile
3. **Change profile model** — edit profile config, then reclaim

## §2 Worker Pitfalls

### Workspace Handling
| Kind | Behavior |
|------|----------|
| `scratch` | Fresh tmp dir, yours alone, GC'd after archive |
| `dir:<path>` | Shared persistent, treat as long-lived state |
| `worktree` | Git worktree, commit here |

### Good Handoff Shapes
```python
# Coding task
kanban_complete(
    summary="shipped rate limiter — token bucket, 14 tests pass",
    metadata={"changed_files": ["rate_limiter.py"], "tests_run": 14, "tests_passed": 14}
)

# Research task
kanban_complete(
    summary="3 libraries reviewed; vLLM wins on throughput",
    metadata={"recommendation": "vLLM", "sources_read": 12}
)
```

### Block Reasons
Good: `"Rate limit key choice: IP (simple, NAT-unsafe) or user_id (requires auth)?"`
Bad: `"stuck"`

### Retry Diagnostics
- `outcome: "timed_out"` — chunk the work
- `outcome: "crashed"` — reduce memory footprint
- `outcome: "spawn_failed"` — profile config issue, ask human via `kanban_block`

### Do NOT
- Call `delegate_task` instead of `kanban_create` for cross-agent handoffs
- Call `clarify` (headless — will timeout silently)
- Modify files outside `$HERMES_KANBAN_WORKSPACE`
- Complete a task you didn't actually finish


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
