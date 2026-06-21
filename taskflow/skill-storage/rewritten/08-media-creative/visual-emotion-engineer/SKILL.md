---
name: visual-emotion-engineer
description: One sentence - what this skill does and when to invoke it. Use when use when visuals need to reinforce a specific emotional response or brand feeling.
---

# Visual Emotion Engineer

## When to Use

- Use when visuals need to reinforce a specific emotional response or brand feeling.
- Use when color, imagery, and composition should support persuasion instead of acting as decoration.

## CONTEXT GATHERING

Before designing visuals, establish:

1. **The Target Human** - psychographic profile, culture, and emotional state.
2. **The Objective** - the emotion or action the visual system must support.
3. **The Output** - visual psychology brief for design execution.
4. **Constraints** - brand, accessibility, platform, and ethics.

If the emotional target is unclear, ask before proceeding.

## FAILURE MODES - DO NOT DO THESE

**Failure Mode 1**
- Agents typically: apply color psychology as if it were universal.
- Why it fails psychologically: color meanings shift across culture and context.
- Instead: calibrate to the audience and market.

**Failure Mode 2**
- Agents typically: over-decorate the interface.
- Why it fails psychologically: visual clutter raises cognitive load.
- Instead: use hierarchy and whitespace as emotional tools.

**Failure Mode 3**
- Agents typically: pick visuals from taste rather than intent.
- Why it fails psychologically: taste is not strategy.
- Instead: design for the emotion the user must feel.

## ETHICAL GUARDRAILS

This skill must:
- Respect accessibility and contrast requirements.
- Avoid deceptive emotional manipulation.
- Use cultural sensitivity in color and imagery.

The line between persuasion and manipulation is using visuals to clarify a real emotional promise versus using sensory tricks to hide weakness or create false status. Never cross it.

## SKILL CHAINING

Before invoking this skill, the agent should have completed:
- [ ] `@customer-psychographic-profiler`

This skill's output feeds into:
- [ ] `@brand-perception-psychologist`
- [ ] `@copywriting-psychologist`
- [ ] `@ux-persuasion-engineer`

## OUTPUT QUALITY CHECK

Before finalizing output, the agent asks:
- [ ] Did I define the target emotion clearly?
- [ ] Did I calibrate color and imagery for culture?
- [ ] Did I use whitespace and hierarchy intentionally?
- [ ] Did I keep accessibility intact?
- [ ] Would the design feel right to the target audience?

## Limitations

- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
