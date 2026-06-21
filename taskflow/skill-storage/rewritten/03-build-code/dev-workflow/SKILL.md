---
name: dev-workflow
description: Software development workflow: TDD (test-driven development), code review (pre-commit verification), parallel cleanup (simplify), spikes (throwaway experiments), and dogfood (exploratory QA). Enforces quality gates and systematic development practices.
---

# Development Workflow

## Shared Dev Workflow Principles

1. **Quality gates are non-negotiable.** Run verification before every commit.
2. **Three reviewers beat one.** Parallel narrow reviews find more issues than one broad review.
3. **Spikes are disposable.** If you want to keep it, it's not a spike — promote it to real code.
4. **Tests prove behavior, not implementation.** Test what the code should do, not how it does it.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
