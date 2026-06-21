---
name: platform-scheduling
description: Multi-platform posting via Postiz/APIs. Every post is scheduled, verified, and logged. Use when scheduling social media posts across platforms.
---

# Platform Scheduling

## Overview

Manages multi-platform post scheduling via Postiz and platform APIs. Every post must be scheduled, then verified live, then logged. No post goes out without a record. No post goes to the wrong platform.

## Quality Gates

- [ ] Every post is verified live after scheduling
- [ ] Every post is logged with platform URL and timestamps
- [ ] No posts to wrong platforms
- [ ] Rate limits are respected with buffer

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


- [ ] Distribution log has all required fields per post
- [ ] At least one post verified live per platform
- [ ] No rate limit violations in schedule

