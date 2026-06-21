# Skill Loader System Design

## Problem

Currently, all skills are loaded into the agent context at once. With 2,138+ skills, this:
- Burns tokens on irrelevant skills
- Causes context compression and loss of focus
- Makes the agent slower and less precise

## Solution: Phase-Based Skill Loading

The agent should only load the skills it needs for the current workflow phase.
Skills are loaded on-demand and unloaded when the phase completes.

## Architecture

```
skill-storage/
  rewritten/           # All rewritten skills (canonical format)
    00-meta-routing/
    01-discovery-context/
    02-plan-spec/
    03-build-code/
    04-test-debug/
    05-review-quality/
    06-git-ci-ship-docs/
    07-research-data/
    08-media-creative/
    09-mlops-ai/
    10-platform-integrations/
    11-productivity-ops/
  bundles/             # Workflow bundles (YAML)
    01-daily-kickoff.yaml
    02-feature-build.yaml
    ...
  loader/              # Loader system
    SKILL.md           # This file - the loader meta-skill
    phase-map.json     # Maps phases to skill categories
    index.json         # Full skill index with descriptions
```

## Phase-to-Skill Mapping

| Phase | Categories Loaded | Skills Count |
|-------|------------------|--------------|
| DEFINE | 00-meta-routing, 01-discovery-context, 02-plan-spec | ~377 |
| PLAN | 00-meta-routing, 02-plan-spec | ~343 |
| PREP | 00-meta-routing | ~91 |
| BUILD | 00-meta-routing, 03-build-code | ~720 |
| VERIFY | 00-meta-routing, 04-test-debug | ~158 |
| REVIEW | 00-meta-routing, 05-review-quality | ~197 |
| SHIP | 00-meta-routing, 06-git-ci-ship-docs | ~415 |
| MLOPS | 00-meta-routing, 09-mlops-ai | ~113 |
| MEDIA | 00-meta-routing, 08-media-creative | ~165 |
| RESEARCH | 00-meta-routing, 07-research-data | ~114 |
| OPS | 00-meta-routing, 10-platform-integrations, 11-productivity-ops | ~182 |

## Loading Rules

1. **Always load 00-meta-routing first** (taskflow, bundle, state-isolation, ponytail, unslop)
2. **Load phase-specific categories** based on current workflow phase
3. **Within a category, load only the specific skill(s) needed** — not the whole category
4. **Unload when phase completes** — drop all phase-specific skills, keep meta
5. **Bundle override** — when a bundle is active, load only the skills in that bundle

## Skill Discovery

When the agent needs to find a skill:
1. Check the `index.json` for skill name + description match
2. Load only that skill's SKILL.md
3. Execute the skill
4. Unload when done

## Anti-Rationalization

- "I'll just load all skills to be safe" — No. Load what you need.
- "The skill might be relevant later" — Load it later when it is.
- "I need context from other phases" — You don't. Each phase is self-contained.
- "Loading/unloading takes too long" — It takes less time than context compression.


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
