---
name: customer-psychographic-profiler
description: One sentence - what this skill does and when to invoke it. Use when use when you need a deep psychographic profile before positioning, copy, or funnel design.
---

# Customer Psychographic Profiler

## When to Use

- Use when you need a deep psychographic profile before positioning, copy, or funnel design.
- Use when demographics are not enough and you need motivations, anxieties, and identity cues.

## CONTEXT GATHERING

Before profiling, establish:

1. **The Target Human**
   - Demographics only if they change behavior materially
   - Psychographics: values, fears, desires, status concerns, identity commitments
   - Context of use and category history
   - Emotional state at point of contact

2. **The Objective**
   - What the customer is trying to achieve, avoid, signal, or become

3. **The Output**
   - A structured psychographic profile that downstream skills can consume

4. **Constraints**
   - Brand, category, culture, and ethical boundaries

If any of this is missing, ask before proceeding.

## FAILURE MODES - DO NOT DO THESE

**Failure Mode 1**
- Agents typically: reduce the audience to age, job title, or income.
- Why it fails psychologically: demographics do not explain motivation, identity, or threat perception.
- Instead: profile the need, self-concept, and emotional stakes.

**Failure Mode 2**
- Agents typically: project their own preferences onto the customer.
- Why it fails psychologically: projection produces false certainty and bad downstream copy.
- Instead: separate observed signals from inference and label uncertainty.

**Failure Mode 3**
- Agents typically: flatten all fears into one generic objection.
- Why it fails psychologically: different fears require different trust signals and language.
- Instead: distinguish risk, status loss, effort, and disbelief.

## ETHICAL GUARDRAILS

This skill must:
- Reflect the target human honestly, not invent a flattering persona.
- Distinguish evidence from speculation.
- Avoid demographic stereotypes and manipulative inference.

The line between persuasion and manipulation is using psychological insight to predict behavior versus using fabricated certainty to pressure a person into action. Never cross it.

## SKILL CHAINING

Before invoking this skill, the agent should have completed:
- [ ] `@awareness-stage-mapper` - if the audience's knowledge level is already known

This skill's output feeds into:
- [ ] `@jobs-to-be-done-analyst`
- [ ] `@awareness-stage-mapper`
- [ ] `@copywriting-psychologist`
- [ ] `@ux-persuasion-engineer`
- [ ] `@identity-mirror`

## OUTPUT QUALITY CHECK

Before finalizing output, the agent asks:
- [ ] Did I separate facts from inference?
- [ ] Did I identify the primary need state and identity commitment?
- [ ] Did I name fears in concrete rather than vague terms?
- [ ] Would a psychologist recognize this as a real profile, not a stereotype?
- [ ] Does this respect the ethical guardrails?

## Limitations

- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
