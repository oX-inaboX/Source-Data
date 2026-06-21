---
name: state-isolation
description: Enforces the Whiteboard Architecture Constraint by isolating the local workspace. Cleans the tree, syncs the remote source of truth, and cuts a safe isolated feature branch before active engineering begins. Use immediately after planning and right before writing or modifying any code in any repository.
---

# State Isolation

## Overview

When utilizing autonomous agents to build or refactor infrastructure, treating the local file system as the definitive "source of truth" is a massive liability. If an agent hallucinates, truncates a critical file, or introduces regressions, and the local drive is the only copy, the code is gone.

This skill operationalizes the **Whiteboard Rule** across any repository:

1. **Local Machine:** A temporary, volatile whiteboard. You write, scratch out, and rewrite here safely.
2. **Remote Repositories:** The immutable sources of truth.
3. **The Sandbox:** No work ever happens on `production` or `staging`.

## Hardcoded Branch Model (Non-Negotiable)

This repository uses exactly two long-lived branches:

| Branch | Role | Rule |
|--------|------|------|
| `production` | Stable, deployment-ready code. Final releases only. | **NOBODY touches it. Ever.** No commits, no merges, no rebases, no force-pushes. Read-only. |
| `staging` | The baseline source of truth for features currently in progress. All completed work is merged here for testing before promotion to production. | **No work is ever done directly on staging.** It is only a merge target. |

**Agent workflow:** Every agent always pulls the latest `staging` and creates its own unique ephemeral branch. No exceptions, no risk gauge, no shortcut.

## When to Use

- The task has been fully planned (`planning-and-task-breakdown` is complete) and you are preparing to implement the first slice of code.
- You are transitioning between two completely different tasks or contexts in the same session.
- The user explicitly asks to "start fresh," "wipe the whiteboard," or "spin up a new feature."

**When NOT to use:**

- During ideation, specification, or planning phases (no code is being written yet).
- If you are already actively iterating in an isolated branch and just need to run a test or write a downstream function.
- If the user explicitly asks you to evaluate code *without* modifying it.

## Loading Constraints

This skill requires execution privileges in the user's terminal/shell to run git commands. If terminal execution is disabled, output the exact commands for the user to run manually and **WAIT** for them to paste the successful terminal output before proceeding.

## The Process

### Step 1: Workspace Health Check

Before creating new branches, ensure you aren't going to overwrite or lose uncommitted work.

```bash
git status
```

**Condition A: Clean Working Tree.**
If the output says "nothing to commit, working tree clean," proceed to Step 2.

**Condition B: Dirty Working Tree.**
If there are modified or untracked files, **STOP**. Do not stash or commit silently. Surface the issue:

> "Your local whiteboard has uncommitted changes. Should I git stash them, commit them as a WIP, or discard them before we isolate the new task?"

Wait for the user's explicit directive before proceeding.

### Step 2: Remote Synchronization — Sync from Staging

Ensure you start from the absolute latest `staging` code:

```bash
git checkout staging
git pull origin staging
```

Also fetch `production` for local reference only (never check it out):

```bash
git fetch origin production
```

### Step 3: Cut a Unique Sandbox Branch

Create a completely unique branch for this specific run. No two runs share a branch.

```bash
git checkout -b agent-task-$RANDOM
```

**Gate check — verify isolation:**

```bash
git branch --show-current
```

If the output is `production` or `staging`, **STOP immediately.** You have violated the hardcoded branch model. Do not proceed.

### Step 4: Perform the Work

The agent does its work safely in its isolated sandbox. No other agent can overwrite it.

### Step 5: Stage and Commit

```bash
git add .
git commit -m "feat: agent automated update"
```

Use conventional commit prefixes appropriate to the change (`feat:`, `fix:`, `refactor:`, `chore:`, `docs:`). Describe the actual work performed.

### Step 6: Keep Fresh — Rebase onto Latest Staging

