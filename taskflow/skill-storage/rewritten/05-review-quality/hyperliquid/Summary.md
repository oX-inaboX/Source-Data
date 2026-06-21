# Summary: hyperliquid

## What it does
Hyperliquid market data, account history, trade review. Use when user asks for Hyperliquid perp or spot market data, candles, funding, or L2 book.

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
