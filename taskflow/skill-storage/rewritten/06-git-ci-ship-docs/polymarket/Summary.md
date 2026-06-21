# Summary: polymarket

## What it does
Query Polymarket: markets, prices, orderbooks, history. Use when user asks about prediction markets, betting odds, or event probabilities.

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
