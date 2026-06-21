---
name: run-pre-commit-checks
description: Run the mandatory pre-commit checks before committing code. Includes lint, type checking, and unit tests. MUST be run before every commit. Use when **ALWAYS** before committing code changes.
---

# Run Pre-Commit Checks

## When to Use

- **ALWAYS** before committing code changes
- After fixing reviewer or Copilot review comments
- Before pushing changes
- When the maintainer agent requests pre-commit validation

## Full Pre-Commit Workflow

```powershell
# Run all checks in sequence
npm run lint
npm run compile-tests
npm run unittest

# If all pass, commit
git add -A
git commit -m "feat: your change description (Fixes #N)"
```

## Integration with Review Process

The maintainer agent workflow requires:

```
Code Change → Reviewer Agent → Pre-Commit Checks → Commit
                    ↓
              Fix Issues → Re-run Reviewer → Pre-Commit Checks
```

**Never skip pre-commit checks.** They catch:

- Type errors that would break the extension
- Style inconsistencies
- Regressions in existing functionality

## Automation Note

These checks should also be run:

- By CI on every PR (automated)
- After addressing review comments (manual trigger)
- Before merging (automated by CI)

The hooks system can automate running lint after file edits (see `.github/hooks/`).



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
