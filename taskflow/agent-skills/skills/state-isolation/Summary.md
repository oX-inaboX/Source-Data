# Summary: state-isolation

## What it does
Enforces the Whiteboard Architecture Constraint using a hardcoded production/staging branch model. Syncs from `staging`, cuts a unique `agent-task-$RANDOM` branch for every task, and opens a PR targeting `staging`. `production` is sacred — nobody touches it ever.

## When to use it
Immediately after planning and before any code writes. Triggered by the taskflow orchestrator during the PREP phase.

## Hardcoded Branch Model
- `production` — Sacred. Read-only. No commits, merges, rebases, or force-pushes ever.
- `staging` — Integration branch. No direct work. Only a merge target via PR.
- `agent-task-$RANDOM` — Unique ephemeral branch per task. Always branched off `staging`.

## Process Summary
1. Health check (git status)
2. Sync staging (git pull origin staging)
3. Cut unique branch (git checkout -b agent-task-$RANDOM)
4. Work + commit (git add . && git commit)
5. Keep fresh (git merge origin/staging)
6. Push (git push origin HEAD)
7. Open PR (gh pr create --base staging)

## Bundle list
Included in matching architectural bundles.
