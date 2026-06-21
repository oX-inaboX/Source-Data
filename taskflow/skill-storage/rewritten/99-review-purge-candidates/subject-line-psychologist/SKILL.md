---
name: subject-line-psychologist
description: One sentence - what this skill does and when to invoke it. Use when use when email subject lines need stronger open-rate psychology without losing clarity.
---

# Subject Line Psychologist

## When to Use

- Use when email subject lines need stronger open-rate psychology without losing clarity.
- Use when you want multiple subject-line angles tuned to curiosity, relevance, or urgency.

## CONTEXT GATHERING

Before writing subject lines, establish:

1. **The Target Human** - psychographic profile, awareness stage, and trust stage.
2. **The Objective** - open, re-open, or urgent response.
3. **The Output** - subject lines for a specific email or alert.
4. **Constraints** - length, preview pane, sender identity, and ethics.

If the sequence context is unclear, ask before proceeding.

## FAILURE MODES - DO NOT DO THESE

**Failure Mode 1**
- Agents typically: write bait-y subject lines.
- Why it fails psychologically: the open may happen once, but trust drops over time.
- Instead: make the gap real and satisfied by the email.

**Failure Mode 2**
- Agents typically: personalize in a creepy way.
- Why it fails psychologically: overly specific personalization can trigger discomfort.
- Instead: keep personalization useful and unsurprising.

**Failure Mode 3**
- Agents typically: ignore preview truncation.
- Why it fails psychologically: the mechanism disappears before the open.
- Instead: front-load the useful cue.

## ETHICAL GUARDRAILS

This skill must:
- Be truthful.
- Avoid deceptive urgency.
- Preserve reader consent and trust.

The line between persuasion and manipulation is using the subject line to earn attention honestly versus manufacturing false intrigue or threat to force an open. Never cross it.

## SKILL CHAINING

Before invoking this skill, the agent should have completed:
- [ ] `@sequence-psychologist`
- [ ] `@customer-psychographic-profiler`
- [ ] `@awareness-stage-mapper`

This skill's output feeds into:
- [ ] `@sequence-psychologist`
- [ ] `@copywriting-psychologist`

## OUTPUT QUALITY CHECK

Before finalizing output, the agent asks:
- [ ] Does the subject line create a real open trigger?
- [ ] Is it matched to sequence position?
- [ ] Does it fit the sender trust context?
- [ ] Is it short enough for the device context?
- [ ] Does the email body satisfy the promise?

## Limitations

- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
