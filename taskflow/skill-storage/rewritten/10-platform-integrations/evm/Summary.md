# Summary: evm

## What it does
Read-only EVM client: wallets, tokens, gas across 8 chains. Use when user asks for a wallet balance or portfolio on any EVM chain.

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
