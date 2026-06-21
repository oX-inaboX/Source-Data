---
name: dashboard-service
description: Dashboard Service skill. Use when working with dashboard service.
---

# Dashboard Service — Hermes Skill

## Purpose

Start, stop, and monitor the Pipeline Dashboard as a standalone background service.
The dashboard runs independently of Antigravity IDE and provides the REST API
that Hermes agents use for pipeline orchestration.

## Quick Start

```bash
# Direct daemon (no systemd needed):
python dashboard.py --no-browser --daemon

# Or via control script:
./dashboard-ctl.sh start
```

## Endpoints (once running)

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Web UI |
| GET | `/api/hermes/next-step` | Next pending step + context |
| POST | `/api/hermes/submit-output` | Agent submits completed output |
| POST | `/api/hermes/request-hitl` | Signal HITL gate ready |
| GET | `/api/hermes/hitl-status?gate_id=N` | Poll gate approval status |
| GET | `/api/hermes/pipeline-status` | Full pipeline state |
| POST | `/api/hermes/log` | Agent posts execution logs |
| POST | `/api/hermes/chat` | Chat with Jynx (NIM backend) |

## CLI Reference

```
python dashboard.py [OPTIONS]

--host HOST       Bind address (default: 0.0.0.0)
--port PORT       Server port (default: 8082)
--no-browser      Don't auto-open browser
--daemon          Fork to background
--pidfile PATH    PID file (default: studiofiles/dashboard.pid)
--logfile PATH    Log file (default: studiofiles/logs/dashboard.log in daemon mode)
```

## Persistent Service (systemd)

```bash
./dashboard-ctl.sh install   # Install + enable
./dashboard-ctl.sh start     # Start service
./dashboard-ctl.sh status    # Check
./dashboard-ctl.sh logs      # Tail logs
./dashboard-ctl.sh stop      # Stop
```

## Health Check

```bash
curl -s http://localhost:8082/api/hermes/pipeline-status | python -m json.tool
```



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
