# Summary: filesystem-context

## What it does
Use for file-based context management, dynamic context discovery, and reducing context window bloat. Offload context to files for just-in-time loading. Use when tool outputs are bloating the context window.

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
