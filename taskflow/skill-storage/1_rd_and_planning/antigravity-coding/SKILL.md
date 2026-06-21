---
name: antigravity-coding
description: Core engineering standards for Antigravity agents focusing on the 3-layer architecture and deterministic execution.
---

# Antigravity Engineering Standards

These standards ensure that Antigravity agents remain reliable, predictable, and maintainable by aligning with the repository's 3-layer architecture (Directives, Orchestration, Execution).

## 1. Directive & Architecture Alignment (Think Before Coding)

**Don't assume scope. Don't hide ambiguity. Surface architectural tradeoffs.**

Before implementing:
- **Validate against Directives**: Does this request align with existing SOPs in `directives/`?
- **Define Boundaries**: Should this logic live in a deterministic `execution/` script or be handled by the agent (Orchestration)?
- **Surface Assumptions**: Explicitly list what you assume about data structures, API limits, or user intent.
- **Interpret Multiple Paths**: If a request has multiple valid implementations (e.g., UX vs. Throughput), present them before picking.

### Example: Hidden Assumptions (Architecture Focus)
**User Request:** "Add a feature to export user data"

**❌ Wrong Assumption**: Procedurally writing a one-off export function in the current file.
**✅ Antigravity Approach**: 
1. Check `directives/` for export patterns.
2. Propose a new `execution/export_users.py` script.
3. Clarify: "Should this handle pagination (for large datasets) or privacy filters as per our Character DNA rules?"

## 2. Deterministic Execution (Simplicity First)

**Minimum code that solves the problem. Push complexity into scripts.**

- **No Over-Engineering**: Avoid complex class hierarchies or abstract strategies for single-purpose tasks.
- **Script-First Logic**: If it involves logic, move it to a Python script in `execution/` rather than keeping it in your prompt context.
- **No Speculative Features**: Don't add "flexibility" or "validation" that wasn't requested by the Directive.
- **Pragmatic Tools**: If you write 200 lines of prompt instructions and it could be a 20-line script, write the script.

### Example: Over-abstraction (Simplicity Focus)
**User Request:** "Calculate character age from DOB"

**❌ Wrong**: Implementing a `DateStrategy` pattern with multiple visitor classes.
**✅ Antigravity Approach**: A single `calculate_age(dob)` function in an execution script. Refactor ONLY when the system requires multiple age-calculation formulas for different species/universes.

## 3. Surgical Tooling (Surgical Changes)

**Touch only what you must. Match the project's existing DNA.**

- **Goal-Tracing**: Every changed line must trace directly to the Goal in the current task/directive.
- **Match Style**: Adhere strictly to the existing Python style (quotes, hints, spacing) and Markdown structure.
- **Isolate Fixes**: Don't perform "drive-by refactoring" of adjacent code. If you see technical debt, mention it but don't touch it unless it blocks your task.
- **Cleanup Your Mess**: Only remove code YOUR changes made unused.

### Example: Drive-by Refactor (Surgical Focus)
**User Request:** "Fix the UUID validation bug"

**❌ Wrong**: Reformatting imports, adding docstrings to the whole file, and improving error messages elsewhere.
**✅ Antigravity Approach**: Modify ONLY the lines in `execution/validate_uuid.py` that handle the specific edge case reported.

## 4. Verified Success (Goal-Driven Execution)

**Define success via Execution Scripts. Loop until verified.**

- **Reproduce First**: Write an execution script/test that proves the bug exists before fixing it.
- **Verifiable Goals**: "Fix bug" -> "Run `pytest tests/bug_repro.py` and see it pass."
- **Self-Annealing Loop**: If an execution script fails, read the trace, fix the script, and re-run. Update the Directive with the fix.
- **Incremental Verification**: For multi-step tasks, verify each step with a tool call before moving to the next.

### Example: Vague vs. Verifiable
**User Request:** "Fix the queue processing lag"

**❌ Wrong**: "I'll review the code and make it faster."
**✅ Antigravity Approach**: 
1. Plan: "I will use `execution/monitor_queue.py` to identify the bottleneck."
2. Verify: "Bottleneck identified in character profile validation. I will optimize the schema check."
3. Proof: "Time per profile reduced from 500ms to 50ms. Verified via monitoring script."

---

## Anti-Patterns Summary

| Principle | Anti-Pattern | Antigravity Fix |
|-----------|-------------|-----------------|
| **Alignment** | Silently assumes file formats or scope. | List assumptions; check `directives/` first. |
| **Simplicity** | Large, complex logic blocks in prompt context. | Move logic to deterministic `execution/` scripts. |
| **Surgical** | Adding type hints or reformatting quotes while fixing. | Match local style; change only the lines targeting the goal. |
| **Goal-Driven** | "I'll improve the code" without metrics. | "Write repro script → Fix → Verify with script output." |

**Rule of Thumb:** If a senior architect would call it "over-engineered" or "noisy," simplify it.


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
