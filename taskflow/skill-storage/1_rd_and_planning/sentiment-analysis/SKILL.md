---
name: sentiment-analysis
description: Comment sentiment, emotional response mapping, and audience psychology. Use when analyzing comment sections, detecting sentiment shifts, or mapping emotional responses.
---

# Sentiment Analysis

## Overview

Analyzes audience comments to detect sentiment, map emotional responses, and identify psychological patterns. Reads between the lines of what audiences say — the emotional truth behind the text.

## The Process

### Step 1: Comment Classification

Classify every comment by:
- **Sentiment**: Positive, neutral, negative, mixed
- **Emotion**: Amusement, anger, satisfaction, anticipation, empathy, disgust, surprise
- **Intensity**: 1 (mild) to 5 (extreme)
- **Topic**: What specific element is being discussed (character, plot, hook, payoff, production quality)

### Step 2: Sentiment Shift Detection

Track sentiment distribution over time. Flag if: positive sentiment drops >30% day-over-day, negative sentiment spikes >200%, a specific topic dominates >50% of comments, emotional intensity shifts by >1.5 points.

### Step 3: Psychological Pattern Mapping

Identify audience psychological patterns: what characters provoke what emotional responses, which moments generate the most intense reactions, what type of payoff produces the most satisfaction, what type of hook produces the most anticipation.

### Step 4: Flag Critical Signals

Escalate immediately: coordinated negative campaign, platform policy violation risk, content being misrepresented, toxicity spike, threat signals.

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
