# Summary: opencode-delegate

## What it does
Assesses coding requirements to determine the optimal delegation strategy to the OpenCode sub-agent (DeepSeek 4 Pro). Use this before implementation begins to rate the task as Full OC, Partial OC, or No OC, ensuring optimal distribution of labor between the primary orchestrator and the coding. Use when explicitly included in all bundles right before implementation skills fire.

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
