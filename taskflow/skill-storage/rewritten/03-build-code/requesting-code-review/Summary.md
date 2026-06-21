# Summary: requesting-code-review

## What it does
Pre-commit review: security scan, quality gates, auto-fix. Use when after implementing a feature or bug fix, before `git commit` or `git push`.

## When to use it
Triggered sequentially by the workflow routing script.

## Examples
See SKILL.md process workflow.

## Use with
As dictated by the overarching meta-skill state machine.

## Bundle list
Included in matching architectural bundles.

## Use instead if
If the gatecheck fails, loop back to this node. If the objective changes, load an alternative node.
