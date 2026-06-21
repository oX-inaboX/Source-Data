---
name: pipedash
description: Dashboard diagnostics — startup, API contract, integration, and smoke tests for the G11M pipeline dashboard. Use when the dashboard is down, sluggish, returning wrong data, or after making changes to dashboard/server.py, pipeline/shared.py, dna/, or frontend assets.
---

# Pipedash: Dashboard Test Suite

## Overview

Runs a battery of tests against the pipeline dashboard to verify it starts correctly, serves accurate data for all 5 pipeline stages, and survives under load. Every test targets a specific failure mode observed in production.

The suite starts isolated dashboard instances on non-conflicting ports (18080-18084), exercises all endpoints, validates response shape, and shuts down cleanly. Nothing is written to disk. No production data is modified.

## When to Use

- After any change to `dashboard/server.py`, `pipeline/shared.py`, `dna/__init__.py`, or dashboard frontend
- When the dashboard is down, returning stale data, or stages appear incomplete
- As a pre-merge quality gate before pushing dashboard changes
- After adding new stages, phases, or API endpoints

## Test Suite

| Test File | What It Covers | Runtime |
|-----------|----------------|---------|
| `test_dashboard_startup.py` | Server boot, healthz, all 5 stage states, autorun, hermes endpoints | 5s |
| `test_dashboard_api.py` | API contract validation — step/phase/gate structure, cache integrity | 3s |
| `test_dashboard_integration.py` | Control file parsing, file_index building, Stage3 service import, load resilience | 5s |
| `test_dashboard_smoke.sh` | One-shot shell smoke: start → healthz → all stages → stop | 3s |

## Quick Start

```bash
python -m pytest skills/pipedash/tests/ -v

bash skills/pipedash/tests/test_dashboard_smoke.sh

python -m pytest tests/ skills/pipedash/tests/ -v
```

## Design

Tests start a dashboard server on a non-conflicting port, run assertions against HTTP endpoints, and shut down cleanly. All tests are idempotent. The smoke test uses a 5-second timeout to catch hangs. Integration tests use `sys.path.insert` for module resolution (matching existing test patterns in `tests/`). API tests validate response shape — null phases, empty steps, missing file_index are all failures.

### Failure Modes Covered

1. **Dashboard won't start** — `ModuleNotFoundError` from missing sys.path
2. **Wrong stage data** — Stage 2 returning Stage 1 steps
3. **Null phases** — `parse_control_file` returning phases without `id`/`steps`
4. **Stage 4 served Stage 3 data** — `loadData` fallthrough bug in frontend
5. **Cache serving stale data** — 2-second TTL not working
6. **Stage 3 service import fails** — `ModuleNotFoundError` from DNA restructuring
7. **Dashboard hangs under load** — Rapid polling resilience (50 requests/5s)

## Process

### Step 1: Run the Full Suite

```bash
python -m pytest skills/pipedash/tests/ -v
```

All 61 tests must pass. Any failure indicates a regression.

### Step 2: Diagnose Failures

Read failing test output. Root causes fall into three buckets:

- **Startup failure** — Dashboard can't boot. Check `sys.path`, missing imports, port conflicts.
- **Data shape failure** — Steps/phases/gates malformed. Check `parse_control_file`, `build_file_index`, control file format.
- **Performance failure** — Timeouts or load failures. Check `_state_compute_loop`, cache TTL, thread health.

### Step 3: Fix and Re-test

Fix the root cause, re-run the specific failing test, then the full suite.

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] `python -m pytest skills/pipedash/tests/ -v` — 61 passed
- [ ] `bash skills/pipedash/tests/test_dashboard_smoke.sh` — 12 passed, 0 failed
- [ ] All 5 stage states return distinct, non-empty data
- [ ] Dashboard starts without PYTHONPATH set
- [ ] Stage 3 service imports and initializes
- [ ] Rapid polling (50 req/5s) produces no errors
