---
name: repo-structure
description: Audits, flattens, and optimizes repository directory structures to maximize LLM context windows, prevent hallucinated paths, and ensure autonomous agents can navigate the codebase deterministically. Use when entering a new codebase, after a massive feature dump, or when an agent begins hallucinating paths. Triggers on "audit repo", "flatten structure", "organize codebase for AI", or "generate a repo map".
---

# Repo Structure

Evaluates and reorganizes a codebase's file tree and module boundaries specifically to optimize for an LLM's cognitive load. Because AI agents struggle with deep architectural context and have finite attention spans, this skill forces repositories into shallow, explicitly mapped, and modular states.

## How It Works

1. **Topological Scan:** Map the current directory structure (e.g., using `tree` or workspace search) to identify the depth of nesting and the distribution of files.
2. **Constraint Auditing:** Flag critical AI anti-patterns: folders nested deeper than 3-4 levels, files exceeding 300-500 lines, and cryptic file names (`utils/hlpr.js`).
3. **Flatten & Split (Refactoring):** Propose a concrete refactoring plan to bring components closer to the root, split "dumping ground" files into single-responsibility modules, and enforce absolute/alias imports.
4. **Context Generation:** Ensure a root-level `REPO_MAP.md` or `CONTEXT.md` is generated or updated to explicitly instruct future agents on where things live.

## When to Use

- Starting a new project
- After a massive feature dump
- When an agent begins hallucinating relative paths and dropping files in the wrong directories
- Before `context-engineering` when no `REPO_MAP.md` exists
- When the unslop scanner flags "Deep Nesting Slop" or "Mega-file Slop"

**Trigger Phrases:**

- "Audit my repo structure"
- "Flatten this project"
- "Organize this codebase for AI"
- "Fix my folder hierarchy"
- "Generate a repo map"

**When NOT to use:**

- You already have a current `REPO_MAP.md` and the tree has not changed
- The repository is a single-file script or tiny project (<10 files)

## Philosophy

- **Flat beats nested.** Deep hierarchies confuse LLM pathing logic.
- **Small files beat big files.** A 2,000-line file degrades an LLM's attention mechanism; a 200-line file keeps it sharp.
- **Explicit beats implicit.** An agent should never have to guess where database schemas live. It must be written in a central map.
- **Verbose beats cryptic.** File names must describe their exact contents so the AI doesn't have to spend tokens opening them just to see what they do.

## Process

### Phase 1: The Depth and Weight Audit

Scan the repository structure. Flag three categories:

**Inception Nesting:** Any folder path deeper than 3-4 levels from `src/` or `app/`.

```
BAD:  src/core/modules/ui/components/buttons/PrimaryButton.tsx
GOOD: src/components/PrimaryButton.tsx
```

**Mega-files:** Any file over 500 lines. Use line-count metrics:

```bash
find . -type f \( -name '*.py' -o -name '*.ts' -o -name '*.js' -o -name '*.go' \) \
  -not -path '*/.git/*' -not -path '*/node_modules/*' -not -path '*/.venv/*' \
  -exec awk 'END {if (NR > 500) print FILENAME": "NR" lines"}' {} \;
```

**Cryptic Naming:** Flag abbreviations that an AI might misinterpret.

| Cryptic | Descriptive |
|---|---|
| `mgr.py` | `manager.py` |
| `calc1.js` | `tax_calculator.js` |
| `hlpr.js` | `date_helpers.js` |
| `svc.ts` | `payment_service.ts` |
| `utils.js` | Split into `date_parsers.js`, `math_helpers.js`, `validation.js` |

### Phase 2: The Flattening Plan

Present the user with a specific reorganization plan. Do not auto-execute — present and wait for approval.

**Flatten:** Propose moving deeply nested files into domain-driven, shallow directories.

