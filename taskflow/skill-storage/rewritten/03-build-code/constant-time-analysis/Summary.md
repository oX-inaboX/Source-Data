# Summary: constant-time-analysis

## What it does
Analyze cryptographic code to detect operations that leak secret data through execution timing variations. Use when - User implements signature, encryption, or key derivation.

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
