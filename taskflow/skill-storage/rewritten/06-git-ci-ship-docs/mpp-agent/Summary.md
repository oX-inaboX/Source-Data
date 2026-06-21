# Summary: mpp-agent

## What it does
Pay HTTP 402 APIs via Machine Payments Protocol (MPP). Use when a merchant API returns `HTTP 402` with a `www-authenticate` header — and the user wants to actually pay it, not just log the response.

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