```
BEFORE:
src/core/modules/ui/components/buttons/PrimaryButton.tsx
src/core/modules/ui/components/forms/LoginForm.tsx

AFTER:
src/components/PrimaryButton.tsx
src/components/LoginForm.tsx
```

**Split:** Propose slicing mega-files into single-responsibility pieces.

```
BEFORE:
src/utils.js (1,200 lines)

AFTER:
src/utils/date_parsers.js
src/utils/math_helpers.js
src/utils/validation.js
src/utils/string_formatters.js
```

**Pathing:** Recommend replacing relative imports with absolute aliases.

```
BAD:  import { validate } from '../../../../utils/validation'
GOOD: import { validate } from '@/utils/validation'
```

### Phase 3: The Map Generation

Once the structure is approved and refactored, generate or update a root-level `REPO_MAP.md`. This file MUST contain:

```markdown
# REPO_MAP.md

Generated: [ISO timestamp]
Root: [absolute path]

## Directory Tree

```
src/
├── api/          → REST endpoints and middleware
├── components/   → Reusable UI components
├── models/       → Database models and schemas
├── services/     → Business logic layer
├── config/       → Environment and app configuration
└── tests/        → All test files (mirrors src/ structure)
```

## Directory Dictionary

| Directory | Purpose | Rules |
|---|---|---|
| `src/api/` | REST endpoints | One file per resource. No business logic here. |
| `src/models/` | Database models | One model per file. Schemas only, no queries. |
| `src/services/` | Business logic | Stateless functions. No direct DB access — use models. |
| `src/components/` | UI components | One component per file. Max 300 lines. |
| `src/config/` | Configuration | Env-based. No secrets in code. |

## Entry Points

- **Application:** src/index.ts
- **Tests:** src/tests/ (jest)
- **Config:** src/config/

## Dependency Flow

```
config → models → services → api → app
```

## Structural Rules

- No directory branch exceeds 4 levels of depth
- No file exceeds 500 lines
- No relative imports cross more than 2 directory boundaries
- All imports use absolute paths or aliases
```

## Anti-patterns to Avoid

- **Do not accept Enterprise Java-style nesting.** If you see `src/main/java/com/company/app/models/data/...`, recommend flattening it if the framework allows.
- **Do not ignore "Kitchen Sink" files.** Files named `common.js`, `helpers.py`, or `misc.ts` are immediate red flags. Demand they be categorized.
- **Do not use relative paths in your own code generation.** Always use absolute paths or aliases when writing imports.
- **Do not generate the map before the refactor.** Map the structure after it has been cleaned.
- **Do not auto-restructure.** Present recommendations and wait for approval. Never move files without the user's explicit directive.

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "I know this codebase already" | Your context window does not. `REPO_MAP.md` persists across sessions. |
| "The structure is fine, it's just big" | Big is the problem. Agents degrade on 500+ line files and 6+ level nesting. |
| "Restructuring will break imports" | That is why you present recommendations and wait for approval. Never auto-restructure. |
| "I'll just grep for what I need" | Grep finds text, not architecture. `REPO_MAP.md` gives you the dependency flow. |
| "The framework requires this nesting" | Check if it actually does. Most don't. Convention is not constraint. |

## Red Flags

- Agent starts writing code without knowing the directory structure
- Agent opens files by guessing paths
- Agent re-reads the same files across multiple sessions (no persistent map)
- `REPO_MAP.md` is stale (>1 week old or post-major-refactor)
- Any `../../..` in generated imports

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


Before declaring the repository structure optimized:

- [ ] No directory branch exceeds 4 levels of depth
- [ ] No script file exceeds 500 lines
- [ ] Cryptic file names have been renamed to verbose, descriptive names
- [ ] A `REPO_MAP.md` or equivalent context file exists in the root directory
- [ ] No relative imports cross more than two directory boundaries (`../../`)
- [ ] All directories with source code are represented in the map
- [ ] Entry points are identified
- [ ] Dependency flow is documented
