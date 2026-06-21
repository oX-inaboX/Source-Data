---
name: vault-migration
description: Migrate project files into the Hermes Obsidian vault — plan → approve → execute
triggers:
  - migrate project files to the wiki/vault
  - put all project X files into the vault
  - copy project files into Obsidian
version: 1.0
owner: ox
last_updated: 2026-05-09
---

# Vault Migration Skill

## Trigger Conditions
- User asks to migrate, copy, or put project files into the Obsidian vault
- User says "put all X files into the wiki"
- Any time a codebase or project directory is being integrated into the vault

## Key Principle

**Plan first, show full content, wait for approval, THEN execute. Never copy before user has signed off.**

This is the same approval-before-action rule from studio-scaffolding. The user has corrected this behavior before and will stop work if you create or copy anything before approval.

## Process

### Step 1: Explore Source and Target
- List all files in the source directory (exclude .git, .env*, requirements.txt, __pycache__, *.pyc)
- List the current vault structure to understand what already exists
- Identify pre-existing vault files that should not be overwritten (entities/studio1.md, concepts/production-pipeline.md, etc.)

### Step 2: Propose Migration Plan
Present to the user:
- Full directory mapping: source path → vault destination path for every file
- Any files that will be skipped (credentials, dev-only files)
- New vault subdirectories that will be created
- Total file count
- Confirmation that existing vault files will not be overwritten

### Step 3: Wait for Approval
User must explicitly approve before any file operations. If user requests changes, update the plan and re-present.

### Step 4: Create Vault Directories
Create all needed subdirectories in the vault first:
```bash
mkdir -p \
  /home/ox/Work/Hermes/entities/character-dna \
  /home/ox/Work/Hermes/entities/grudgenudges \
  /home/ox/Work/Hermes/raw/sops/templates \
  # ... etc
```

### Step 5: Copy Files
Use `cp` with absolute paths. Group by destination to minimize commands:
- SOPs → raw/sops/
- Research → raw/articles/{category}/
- Channel files → entities/{channel}/
- DNA templates → entities/{dna-type}/
- PDFs/ODTs → raw/assets/pdf/

### Step 6: Verify
Run `find` on the vault to confirm all files landed in the right places.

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

## See Also

- [[studio-scaffolding]] — approval-before-build principle applies here too
- [[obsidian]] — vault structure and wikilink conventions


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
