---
name: vault-migration
description: Migrate project files into the Hermes Obsidian vault — plan → approve → execute
---

# Vault Migration Skill

## Trigger Conditions

- User asks to migrate, copy, or put project files into the Obsidian vault
- User says "put all X files into the wiki"
- Any time a codebase or project directory is being integrated into the vault

## Key Principle

**Plan first, show full content, wait for approval, THEN execute. Never copy before user has signed off.**

This is the same approval-before-action rule from studio-scaffolding. The user has corrected this behavior before and will stop work if you create or copy anything before approval.

## Files to Always Skip

- .env, .env.example (credentials)
- requirements.txt (dev-only)
- .git/ directory (not vault content)
- __pycache__/, *.pyc, *.log

## Common Mistakes / Pitfalls

**Copying before approval.** User has stopped work before when files were created without prior review. Always present the full plan first.

**Overwriting existing entity files.** The vault may already have entities/studio1.md, grudgenudges.md, etc. Copy project README files to new names (e.g., studio1-gitignore.md) or under subdirectories (entities/general/, entities/grudgenudges/) instead of overwriting top-level entity files.

**Forgetting to create destination directories.** `cp` will fail if the target directory doesn't exist. Always mkdir -p before copying.

## Vault Directory Conventions (Reference)

Entities (top-level concepts): grudgenudges/, howwemet/, character-dna/, location-dna/, storyline-dna/, universe-timeline.md, production-floor.md

Concepts (process/theory): production-pipeline.md, content-inception.md, core/README.md, tools/README.md

Raw (source material): sops/ (ACTIVE/, EXAMPLE/, TEMPLATE/), articles/ (character-design/, filming/, marketing/), assets/pdf/



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
