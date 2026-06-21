---
name: create-security-implementation-plan
description: >
---

# Security Verification Plan

## When to Use This Skill

-   Use this when **generating new code** (e.g., new files, new modules, new
    applications).
-   Use this when the user asks to **fix a vulnerability** identified by the
    security scanner.
-   **Do NOT use** for general code modifications, refactoring, or non-security
    bug fixes.

## How It Works

When you create an implementation plan for new code, you must add a
**Verification Plan** section that includes both of the following:

## Implementation Plan Template

When generating new code, add the following to the **Verification Plan** section
of your implementation plan:

```markdown

## Important Notes

-   This skill applies **only to new code generation**. Do not trigger it for
    code modifications, refactors, or bug fixes.
-   Both the security scanner and security audit must complete before the
    implementation is considered done.
-   All findings should be resolved or explicitly acknowledged before
    proceeding.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
