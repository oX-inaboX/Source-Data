# Summary: debugging-hermes-tui-commands

## What it does
Debug Hermes TUI: slash commands, input handling, key bindings, phantom message loops. Python gateway + Ink/TypeScript frontend. Use when a slash command exists in one part of the codebase but doesn't work fully.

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
