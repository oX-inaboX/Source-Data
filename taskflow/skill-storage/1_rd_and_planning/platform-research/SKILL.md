---
name: platform-research
description: Social media platform trend analysis, algorithmic behavior R&D, and format intelligence. Use when analyzing platform algorithms, identifying trending formats, or producing platform-specific research reports.
---

# Platform Research

## Overview

Analyzes social media platforms to identify what works right now — trending formats, engagement patterns, algorithm changes, and competitor strategies. Platform research is the intelligence layer that feeds every creative and marketing decision in the pipeline.

The output must be specific enough to drive creative decisions. "Short-form vertical video is trending" is not intelligence. "TikTok's algorithm is now weighting comment-to-view ratio 40% higher than last quarter, favoring content that prompts debate-style comments over reaction-style comments" is intelligence.

## When to Use

- Producing platform intelligence briefs (youtube-rd-specialist, tiktok-rd-specialist, etc.)
- Compiling cross-platform trend analysis (platform-rd-supervisor)
- Feeding platform signals into seed generation (launch-research-lead)
- Validating campaign format decisions against current platform behavior

When NOT to use: Campaign execution, brand positioning, copywriting — those consume research, they don't produce it.

## The Process

### Step 1: Platform-Specific Deep Dive

For each platform, extract the last 30 days of observable behavior. Every claim must cite a specific example with a date:

```
Platform: TikTok
Date range: June 1-18, 2026
Format: "Patient Planner" revenge archetype — opens with time marker
        ("I didn't say a word for 183 days"), closes with payoff.
Evidence: @revengequeen (June 14, 4.2M views), @pettychronicles (June 11, 3.8M views)
Signal strength: DOMINANT (replicated across 20+ creators, 2M+ avg views)
```

No generic trend claims. Every observation must be traceable to a specific post, creator, or metric.

### Step 2: Extract Actionable Signals

For each trend, answer: "What does this mean for G11M content?"

```
Trend: Hyper-specific workplace revenge outperforming generic
Signal: Videos naming specific job titles, shift schedules, brand names
        outperform generic "mean boss" content by 3:1
G11M Action: Seed generation must include specificity check. If the
             antagonist could be anyone doing anything, the seed is
             too generic. Every antagonist must have a named profession,
             specific schedule, and concrete behavior.
```

### Step 3: Platform Comparison Matrix

Cross-reference findings across platforms to identify:
- **Cross-platform trends**: signals appearing on 3+ platforms (high confidence)
- **Platform-specific trends**: signals on only one platform (format opportunity)
- **Cooling trends**: signals declining on early adopter platforms (exit signal)

### Step 4: Produce the Brief

Consolidated intelligence brief must include:
1. **Executive summary** — top 3 signals, one sentence each
2. **Platform-by-platform** — per Step 1 format
3. **Cross-platform matrix** — per Step 3
4. **G11M action items** — specific, implementable recommendations. Not "focus on revenge content" but "seed engine must now include a job title specificity check; antagonists without named professions are rejected"

## Quality Gates

- [ ] Every trend claim cites a specific example with date and creator
- [ ] Every observation has a G11M action item
- [ ] No generic claims ("short-form video is growing")
- [ ] Platform-specific metrics are included (not just "engagement is up")
- [ ] Cross-platform signals are explicitly identified vs. platform-specific
- [ ] Cooling trends are called out (not just trending topics)

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "I don't have access to platform analytics, I'll generalize" | Generalizations are worse than nothing — they produce seeds optimized for a platform that changed 3 weeks ago. Be honest about what you can observe vs. infer. |
| "This trend is obvious, I don't need to cite evidence" | Obvious trends are the ones most likely to be wrong. Every trend must be evidenced or labeled as inference. |
| "I'll aggregate trends instead of citing specifics" | Aggregation without examples is vibes. Agents downstream need specific formats to emulate, not topic lists. |

## Red Flags

- Any claim that starts with "generally," "typically," or "tends to"
- No dates attached to trend observations
- G11M action items that are single words ("revenge," "workplace")
- A trend described without a named format or structural element
- Cross-platform comparison that treats every platform as the same

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


- [ ] At least 5 specific examples cited with dates
- [ ] Every platform section has at least one format-specific observation
- [ ] G11M action items are specific and executable
- [ ] Cross-platform matrix identifies at least one divergence (not every platform converges)
- [ ] At least one cooling or declining trend is identified
