# Summary: ukb-topmed-phewas-skill

## What it does
Fetch compact UKB-TOPMed PheWAS summaries for single variants by accepting rsID, GRCh37, or GRCh38 input and resolving to the required GRCh38 query. Use when a user wants concise UKB-TOPMed association results for one variant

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
