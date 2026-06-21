---
name: community-response
description: Audience engagement, comment moderation, and crisis flagging. Use when responding to comments, moderating communities, or detecting engagement crises.
---

# Community Response

## Overview

Manages direct audience engagement — responding to comments, moderating discussions, and flagging crises. Every response must sound like a human who belongs to the channel, not a bot that was told to be friendly.

## The Process

### Step 1: Apply Channel Voice

Every response must use the channel's specific voice patterns. Grudge Nudges: deadpan, sharp, complicit. How We Met: warm, curious, invested. Never default to generic: "Thanks for watching!" signals bot to the audience.

### Step 2: Triage by Value

- **Advocates** (positive, community-building): Respond within 2 hours with channel voice. Reward advocacy.
- **Questions** (specific, answerable): Answer or tease. Unanswered questions are lost engagement.
- **Critics** (specific, constructive): Acknowledge. Don't argue. Don't ignore.
- **Trolls** (bad faith, disruptive): Do not engage. Flag, hide, or remove per platform policy.

### Step 3: Crisis Detection

Flag immediately if: coordinated attack detected, sentiment shift >30% in one day, platform policy issue, content being taken out of context, threat or harassment against cast/crew.

### Step 4: Documentation

Log every response: comment ID, response text, response time, engagement outcome (reply, like, follow). This becomes the community engagement dataset for sentiment analysis.

## Quality Gates

- [ ] Every response matches channel voice (verifiable against voice guide)
- [ ] High-value responses within 2 hours
- [ ] No generic responses
- [ ] Crisis signals flagged within 30 minutes of detection
- [ ] All responses logged

## Banned Response Patterns

- "Thanks for watching!"
- "Great comment!"
- "We appreciate your support!"
- "❤️🙏" (emoji-only)
- Any response that could be copy-pasted to a different comment without change

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


- [ ] Spot-check 10 responses: all pass channel voice test
- [ ] No generic patterns present
- [ ] Response log is complete and timestamped
