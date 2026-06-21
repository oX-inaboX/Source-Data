# Summary: varlock-claude-skill

## What it does
Secure environment variable management ensuring secrets are never exposed in Claude sessions, terminals, logs, or git commits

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
