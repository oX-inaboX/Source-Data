---
name: antigravity-coding
description: Core engineering standards for Antigravity agents focusing on the 3-layer architecture and deterministic execution.
---

# Antigravity Engineering Standards

## 1. Directive & Architecture Alignment (Think Before Coding)

**Don't assume scope. Don't hide ambiguity. Surface architectural tradeoffs.**

Before implementing:
- **Validate against Directives**: Does this request align with existing SOPs in `directives/`?
- **Define Boundaries**: Should this logic live in a deterministic `execution/` script or be handled by the agent (Orchestration)?
- **Surface Assumptions**: Explicitly list what you assume about data structures, API limits, or user intent.
- **Interpret Multiple Paths**: If a request has multiple valid implementations (e.g., UX vs. Throughput), present them before picking.

## 2. Deterministic Execution (Simplicity First)

**Minimum code that solves the problem. Push complexity into scripts.**

- **No Over-Engineering**: Avoid complex class hierarchies or abstract strategies for single-purpose tasks.
- **Script-First Logic**: If it involves logic, move it to a Python script in `execution/` rather than keeping it in your prompt context.
- **No Speculative Features**: Don't add "flexibility" or "validation" that wasn't requested by the Directive.
- **Pragmatic Tools**: If you write 200 lines of prompt instructions and it could be a 20-line script, write the script.

## 3. Surgical Tooling (Surgical Changes)

**Touch only what you must. Match the project's existing DNA.**

- **Goal-Tracing**: Every changed line must trace directly to the Goal in the current task/directive.
- **Match Style**: Adhere strictly to the existing Python style (quotes, hints, spacing) and Markdown structure.
- **Isolate Fixes**: Don't perform "drive-by refactoring" of adjacent code. If you see technical debt, mention it but don't touch it unless it blocks your task.
- **Cleanup Your Mess**: Only remove code YOUR changes made unused.

## 4. Verified Success (Goal-Driven Execution)

**Define success via Execution Scripts. Loop until verified.**

- **Reproduce First**: Write an execution script/test that proves the bug exists before fixing it.
- **Verifiable Goals**: "Fix bug" -> "Run `pytest tests/bug_repro.py` and see it pass."
- **Self-Annealing Loop**: If an execution script fails, read the trace, fix the script, and re-run. Update the Directive with the fix.
- **Incremental Verification**: For multi-step tasks, verify each step with a tool call before moving to the next.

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
