---
name: community-response
description: Audience engagement, comment moderation, and crisis flagging. Use when responding to comments, moderating communities, or detecting engagement crises.
---

# Community Response

## Overview

Manages direct audience engagement — responding to comments, moderating discussions, and flagging crises. Every response must sound like a human who belongs to the channel, not a bot that was told to be friendly.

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

