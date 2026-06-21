---
name: awareness-stage-mapper
description: One sentence - what this skill does and when to invoke it. Use when use when you need to identify how aware an audience already is before writing messaging or offers.
---

# Awareness Stage Mapper

## When to Use

- Use when you need to identify how aware an audience already is before writing messaging or offers.
- Use when a campaign needs stage-specific language, sequencing, or persuasion strategy.

## CONTEXT GATHERING

Before diagnosing awareness, establish:

1. **The Target Human** - use the psychographic profile and JTBD map.
2. **The Objective** - what action or belief change is needed.
3. **The Output** - a stage diagnosis plus messaging strategy.
4. **Constraints** - channel, length, trust level, and ethical limits.

If the audience, offer, or channel is unclear, ask before proceeding.

## FAILURE MODES - DO NOT DO THESE

**Failure Mode 1**
- Agents typically: pitch the solution to an audience that has not yet named the problem.
- Why it fails psychologically: the message asks for action before the audience has mental permission.
- Instead: start with the problem, not the product.

**Failure Mode 2**
- Agents typically: use central arguments when the audience is not ready to process them.
- Why it fails psychologically: low ability or motivation leads to shallow processing.
- Instead: simplify, sequence, and reduce cognitive load.

**Failure Mode 3**
- Agents typically: treat all audiences as equally skeptical.
- Why it fails psychologically: stage and context determine how much proof is needed.
- Instead: calibrate the amount and type of proof to the stage.

## ETHICAL GUARDRAILS

This skill must:
- Respect the audience's current knowledge.
- Avoid pretending people are more aware than they are.
- Preserve autonomy and informed choice.

The line between persuasion and manipulation is using stage-appropriate language versus hiding the real intent or pushing a premature commitment. Never cross it.

## SKILL CHAINING

Before invoking this skill, the agent should have completed:
- [ ] `@customer-psychographic-profiler`
- [ ] `@jobs-to-be-done-analyst`

This skill's output feeds into:
- [ ] `@copywriting-psychologist`
- [ ] `@headline-psychologist`
- [ ] `@sequence-psychologist`
- [ ] `@pitch-psychologist`
- [ ] `@subject-line-psychologist`

## OUTPUT QUALITY CHECK

Before finalizing output, the agent asks:
- [ ] Did I classify the audience at the right awareness stage?
- [ ] Did I choose the correct persuasion route for that stage?
- [ ] Did I calibrate language to the audience's knowledge?
- [ ] Did I avoid premature solution pitching?
- [ ] Does the strategy preserve autonomy and trust?

## Limitations

- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
