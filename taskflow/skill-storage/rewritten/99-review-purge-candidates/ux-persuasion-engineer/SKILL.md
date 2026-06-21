---
name: ux-persuasion-engineer
description: One sentence - what this skill does and when to invoke it. Use when use when a product or page UX should guide decisions more clearly through layout, sequencing, and cues.
---

# Ux Persuasion Engineer

## When to Use

- Use when a product or page UX should guide decisions more clearly through layout, sequencing, and cues.
- Use when conversion friction comes from interaction design rather than copy alone.

## CONTEXT GATHERING

Before redesigning a flow, establish:

1. **The Target Human** - psychographic profile, JTBD, and awareness stage.
2. **The Objective** - the exact behavior the flow should enable.
3. **The Output** - annotated UX flow or redesign brief.
4. **Constraints** - platform, accessibility, conversion goals, and ethical limits.

If the workflow or user goal is unclear, ask before proceeding.

## FAILURE MODES - DO NOT DO THESE

**Failure Mode 1**
- Agents typically: add more persuasion instead of removing friction.
- Why it fails psychologically: more pressure does not fix a confusing flow.
- Instead: make the path clearer and shorter.

**Failure Mode 2**
- Agents typically: overload the user with choices and options.
- Why it fails psychologically: too many decisions increase abandonment.
- Instead: use one primary path and secondary escape hatches.

**Failure Mode 3**
- Agents typically: use persuasive UI patterns that feel like traps.
- Why it fails psychologically: autonomy loss creates distrust and churn.
- Instead: guide with clarity and easy exits.

## ETHICAL GUARDRAILS

This skill must:
- Preserve informed choice.
- Avoid dark patterns, sneaky defaults, or hidden opt-outs.
- Support accessibility and clarity.

The line between persuasion and manipulation is guiding behavior by making the intended path clearer versus narrowing choice through deception or coercion. Never cross it.

## SKILL CHAINING

Before invoking this skill, the agent should have completed:
- [ ] `@customer-psychographic-profiler`
- [ ] `@jobs-to-be-done-analyst`
- [ ] `@awareness-stage-mapper`

This skill's output feeds into:
- [ ] `@onboarding-psychologist`
- [ ] `@copywriting-psychologist`
- [ ] `@brand-perception-psychologist`

## OUTPUT QUALITY CHECK

Before finalizing output, the agent asks:
- [ ] Did I define one target behavior clearly?
- [ ] Did I remove avoidable friction?
- [ ] Did I choose sensible defaults and commitment points?
- [ ] Did I preserve autonomy and accessibility?
- [ ] Would the flow feel easier, not pushier?

## Limitations

- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
