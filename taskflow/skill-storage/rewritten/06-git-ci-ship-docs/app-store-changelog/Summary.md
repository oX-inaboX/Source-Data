# Summary: app-store-changelog

## What it does
Generate user-facing App Store release notes from git history since the last tag. Use when when the user asks for App Store "What's New" text or release notes from git history.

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
