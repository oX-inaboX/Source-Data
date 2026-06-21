# Summary: repo-structure

## What it does
Audits, flattens, and optimizes repository directory structures to maximize LLM context windows, prevent hallucinated paths, and ensure autonomous agents can navigate the codebase deterministically. Use when entering a new codebase, after a massive feature dump, or when an agent begins hallucinating paths. Triggers on "audit repo", "flatten structure", "organize codebase for AI", or "generate a repo map".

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
