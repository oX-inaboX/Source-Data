# Summary: taskflow

## What it does
Discovers and invokes agent skills for any codebase or repository. Use when starting a session or when you need to discover which skill applies to the current task. This is the meta-skill that governs how all other skills are discovered, invoked, and sequenced. Enforces the Whiteboard Architecture (local=volatile, remote=truth), state-isolation branching, unslop quality gates, and repo-structure auditing across every workflow.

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
