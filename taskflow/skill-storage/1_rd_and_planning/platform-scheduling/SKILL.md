---
name: platform-scheduling
description: Multi-platform posting via Postiz/APIs. Every post is scheduled, verified, and logged. Use when scheduling social media posts across platforms.
---

# Platform Scheduling

## Overview

Manages multi-platform post scheduling via Postiz and platform APIs. Every post must be scheduled, then verified live, then logged. No post goes out without a record. No post goes to the wrong platform.

## The Process

### Step 1: Schedule the Post

For each post: platform, date, time (with timezone), asset path, caption, hashtags, visibility settings. Schedule through Postiz or platform API.

### Step 2: Verify Live

After the scheduled time, verify: the post is visible on the platform, the URL resolves, the asset is playable, the caption is correct, hashtags are active.

### Step 3: Log the Event

Record: post ID, platform URL, timestamp (scheduled + actual), asset hash, caption text, hashtags used. This is the audit trail.

### Step 4: Rate Limit Compliance

Respect platform rate limits: no more than the platform's allowed posts per hour/day. Schedule with buffer time between posts.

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
