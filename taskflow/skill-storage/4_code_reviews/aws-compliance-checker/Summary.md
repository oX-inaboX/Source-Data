# Summary: aws-compliance-checker

## What it does
Automated compliance checking against CIS, PCI-DSS, HIPAA, and SOC 2 benchmarks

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
