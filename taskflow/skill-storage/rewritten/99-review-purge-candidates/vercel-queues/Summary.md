# Summary: vercel-queues

## What it does
Vercel Queues guidance (public beta) — durable event streaming with topics, consumer groups, retries, and delayed delivery. $0.60/1M ops. Powers Workflow DevKit. Use when building async processing, fan-out patterns, or event-driven architectures.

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
