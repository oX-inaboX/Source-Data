---
name: sentiment-analysis
description: Comment sentiment, emotional response mapping, and audience psychology. Use when analyzing comment sections, detecting sentiment shifts, or mapping emotional responses.
---

# Sentiment Analysis

## Overview

Analyzes audience comments to detect sentiment, map emotional responses, and identify psychological patterns. Reads between the lines of what audiences say — the emotional truth behind the text.

## Quality Gates

- [ ] Every classified comment has sentiment, emotion, intensity, and topic
- [ ] Sentiment shifts >30% are flagged with evidence
- [ ] Psychological patterns are evidence-backed (cite specific comments)
- [ ] Critical signals are escalated with specific evidence

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


- [ ] At least 50 comments classified per platform
- [ ] Sentiment distribution tracked day-over-day
- [ ] At least 3 psychological patterns identified and evidenced

