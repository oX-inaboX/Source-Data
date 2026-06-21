# Summary: run-e2e-tests

## What it does
Run E2E tests to verify complete user workflows like environment discovery, creation, and selection. Use this before releases or after major changes.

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
