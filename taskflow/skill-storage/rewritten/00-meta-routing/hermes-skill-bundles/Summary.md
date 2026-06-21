# Summary: hermes-skill-bundles

## What it does
Author, manage, and invoke Hermes skill bundles — YAML-based slash command aliases that load multiple skills at once. Use when creating bundles, troubleshooting bundle dispatch, or deciding between bundles vs individual skills vs quick commands.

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
