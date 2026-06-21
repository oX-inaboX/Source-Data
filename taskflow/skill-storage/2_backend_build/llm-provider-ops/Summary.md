# Summary: llm-provider-ops

## What it does
Evaluate, test, onboard, and proxy LLM API providers. Use when adding a new provider, testing API keys, building format-translation proxies, or debugging provider compatibility.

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
