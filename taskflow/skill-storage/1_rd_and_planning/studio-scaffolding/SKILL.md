---
name: studio-scaffolding
description: Scaffold new Hodgeywood Studios projects and GitHub repos — structure approval → build → push
triggers:
  - create a new studio project or repo
  - propose a new file directory structure
  - set up a new channel in the studio
  - connect local project to GitHub
version: 1.0
owner: ox
last_updated: 2026-05-08
---

# Studio Scaffolding Skill

## Trigger Conditions
- User asks to create a new studio project (repo, folder structure)
- User wants a new channel scaffolded
- User asks to connect a local project to GitHub
- Any time a file tree/structure is being planned before building

## Key Principle

**Show structure, get approval, THEN build. Never create files or repos before the user has signed off.**

The user's approval is on the structure — once it's committed to disk, it's harder to reshape. Present the full proposed tree before running a single `mkdir` or `gh repo create`.

## Standard Repo Structure (Hodgeywood Studios)

```
/home/ox/Projects/studio1/        # or new repo name
├── core/
│   ├── agents/
│   └── pipeline/
├── tools/
│   ├── video/
│   ├── audio/
│   └── data/
├── studiofiles/
│   ├── sops/         # ACTIVE, ARCHIVE, EXAMPLE, TEMPLATE, SOP-INDEX.md
│   └── logs/
└── projects/
    ├── general/
    │   ├── character-dna/
    │   └── trait-library/
    └── channels/
        ├── grudgenudges/
        │   ├── CHANNEL-DNA.md
        │   ├── rubric.md
        │   ├── prompts/
        │   ├── seeds/
        │   ├── screenplays/drafts/
        │   ├── gen-plays/drafts/
        │   └── assets/{raw,exports}/
        └── howwemet/
            └── (same structure)
```

## Process — New Repo

**Step 1: Get repo name and visibility**
Ask user before creating. If repo already exists on GitHub, ask to clone it instead of creating new.

**Step 2: Propose file tree**
Present the full directory tree in plain text. Include all README files and key configs. Do not create anything on disk yet.

**Step 3: Wait for approval**
User says "approve" or requests changes. If changes: update tree, re-present. Only proceed on explicit approval.

**Step 4: Create directories and base files**
Use `mkdir -p` for all dirs in one command. Write base files (README, .gitignore, .env.example, requirements.txt, placeholder READMEs per section) before any Git operations.

**Step 5: Migrate existing content if applicable**
If moving content from another folder (e.g., Jynx/ → studio1/), copy explicitly, don't move — until user approves the migration plan.

**Step 6: Git init and push**
```
git init
git config init.defaultBranch main
git add -A
git commit -m "Initial structure"
git remote add origin https://github.com/oX-inaboX/{repo-name}.git
git push -u origin main
```
Always use `main` as default branch. Set it before first commit.

## Process — New Channel

**Step 1: Propose channel tree under projects/channels/**
Follow the same structure as grudgenudges: CHANNEL-DNA.md, rubric.md, prompts/, seeds/, screenplays/drafts/, gen-plays/drafts/, assets/{raw,exports}/.

**Step 2: Get approval before creating directories**

**Step 3: Create scaffold, update repo, push**

## GitHub Patterns

- Private repo unless user specifies public
- Repo URL format: `https://github.com/oX-inaboX/{repo-name}.git`
- Account: `oX-inaboX` (confirmed from `gh auth status`)
- Token scope: `repo` covers private repo access

## Required .gitignore for Studio Projects

```
# Ignore all assets and local config
**/assets/
**/raw/
**/exports/
.env
*.log
__pycache__/
*.pyc
.DS_Store
```

## Common Mistakes / Pitfalls

**Creating repo before naming it.** Always confirm name and private/public before `gh repo create`. If repo already exists, `gh repo clone` instead — not create.

**Building before approval.** Show the tree first. One `mkdir` before approval = workflow stop from user. Present tree, wait for "approve", then build.

**Using master branch.** Set `git config init.defaultBranch main` before first commit to avoid the master→main rename later.

**Not setting default branch before git push.** `git branch -m master main` needed if you committed before renaming.

**Forgetting .gitignore before first commit.** Assets folders (raw, exports) get created empty — git will track them as empty dirs. Add .gitignore first or touch a placeholder.

## After Scaffolding

- Update memory with repo location and any non-standard conventions used
- If SOP was created for this scaffold, the SOP-INDEX.md path is now `/home/ox/Projects/studio1/studiofiles/sops/`
- SOP key files path updated in sop-authoring skill — always check before drafting new SOPs


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