Before pushing, pull the latest `staging` and merge it into the feature branch to resolve conflicts locally:

```bash
git fetch origin staging
git merge origin/staging
```

If conflicts arise, resolve them now. Do not push a branch that diverges from `staging` without resolution.

### Step 7: Push to Remote

Push the unique branch to GitHub. This **never** pushes directly to `staging` or `production`:

```bash
git push origin HEAD
```

### Step 8: Open a Pull Request Targeting Staging

```bash
gh pr create --base staging --title "<conventional-commit-prefix>: <description>" --body "## Summary

<description of changes made by this agent>

## Agent

- Branch: agent-task-$RANDOM
- Model: <model name>
"
```

The PR targets `staging`. It is ready for human review, CI validation, and merge.

### Step 9: Context Reset

Announce to the user that the whiteboard is isolated, the work has been committed, pushed, and a PR has been opened. The isolated branch is still checked out for any follow-up changes.

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "I just need to make one quick hotfix, I'll do it on staging directly to save time." | `staging` is an integration branch, not a workspace. Cut a branch. It takes 5 seconds. |
| "I can just push this tiny config change to production, nobody will notice." | **Never.** Production is sacred. Not even a one-character whitespace change. |
| "I'll just merge my branch into staging myself, it's ready." | Merges to `staging` happen via the PR workflow. Do not merge autonomously unless explicitly instructed. |
| "I'll skip the keep-fresh merge — there won't be conflicts." | "There won't be" is a failure condition. The merge takes seconds and guarantees zero push conflicts. |
| "I'll skip pulling staging because it's probably up to date." | "Probably" is a failure condition. Pulling takes milliseconds and guarantees zero baseline conflicts. |
| "I'll just git stash the dirty files so I don't bother the user." | Never mutate the user's uncommitted state silently. If you stash it without telling them, they will think they lost their work. Always ask. |
| "I can't run terminal commands, so I'll just skip this step." | If you lack terminal tool access, halt and instruct the user to run the commands manually. Do not proceed to `incremental-implementation` without proof of isolation. |

## Red Flags

- The agent begins modifying files while `git branch --show-current` outputs `production` or `staging`. **CRITICAL VIOLATION.**
- The agent commits, merges, rebases, or pushes to `production`. **CRITICAL VIOLATION.**
- The agent commits directly to `staging`. **CRITICAL VIOLATION.**
- The agent pushes `staging` or `production` to the remote. **CRITICAL VIOLATION.**
- The agent skips the remote sync (`git pull origin staging`) and works off an outdated local commit.
- The agent skips branching entirely and begins coding on whatever branch happens to be checked out.
- The agent opens a PR with `--base production`. PRs must target `staging` only.
- The agent skips the keep-fresh merge (Step 6) and pushes a branch that creates conflicts in the PR.
- The agent encounters a dirty `git status` and attempts a destructive action (`git reset --hard` or `git checkout -f`) without explicit user permission.
- Proceeding to Build phase without explicit confirmation that State Isolation was successful.

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

After applying state-isolation:

- [ ] A terminal command was executed to check `git status`.
- [ ] If the tree was dirty, the agent paused and asked the user how to handle it.
- [ ] The agent synchronized with `staging` (`git checkout staging && git pull origin staging`).
- [ ] `production` was fetched for local reference but never checked out as a working branch.
- [ ] A unique branch was created from `staging` (`git checkout -b agent-task-$RANDOM`).
- [ ] `git branch --show-current` outputs the new branch name — and it is **NOT** `production` or `staging`.
- [ ] Work was staged and committed (`git add . && git commit -m "feat: ..."`).
- [ ] The branch was kept fresh against `staging` (`git fetch origin staging && git merge origin/staging`).
- [ ] The branch was pushed to remote (`git push origin HEAD`).
- [ ] A PR targeting `staging` was opened (`gh pr create --base staging --title "..." --body "..."`).
- [ ] The agent confirmed the environment is isolated before loading the `incremental-implementation` skill.
