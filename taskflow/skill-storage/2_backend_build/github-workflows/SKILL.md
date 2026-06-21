---
name: github-workflows
description: "Complete GitHub workflow: auth, repos, issues, PRs, code review, codebase analysis. Use when working with GitHub in any capacity."
version: 2.0.0
author: Hermes Agent (consolidated from github-auth, github-repo-management, github-issues, github-code-review, github-pr-workflow, codebase-inspection)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [GitHub, Git, Workflow, PRs, Issues, Code-Review, Repositories, Authentication]
---

# GitHub Workflows

Complete GitHub workflow — auth, repos, issues, PRs, code review, and codebase analysis. Each section shows `gh` CLI first, then `git` + `curl` fallback.

## Auth Setup

```bash
gh auth status 2>/dev/null && echo "gh ready" || echo "use git-only"
```

### Git-Only Auth
1. Token: https://github.com/settings/tokens (scopes: `repo`, `workflow`, `read:org`)
2. `git config --global credential.helper store`
3. Test: `git ls-remote https://github.com/<user>/<repo>.git`

### SSH Auth
```bash
ssh-keygen -t ed25519 -C "email" -f ~/.ssh/id_ed25519 -N ""
# Add key at https://github.com/settings/keys
git config --global url."git@github.com:".insteadOf "https://github.com/"
```

### gh CLI Auth
```bash
gh auth login                    # interactive
echo "<TOKEN>" | gh auth login --with-token  # headless
```

## Repository Management

```bash
# Clone
git clone https://github.com/owner/repo.git
gh repo clone owner/repo

# Create
gh repo create my-project --public --clone

# Fork + sync
gh repo fork owner/repo --clone
git fetch upstream && git checkout staging && git merge upstream/staging && git push origin staging

# Releases
gh release create v1.0.0 --title "v1.0.0" --generate-notes

# Secrets
gh secret set API_KEY --body "value"
```

Extract owner/repo from remote: `git remote get-url origin | sed -E 's|.*github\.com[:/]||; s|\.git$||'`

## Issues

```bash
gh issue list --state open --label "bug"
gh issue create --title "Bug: ..." --body "..." --label "bug"
gh issue edit 42 --add-label "priority:high" --add-assignee username
gh issue comment 42 --body "Working on it."
gh issue close 42
```

**Triage workflow:** List untriaged → read/categorize → label/priority/assign → comment.

## Pull Requests

```bash
# Create
git checkout -b feat/description
git add . && git commit -m "feat: description"
git push -u origin HEAD
gh pr create --title "feat: description" --body "Summary\n\nCloses #42"

# CI
gh pr checks --watch

# Merge
gh pr merge --squash --delete-branch
```

**Auto-fix CI loop:** Check status → read failure logs → fix code → push → re-check (up to 3 attempts).

## Code Review

### Local Changes
```bash
git diff main...HEAD --stat
git diff main...HEAD
git diff main...HEAD | grep -n "print\|console.log\|TODO\|FIXME\|password\|secret"
```

### PR Review
```bash
gh pr view 123
gh pr diff 123
git fetch origin pull/123/head:pr-123 && git checkout pr-123
gh pr review 123 --approve --body "LGTM"
gh pr review 123 --request-changes --body "See inline comments."
```

**Review checklist:** Correctness → Security → Code Quality → Testing → Performance → Documentation

## Codebase Inspection (pygount)

```bash
pip install --break-system-packages pygount 2>/dev/null || pip install pygount
pygount --format=summary --folders-to-skip=".git,node_modules,venv,.venv,__pycache__,.cache,dist,build" .
```

**Always exclude** `.git`, `node_modules`, `venv` — otherwise pygount hangs on dependency trees.

## Quick Reference

| Action | gh | git + curl |
|--------|-----|-----------|
| Clone | `gh repo clone o/r` | `git clone https://github.com/o/r.git` |
| Create repo | `gh repo create name --public` | `curl POST /user/repos` |
| Fork | `gh repo fork o/r` | `curl POST /repos/o/r/forks` |
| List issues | `gh issue list` | `curl GET /repos/o/r/issues` |
| Create PR | `gh pr create ...` | `curl POST /repos/o/r/pulls` |
| Merge | `gh pr merge --squash` | `curl PUT /repos/o/r/pulls/N/merge` |
| Review | `gh pr review N --approve` | `curl POST /repos/o/r/pulls/N/reviews` |


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
