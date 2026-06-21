---
name: github-workflows
description: Complete GitHub workflow: auth, repos, issues, PRs, code review, codebase analysis. Use when working with GitHub in any capacity.
---

# GitHub Workflows

## Auth Setup

```bash
gh auth status 2>/dev/null && echo "gh ready" || echo "use git-only"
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
