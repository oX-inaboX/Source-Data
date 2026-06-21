---
name: casting
description: Character-to-actor matching, chemistry analysis, and role suitability scoring. Use when casting characters, evaluating chemistry, or producing casting recommendations.
---

# Casting

## Overview

Matches characters to visual profiles based on CDNA attributes. Evaluates chemistry between character pairs. Produces casting recommendations with suitability scores.

## The Process

### Step 1: CDNA Attribute Extraction

Extract all visual-relevant attributes from character DNA: age range, build, height, hair color/texture, eye color, skin tone, distinguishing features, wardrobe psychology.

### Step 2: Visual Profile Matching

For each character, define the ideal visual profile then match against available talent:
- Physical attributes within CDNA tolerance
- Expressive range matches character's emotional journey
- Wardrobe psychology aligns with character's arc

### Step 3: Chemistry Matrix

For every character pair that shares scenes, score chemistry:
- Visual contrast (do they look like they belong in different worlds or the same one?)
- Relationship energy (does the pairing create visual tension or harmony?)
- Scene dynamics (how does their physical presence change when they share a frame?)

## Quality Gates

- [ ] Every character matched against CDNA physical attributes
- [ ] Chemistry matrix covers all character pairs with shared scenes
- [ ] Suitability scores are evidence-backed with specific CDNA attribute references

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


- [ ] All CDNA Must-Have physical attributes addressed
- [ ] Chemistry scores for all interacting character pairs
- [ ] Casting notes are production-actionable
