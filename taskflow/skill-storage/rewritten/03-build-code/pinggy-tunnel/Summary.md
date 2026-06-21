# Summary: pinggy-tunnel

## What it does
Zero-install localhost tunnels over SSH via Pinggy. Use when user asks to "expose this locally", "share my dev server", "make this URL public", "tunnel port N", "get a public URL for a webhook".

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
