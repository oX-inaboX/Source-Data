---
name: performance-analytics
description: View counts, retention, CTR, share rates, and daily telemetry. Use when scraping performance data, producing daily analytics, or detecting anomalies.
---

# Performance Analytics

## Overview

Collects and analyzes performance metrics from all active platforms. Produces daily telemetry JSON with platform-specific metrics, trend detection, and benchmark comparisons.

## The Process

### Step 1: Daily Metric Collection

For each active platform, collect: views, watch time, retention rate, CTR, share count, comment count, save count, follower delta. Every number must cite its source.

### Step 2: Trend Detection

Compare today's metrics against: yesterday, 7-day rolling average, channel historical benchmark, platform category average. Flag any metric that deviates >20% from expected range.

### Step 3: Anomaly Flagging

Flag immediately if: sudden spike or drop (>50% change in 24 hours), platform distribution anomaly, retention crash at a specific timestamp, unusual geographic distribution.

### Step 4: Produce Daily Telemetry JSON

Output structured JSON with all metrics, comparisons, anomalies, and trend direction arrows. No prose unless explaining an anomaly.

## Quality Gates

- [ ] All numbers cite source and collection method
- [ ] Every metric compared against at least one benchmark
- [ ] Anomalies are flagged with specific deviation percentages
- [ ] Daily telemetry JSON is valid and complete

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


- [ ] At least 3 platform-specific metrics per platform
- [ ] Benchmark comparisons present for each metric category
- [ ] Anomaly detection thresholds documented
