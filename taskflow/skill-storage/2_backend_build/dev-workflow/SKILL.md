---
name: dev-workflow
description: "Software development workflow: TDD (test-driven development), code review (pre-commit verification), parallel cleanup (simplify), spikes (throwaway experiments), and dogfood (exploratory QA). Enforces quality gates and systematic development practices."
version: 1.0.0
author: ox
---

# Development Workflow

Umbrella skill for development process and quality enforcement. Each subsection covers one workflow pattern.

## Subsections

### 1. Test-Driven Development (`test-driven-development`)
Strict RED-GREEN-REFACTOR cycle. No production code without a failing test first. See `references/test-driven-development.md`.

**When:** New features, bug fixes, refactoring, behavior changes.
**Iron law:** `NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST.`

### 2. Pre-Commit Code Review (`requesting-code-review`)
Automated verification pipeline: static security scan, baseline-aware quality gates, independent reviewer subagent, auto-fix loop. See `references/requesting-code-review.md`.

**When:** Before `git commit` or `git push`, after implementing a feature.
**Core principle:** No agent should verify its own work.

### 3. Simplify Code (`simplify-code`)
Parallel 3-agent cleanup of recent code changes (reuse, quality, efficiency). See `references/simplify-code.md`.

**When:** "simplify", "review my code", "clean up my changes".
**Pattern:** Three narrow reviewers run concurrently → aggregate → apply fixes.

### 4. Spike (`spike`)
Throwaway experiments to validate an idea before build. See `references/spike.md`.

**When:** "let me try this", "is this possible?", "compare A vs B".
**Output:** `spikes/` directory with per-spike README + verdict (VALIDATED/PARTIAL/INVALIDATED).

### 5. Dogfood QA (`dogfood`)
Systematic exploratory QA testing of web applications using browser tools. See `references/dogfood.md`.

**When:** Testing a web app for bugs, finding issues, producing QA reports.
**Output:** `{output_dir}/report.md` with structured bug report.
**Templates:** `templates/dogfood-report-template.md`
**Key refs:** `references/dogfood-issue-taxonomy.md`

## Shared Dev Workflow Principles

1. **Quality gates are non-negotiable.** Run verification before every commit.
2. **Three reviewers beat one.** Parallel narrow reviews find more issues than one broad review.
3. **Spikes are disposable.** If you want to keep it, it's not a spike — promote it to real code.
4. **Tests prove behavior, not implementation.** Test what the code should do, not how it does it.


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
