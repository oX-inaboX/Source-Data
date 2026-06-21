---
name: jobs-to-be-done-analyst
description: One sentence - what this skill does and when to invoke it. Use when use when you need to understand the real progress the customer is trying to make.
---

# Jobs To Be Done Analyst

## When to Use

- Use when you need to understand the real progress the customer is trying to make.
- Use when positioning or product messaging should be anchored in functional, emotional, and social jobs.

## CONTEXT GATHERING

Before analyzing JTBD, establish:

1. **The Target Human** - use the psychographic profile when available.
2. **The Objective** - what progress must happen.
3. **The Output** - a JTBD map that downstream skills can use.
4. **Constraints** - category, budget, trust, and ethical boundaries.

If the input does not describe a real user context, ask for more detail.

## FAILURE MODES - DO NOT DO THESE

**Failure Mode 1**
- Agents typically: write a feature list and call it a JTBD.
- Why it fails psychologically: features are not motivations.
- Instead: write the progress the user seeks and the tension blocking it.

**Failure Mode 2**
- Agents typically: collapse emotional and social jobs into one vague statement.
- Why it fails psychologically: each job implies a different proof and message.
- Instead: label each job layer separately.

**Failure Mode 3**
- Agents typically: ignore the status quo and workarounds.
- Why it fails psychologically: people do not choose in a vacuum.
- Instead: compare against real alternatives.

## ETHICAL GUARDRAILS

This skill must:
- Respect the customer's actual goals.
- Avoid inventing hidden motives with no evidence.
- Keep the analysis useful, not invasive.

The line between persuasion and manipulation is using a real progress problem to help versus fabricating a fake pain to force demand. Never cross it.

## SKILL CHAINING

Before invoking this skill, the agent should have completed:
- [ ] `@customer-psychographic-profiler`

This skill's output feeds into:
- [ ] `@awareness-stage-mapper`
- [ ] `@copywriting-psychologist`
- [ ] `@ux-persuasion-engineer`
- [ ] `@onboarding-psychologist`
- [ ] `@pitch-psychologist`

## OUTPUT QUALITY CHECK

Before finalizing output, the agent asks:
- [ ] Did I define progress in the customer's language?
- [ ] Did I separate functional, emotional, and social jobs?
- [ ] Did I include real alternatives and triggers?
- [ ] Does the map explain why the customer would switch now?
- [ ] Is the result grounded in behavior, not feature inventory?

## Limitations

- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
