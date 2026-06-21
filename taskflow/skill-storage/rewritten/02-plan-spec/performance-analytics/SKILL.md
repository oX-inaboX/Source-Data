---
name: performance-analytics
description: View counts, retention, CTR, share rates, and daily telemetry. Use when scraping performance data, producing daily analytics, or detecting anomalies.
---

# Performance Analytics

## Overview

Collects and analyzes performance metrics from all active platforms. Produces daily telemetry JSON with platform-specific metrics, trend detection, and benchmark comparisons.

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

