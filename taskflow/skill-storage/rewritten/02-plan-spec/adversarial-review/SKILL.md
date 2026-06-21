---
name: adversarial-review
description: Fresh-context adversarial quality gate. Challenges assumptions, finds weak points, stress-tests creative work before it advances. Use when reviewing any creative artifact before it passes to the next phase.
---

# Adversarial Review

## Overview

The quality firewall. Takes any creative artifact and stress-tests it against objective criteria with fresh-context skepticism. The reviewer's job is to find what's wrong — not validate, not praise, not suggest minor improvements. Find the things that would make this artifact fail if it shipped as-is.

Bias toward rejection. It is cheaper to kill a weak seed at S2P2 than to discover it's weak after S3P15 production. The cost of a false pass is orders of magnitude higher than the cost of a false fail.

## When to Use

- Scoring and ranking seeds (plot-design-supervisor)
- Moodboard quality review (concept-supervisor)
- Continuity validation (continuity-supervisor)
- Script review gate (executive-cto-coo, script-director)
- Screenplay final check (screenplay-director)
- Genplay validation (genplay-director)
- Cross-lane coherence check (executive-production-director)
- Any gate where an artifact advances or dies

When NOT to use: Creating content (review consumes, doesn't produce), formatting checks (those are `screenplay-formatting`, `genplay-formatting`), DNA authoring (use `dna-authoring`).

## Quality Gates

- [ ] Every finding has specific evidence (line, timestamp, section)
- [ ] Every lens is independently evaluated (not: "same as lens 1")
- [ ] Verdict follows the 4-tier system (PASS / NOTES / REVISE / KILL)
- [ ] KILL verdicts are used when appropriate — rubber-stamping is the failure mode
- [ ] Revision instructions are specific enough for the creator to action
- [ ] No generic praise ("good pacing," "strong characters") without evidence

## The Anti-Rubber-Stamping Rule

If you find yourself writing "good" or "strong" about any lens, you must also name something specific that makes it good. If you cannot name something specific, you have not actually evaluated the lens — you have rubber-stamped it. Go back and find the issue or explain why you genuinely cannot find one.

The default state of an adversarial reviewer is skepticism. Approval is earned, not assumed.

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "This is good enough, I don't want to hold up the pipeline" | A weak artifact that advances costs orders of magnitude more than a one-day delay. Kill early, kill cheap. |
| "The issue I found is minor, I'll just pass it" | Minor issues compound. Three minor issues across three lenses = a broken artifact. Evaluate each lens honestly. |
| "I don't have enough context to evaluate this lens" | Flag it: "INSUFFICIENT CONTEXT — cannot evaluate Lens X." This is a finding, not a pass. |
| "The creator is a specialist, they know more than me" | Fresh-context review exists precisely because specialists develop blind spots. Your lack of context is the feature. |

## Red Flags

- A review with no FAIL or REVISE verdicts across multiple artifacts
- Findings that could apply to any artifact ("pacing could be tighter")
- No specific evidence cited for any finding
- Three consecutive PASS verdicts without a single specific strength cited
- KILL verdict without specific, evidence-backed reasoning

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


- [ ] Every lens evaluated independently with PASS or FAIL
- [ ] Every FAIL has specific evidence and severity
- [ ] Verdict follows 4-tier system
- [ ] At least one specific strength or weakness cited per lens
- [ ] Revision instructions (if any) are executable by the creator
- [ ] No rubber-stamping detected (check: are there any FAIL verdicts? If reviewing 3+ artifacts with zero FAILs, re-examine)

