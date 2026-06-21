---
name: continuity-architecture
description: Cross-episode consistency, timeline management, and character/location/asset tracking. Use when verifying continuity, updating timelines, or cross-referencing entities against the universe registry.
---

# Continuity Architecture

## Overview

Ensures nothing contradicts and everything connects across episodes. Maintains the shared universe timeline, validates DNA consistency, and flags contradictions before they reach production. A continuity error discovered after production costs 100x more than one caught at the architecture phase.

## The Process

### Step 1: Entity Cross-Reference

For every character, location, and asset in the current episode, verify against the universe registry:
- Does this character's age match the timeline?
- Does this location exist in the universe? Has it appeared before?
- Are relationships consistent with prior episodes?
- Are physical attributes consistent with existing DNA?

### Step 2: Timeline Validation

Map every story event onto the universe timeline. Verify:
- Events don't overlap impossibly (same character in two places)
- Time gaps are mathematically consistent (3 days between episodes = 3 days in-universe, not 3 weeks)
- Seasonal/contextual elements match (if last episode was summer, next episode can't be winter without explanation)

### Step 3: Aging Tick

After each episode, update the universe timeline:
- Character ages advance by the episode's elapsed time
- Location states update (renovated, damaged, seasons change)
- Asset states update (acquired, lost, broken, repaired)
- Relationship graphs evolve (new connections, broken connections, intensity changes)

### Step 4: Contradiction Flagging

For every contradiction found: document what contradicts, where each version appears, which version is authoritative, and what fix is required.

## Quality Gates

- [ ] Every entity cross-referenced against universe registry
- [ ] Timeline is mathematically consistent
- [ ] Aging tick is applied and documented
- [ ] Every contradiction has a resolution route

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


- [ ] No entity appears with conflicting attributes across episodes
- [ ] Timeline dates are sequential and gap-consistent
- [ ] Aging tick document is updated
