---
name: plot-design
description: Seed generation, story engines, logline engineering, and retellability testing. Creates concepts engineered for compulsive sharing. Use when generating story seeds, evaluating loglines, or designing narrative engines.
---

# Plot Design

## Overview

Generates story seeds engineered for retellability — concepts so specific, surprising, and satisfying that audiences can't not share them. Plot design is not ideation. It is reverse-engineering the human impulse to tell someone else about something you just watched.

Every seed must pass the Dinner Table Test: can someone retell this concept to another person in one sentence and get a reaction? If the retelling requires setup, context, or "you had to be there," the seed fails. Seeds without retellability are dead on arrival.

## When to Use

- Generating raw seeds from platform intelligence (plot-designer)
- Scoring and ranking seeds against virality criteria (plot-design-supervisor)
- Adversarial seed review — killing weak seeds before they consume resources (executive-cto-coo)
- Any output that defines WHAT story will be told

When NOT to use: Script writing (use `script-architecture` + `script-engineering`), concept art (use `concept-design`), continuity checking (use `continuity-architecture`).

## The Process

### Step 1: Build the Story Engine

Every seed requires three mandatory components. If any is missing, it is not a seed — it is a premise. Premises die. Engines run.

1. **High-stakes objective** — What does the protagonist WANT, in one sentence? Not "revenge" — "to make the neighbor who reported their kid's lemonade stand watch as the whole block lines up to buy lemonade." Name the specific target of the objective.

2. **Persistent micro-obstacles** — What goes wrong in EVERY story beat? Each obstacle must escalate. First obstacle = annoying. Second = threatening. Third = makes the audience think "okay, they're screwed." Name all three before finalizing.

3. **Ticking clock** — Why must this happen NOW? Name the specific deadline. Not "soon" — "the city council vote is Tuesday at 7pm." Urgency is non-negotiable. No clock, no engine.

### Step 2: Define Character Psychology

Every seed must define the protagonist's psychological architecture:

- **Core Wound**: The deep injury driving behavior. Not "they were wronged" but "they've spent three years being the only person on the block who follows the HOA rules while everyone else gets away with everything." Name the specific wound, not the category of wound.

- **False Belief**: What the protagonist believes that isn't quite true. "If I just follow the rules, the system will protect me." This belief must be falsifiable by the story's events.

- **Psychological Trigger**: What SPECIFIC event in the story activates the protagonist from passive to active? Not "when the boss is mean again" — "when the boss takes credit for her presentation in the all-hands meeting and she sees the Slack message from her colleague saying 'he did it again.'"

### Step 3: Map to the 5-Arc Framework

Every seed must be mappable to all 5 arcs. If any arc is missing, the seed is incomplete:

1. **Hook** (0-3 seconds) — What grabs attention in the first frame? Name the visual and text overlay.
2. **Context** (3-15 seconds) — What is the situation? Who specifically is wronged, by whom specifically, over what specifically? No generic setups.
3. **Journey** (15-45 seconds) — What escalates? Name each beat and the obstacle at that beat.
4. **Resolution** (45-55 seconds) — What is the payoff? Is it earned, surprising, AND satisfying?
5. **CTA** (55-60 seconds) — What will the audience DO after watching? This must be engineered into the structure, not hoped for.

### Step 4: Classify the Seed

Tag every seed before submission:

- **[FOMO]**: Built on a current trend or news moment. High urgency, short window. Estimate the window in days.
- **[Resonance]**: Built on a persistent human truth. Trend-independent. May need hook refresh.
- **[Hybrid]**: Trend-native format + evergreen emotional core. Highest value — pursue aggressively.

### Step 5: The Dinner Table Test

Before finalizing, apply the Dinner Table Test to the logline:

> Can someone retell this concept to a friend in one sentence and get a reaction?

Test: Write the retellable version. Not the logline — the version someone would actually say at dinner.
```
Logline: "A woman discovers her boss has been taking credit for her
          work for three years and engineers an elaborate revenge
          during the annual client presentation."

Dinner table retelling: "Okay so there's this woman whose boss has
been stealing her work presentations for THREE YEARS but she's been
saving every Slack message and during the big client meeting she
plays a supercut of him repeating her ideas word for word."
```
If the dinner table version is longer or less interesting than the logline, the seed is too abstract.

## The Specificity Mandate

The difference between a Grudge Nudges story and a generic revenge story is specificity. Every seed character must have:

- A named profession (not "works in an office" — "third-year associate at a mid-size liability firm")
- A specific schedule ("her shift starts at 6am, his at 9am — they overlap for exactly 17 minutes")
- A concrete behavior (not "is mean" — "puts his coffee mug on her desk because 'you're not using that corner'")
- A named antagonist with a specific trait (not "rude boss" — "regional manager who ends every sentence with 'per my last email' even in person")

If the antagonist could be swapped with any other antagonist from any other story, the seed is too generic. Kill it.

## Quality Gates

- [ ] Story Engine has all 3 components (objective, obstacles, clock) — each specific and named
- [ ] Protagonist has core wound + false belief + trigger — each specific, not categorical
- [ ] All 5 arcs have specific, named content (not placeholders)
- [ ] Seed is classified (FOMO / Resonance / Hybrid) with window estimate if FOMO
- [ ] Logline passes Dinner Table Test
- [ ] Antagonist has a SPECIFIC trait that could not describe any other antagonist
- [ ] Completion engineering: at least one structural element drives full watch-through

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "The specific details will be added during scripting" | Specificity is what makes a seed VALUABLE. Scripting executes what's there. If the seed is generic, the script will be generic. Garbage in, garbage out. |
| "This seed is versatile — it could go in many directions" | Versatile = vague. A seed that could be anything is actually nothing specific yet. Commit to the direction. |
| "The Dinner Table Test is subjective" | It is objective: hand the logline to someone who hasn't read the brief. If they can't retell it in one sentence with excitement, it fails. Test with real people, not theory. |
| "The antagonist doesn't need to be that specific" | The antagonist IS the story in micro-drama. A generic antagonist = a generic story = a skipped video. |

## Red Flags

- Logline starts with "A story about..." or "A woman who..."
- Antagonist described only by role ("boss," "neighbor," "ex") without a specific trait
- Micro-obstacles don't escalate (they're the same severity at beat 1 and beat 3)
- Ticking clock is vague ("soon," "eventually," "one day")
- Core wound is a category, not a specific memory/event
- Dinner Table Test produces "I guess?" instead of "oh my god"

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


- [ ] Story Engine: all 3 components are specific, named, and verifiable
- [ ] Antagonist has 2+ specific, non-swappable traits
- [ ] 5-arc map: every arc has content, none say "TBD" or "develop in script"
- [ ] Seed tag and window present
- [ ] Dinner table retelling fits in one sentence and gets a reaction
- [ ] At least one completion-engineering structural element present
