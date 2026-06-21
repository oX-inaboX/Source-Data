---
name: hermes-skill-bundles
description: "Author, manage, and invoke Hermes skill bundles — YAML-based slash command aliases that load multiple skills at once. Use when creating bundles, troubleshooting bundle dispatch, or deciding between bundles vs individual skills vs quick commands."
version: 1.0.0
author: Jynx (session-derived)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [hermes, skills, bundles, slash-commands, workflow]
    related_skills: [hermes-agent, taskflow]
---

# Hermes Skill Bundles

## Overview

Skill bundles are YAML files that group several installed skills under a single slash command. When you type `/<bundle-name>`, every skill in the bundle loads into one combined user message. Bundles are aliases — they do not install skills, they just reference them.

Core principle: **A bundle is a task profile, not a random skill pile.**

## When to Use

- You always pair the same 2-6 skills for a recurring workflow.
- You want a shorter mental model than typing multiple `/skill` invocations.
- You want to ship a team-wide task profile via version-controlled YAML.
- You want to enforce sequencing rules or quality gates for a class of work.

## When NOT to Use

- One-off tasks — just load the skill you need.
- More than 6 skills — split into focused bundles.
- As a substitute for installing skills — bundles reference, never install.

## Quick Start

```bash
# Create a bundle
hermes bundles create backend-dev \
  --skill github-code-review \
  --skill test-driven-development \
  --skill github-pr-workflow \
  -d "Backend feature work: review, test, PR workflow" \
  -i "Always write failing tests first. Run tests until green."

# List bundles
hermes bundles list

# Inspect one bundle
hermes bundles show backend-dev

# Delete a bundle
hermes bundles delete backend-dev

# Re-scan after manual edits
hermes bundles reload
```

In chat:

```text
/bundles                         # list all installed bundles
/backend-dev refactor the auth middleware   # invoke a bundle
```

## YAML Schema

Bundles live at `~/.hermes/skill-bundles/<slug>.yaml` (profile-aware under `HERMES_HOME`).

```yaml
name: backend-dev
description: Backend feature work — review, test, PR workflow.
skills:
  - github-code-review
  - test-driven-development
  - github-pr-workflow
instruction: |
  Always start with failing tests.
  Fix one thing at a time.
  Run tests 3 consecutive times before reporting done.
```

Fields:

| Field | Required | Description |
|-------|----------|-------------|
| `name` | No (defaults to filename stem) | Display name. Normalized to slug: `Backend Dev` → `/backend-dev`. |
| `description` | No | Shown by `/bundles` and `hermes bundles list`. |
| `skills` | **Yes** | Skill names or paths, same identifiers used with `/<skill-name>`. |
| `instruction` | No | Extra guidance prepended to loaded skill content. |

Slug normalization: spaces/underscores → hyphens, lowercase, invalid chars removed, repeated hyphens collapsed.

## Dispatch Behavior

- Bundles take precedence over individual skills when slugs collide.
- Missing skills are skipped (not fatal) — agent gets a note listing what was skipped.
- Bundles work in CLI, TUI, dashboard chat, and all gateway platforms (Telegram, Discord, Slack…).
- Bundles do not invalidate prompt cache — they generate a fresh user message at invocation time.
- Dispatch order: quick commands → bundles → individual skills → built-in commands.

## Platform Access Control

On platforms with `user_allowed_commands` (Telegram, Discord, Slack, Matrix…), bundle names must be listed for regular users to invoke them. Admins get all commands automatically.

## Bundles vs Quick Commands

| | Bundles | Quick Commands |
|--|---------|----------------|
| What they do | Load multiple skills | Run a shell command or alias another slash command |
| Config location | `~/.hermes/skill-bundles/<slug>.yaml` | `quick_commands:` in `config.yaml` |
| Use case | Task profiles with skill context | Shortcuts, aliases, one-liners |

Example quick command alias for a bundle:

```yaml
quick_commands:
  bd:
    type: alias
    target: /backend-dev
```

## Common Pitfalls

- **Bundle not found**: Run `hermes bundles list` to verify the file exists and the slug is correct.
- **Skills skipped**: Install or fix the referenced skill names. Bundles never install skills themselves.
- **YAML invalid**: Hermes logs a warning and skips the bundle. Check syntax with `hermes bundles show <name>`.
- **Empty skills list**: A bundle with no `skills` key or an empty list is skipped.
- **Name collision**: If a bundle and skill share a slug, the bundle wins. This is intentional.
- **Messaging platform blocked**: Add bundle names to `user_allowed_commands` in gateway config.

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


After creating or editing a bundle:

```bash
hermes bundles list                    # confirm it appears
hermes bundles show <name>             # verify YAML parsed correctly
/bundles                               # check in-chat listing
/<bundle-name> test the bundle         # invoke and confirm skills load
```

## Reference

For the full YAML schema, CLI subcommand reference, and source-level behavior details, see `references/bundle-spec.md`.
