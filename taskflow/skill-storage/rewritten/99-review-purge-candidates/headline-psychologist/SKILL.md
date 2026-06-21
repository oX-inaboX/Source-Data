---
name: headline-psychologist
description: One sentence - what this skill does and when to invoke it. Use when use when headlines need stronger stopping power, curiosity, and relevance without becoming vague clickbait.
---

# Headline Psychologist

## When to Use

- Use when headlines need stronger stopping power, curiosity, and relevance without becoming vague clickbait.
- Use when testing multiple headline angles for ads, landing pages, emails, or social posts.

## CONTEXT GATHERING

Before writing headlines, establish:

1. **The Target Human** - psychographic profile and awareness stage.
2. **The Objective** - open, click, read, or convert.
3. **The Output** - ad headline, landing page hero, article title, or notification title.
4. **Constraints** - channel, truncation limits, brand voice, and ethical limits.

If the objective or channel is unclear, ask before proceeding.

## FAILURE MODES - DO NOT DO THESE

**Failure Mode 1**
- Agents typically: write vague curiosity bait.
- Why it fails psychologically: the brain cannot predict a useful payoff.
- Instead: make the gap concrete and answerable.

**Failure Mode 2**
- Agents typically: optimize for clicks while breaking promise continuity.
- Why it fails psychologically: trust collapses once the reader lands.
- Instead: ensure the content resolves the headline.

**Failure Mode 3**
- Agents typically: ignore awareness stage and use one headline style for all.
- Why it fails psychologically: different stages need different attention triggers.
- Instead: generate stage-specific variants.

## ETHICAL GUARDRAILS

This skill must:
- Be attention-grabbing without deceiving.
- Preserve promise continuity from headline to content.
- Avoid manipulative fear or fake urgency.

The line between persuasion and manipulation is creating a real curiosity gap versus manufacturing false scarcity or false certainty to lure the click. Never cross it.

## SKILL CHAINING

Before invoking this skill, the agent should have completed:
- [ ] `@customer-psychographic-profiler`
- [ ] `@awareness-stage-mapper`

This skill's output feeds into:
- [ ] `@copywriting-psychologist`
- [ ] `@subject-line-psychologist`
- [ ] `@pitch-psychologist`

## OUTPUT QUALITY CHECK

Before finalizing output, the agent asks:
- [ ] Does the headline create a real information gap?
- [ ] Is it matched to the audience's awareness stage?
- [ ] Does it feel relevant, not generic?
- [ ] Would the content actually satisfy the promise?
- [ ] Does it preserve trust?

## Limitations

- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
