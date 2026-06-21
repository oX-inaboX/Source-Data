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

## The Process

### Step 1: Load the Review Criteria

Every review artifact has a specific review format. Load the applicable criteria before evaluating:

- Seeds: SOP-1012 §2 (Scoring Rubric) — 7-lens review
- Scripts: 7-lens adversarial review (Plot, Character, Dialogue, Structure, Pacing, Psychology, Platform Fit)
- Screenplays: Format validation + scene coherence
- Genplays: Schema validation + DNA cross-reference resolution
- Campaigns: Brand audit + channel voice compliance
- Moodboards: Visual DNA alignment + production feasibility

### Step 2: Apply Each Lens Independently

For each lens in the review format, produce:

1. **Finding**: One specific, named issue. Not "the pacing is off" — "the gap between the boss's credit theft (beat 2) and the protagonist's discovery (beat 4) is 14 seconds with no escalating tension. The audience has no reason to stay during this gap."

2. **Severity**: BLOCKER (fails the lens entirely) / MAJOR (significantly weakens) / MINOR (noticeable but not fatal)

3. **Evidence**: Cite the specific line, timestamp, section, or attribute that demonstrates the issue. No evidence = no finding. Findings without evidence are opinions.

### Step 3: Apply the Seven Lenses (for creative artifacts)

1. **Plot / Story Engine** — Are all 3 engine components present and functional? Does the ticking clock create genuine urgency? Do micro-obstacles escalate?

2. **Dinner Table Test** — Can this concept be retold in one sentence and get a reaction? If the reviewer cannot retell it engagingly after reading the full artifact, the artifact fails this lens.

3. **Character Specificity** — Is every character distinguishable by something other than their name and role? If two characters could swap dialogue without anyone noticing, fail.

4. **Emotional Payoff** — Is the resolution earned? Does it surprise AND satisfy? If the payoff is predictable or unearned, fail.

5. **Pacing & Escalation** — Does every scene/beat escalate from the previous one? Flat or descending tension = fail.

6. **Platform / Format Fit** — Does the structure match the platform's completion mechanics? Is the hook engineered for frame-1 retention?

7. **Anti-Slop Check** — Would a generic AI produce something substantively similar given the same prompt? If yes, fail. The artifact must contain something specific, surprising, or structurally distinctive.

### Step 4: Produce the Verdict

Each lens gets: PASS or FAIL (with severity if minor).

Overall verdict:
- **PASS**: 7/7 lenses pass. Artifact advances to next phase.
- **PASS WITH NOTES**: 6/7 pass, 1 minor finding. Artifact advances but finding must be addressed downstream.
- **REVISE**: 1+ MAJOR or BLOCKER finding. Artifact returns to creator with specific revision instructions.
- **KILL**: 3+ lenses fail or 1+ BLOCKER on a structural lens. Artifact is terminated. Do not waste downstream resources.

### Step 5: Revision Routing

If verdict is REVISE, provide:
- Which lens(es) failed
- What specific change would address each failure
- Whether the revision is a minor rewrite or a structural redo
- Which agent should receive the revision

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
