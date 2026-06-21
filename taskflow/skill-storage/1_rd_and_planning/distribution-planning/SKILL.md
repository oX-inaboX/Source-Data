---
name: distribution-planning
description: Posting schedules, platform targeting, and format optimization. Right content, right platform, right time. Use when creating distribution schedules, platform targeting matrices, or payload specs.
---

# Distribution Planning

## Overview

Determines what goes where, when, and why. Considers platform algorithm behavior, audience timezone distribution, and format optimization. A distribution plan without timezone-justified posting times is a wishlist, not a plan.

## The Process

### Step 1: Audience Timezone Map

Identify the primary audience timezone(s). Every posting time must be justified against audience peak hours for that specific platform. No "post at 12pm" without "because the primary audience (US East Coast, 25-34) peaks on TikTok between 11am-1pm EST on weekdays."

### Step 2: Platform-Specific Scheduling

Each platform has different optimal windows:
- TikTok: 11am-1pm, 7pm-9pm (local audience time)
- YouTube Shorts: 12pm-3pm (algorithm ramp), 6pm-9pm (viewer peak)
- Instagram Reels: 11am-1pm, 7pm-9pm (feed + Reels tab)
- Facebook: 1pm-4pm (mid-roll watch time)
- X/Twitter: 8am-10am, 12pm-2pm, 5pm-7pm

### Step 3: Build the Distribution Payload

For each scheduled post: platform, post time (with timezone), asset path, caption text, hashtags, expected metrics, and verification method (confirm live after posting).

## Quality Gates

- [ ] Every posting time has timezone and audience justification
- [ ] Post spacing prevents platform cannibalization (no two posts within 2 hours on same platform)
- [ ] Every post has a verification method
- [ ] Format matches platform specs

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


- [ ] At least 3 platform-specific peak hour justifications
- [ ] No consecutive posts on same platform within 2 hours
- [ ] All times include timezone
