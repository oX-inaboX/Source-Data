# Summary: subagent-driven-development

## What it does
Execute plans via delegate_task subagents (2-stage review). Use when you have an implementation plan (from writing-plans skill or user requirements).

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
