---
name: bundle
description: Meta-skill for loading and executing named skill bundles. Use when running /bundle <name> or when the user wants to run a predefined set of skills as a single workflow. Governs the triage→approve→execute protocol.
---

# Bundle: Skill Bundle Executor

## Overview

A bundle is a named, ordered set of taskflow skills packaged for a specific workflow archetype. Instead of manually invoking skills one at a time, `/bundle <name>` loads all skills in the bundle, triages non-applicable ones with user approval, and executes the rest in sequence.

Bundles are defined as YAML files in `bundles/`. Each bundles a set of skills with explicit ordering and purpose descriptions.

## When to Use

- User runs `/bundle <name>`
- User describes a workflow matching a bundle trigger phrase
- Starting a recurring workflow (daily kickoff, feature, code hygiene, debug session)
- You identify that the user's task maps to a known bundle archetype

**When NOT to use:**
- Single skill invocations — just load the skill directly
- Trivial one-off tasks — taskflow handles these without bundles
- User explicitly says "don't use a bundle"

## Available Bundles

| Bundle | Frequency | Trigger Phrases | Base Skills (Starter Set) |
|--------|-----------|-----------------|---------------------------|
| `daily-kickoff` | Daily | "start my day", "new session", "what's next" | bundle → state-isolation → interview-me → idea-refine |
| `feature` | 2-3x/week | "build this", "implement X", "new feature" | bundle → state-isolation → interview-me → idea-refine |
| `code-hygiene` | Daily | "review", "clean up", "quality pass" | bundle → state-isolation → interview-me → idea-refine |
| `debug-fix` | 2-3x/week | "broken", "bug", "failing", "debug" | bundle → state-isolation → interview-me → idea-refine |

## Selection Matrix

Use this decision tree when the user hasn't specified a bundle:

```
User intent arrives
    │
    ├── Starting work / new session / orientation?
    │   └── daily-kickoff
    │
    ├── Building something new / implementing a feature?
    │   └── feature
    │
    ├── Reviewing / cleaning / refactoring existing code?
    │   └── code-hygiene
    │
    ├── Something is broken / debugging / investigating?
    │   └── debug-fix
    │
    └── Ambiguous?
        └── Ask the user. Never guess.
```

## Process

Follow these phases in order. Do not skip any phase.

### Phase 1: Triage

The FIRST thing you do after loading a bundle is assess which skills might not be applicable.
**CRITICAL RULE: NO SKIPPING SKILLS.** You cannot skip a skill. You must load and assess every skill.
If you believe a skill is Not Applicable (NA), you MUST present your proof to the user and get 100% explicit approval before marking it NA.

1. Load the bundle YAML from `bundles/<name>.yaml`
2. Assess the current repository state, project type, and session context against the purpose of each skill.
3. Compile a list of skills you recommend marking as NA, with specific proof based on current context.
4. Present to the user:

```
BUNDLE TRIAGE: <bundle-name>
Loaded <N> skills.

I recommend marking these as NA:
 ✕ <skill-name>: <proof of why this is NA>
 ✕ <skill-name>: <proof>

These skills will execute:
 1. <skill-name> — <purpose>
 2. <skill-name> — <purpose>
 ...

→ Approve each NA? Reply yes/no for each.
```

5. Wait for user to approve or reject EACH NA individually
6. If user rejects an NA, that skill stays in the execution list
7. Lock the final skill list — no re-triaging after this point

**Critical rules:**
- All skills are mandatory unless explicitly approved as NA by the user.
- If you have NO NA recommendations, say so explicitly and move to Phase 2
- Never silently skip triage even if all skills seem applicable

### Phase 2: Approve Execution Mode

After triage is locked, ask the user how to run:

```
<N> skills remaining in <bundle-name>.

How should I proceed?
 (a) Step-by-step — complete each skill, report results, wait for approval
 (b) Auto — run all skills sequentially, stop only on blockers

→ Pick (a) or (b)
```

### Phase 3: Execute

For each skill in order:

1. Announce progress: `BUNDLE PROGRESS: [N/total] Loading <skill-name>`
2. Load the skill using the `skill` tool (read its SKILL.md)
3. Follow the skill's Process section 100% — every step, every gate
4. Run the skill's Verification checklist — every item must pass
5. Report results:

```
SKILL COMPLETE: <skill-name> [N/total]
Verification: [pass/fail per item]
```

6. **Step-by-step mode:** Wait for user approval before next skill
7. **Auto mode:** Continue to next skill immediately
8. **On any blocker:** STOP regardless of mode. Use the TASKFLOW BLOCKER protocol:

```
TASKFLOW BLOCKER
Bundle: <bundle-name>
Skill: <skill-name> [N/total]
Issue: <specific problem>
Proposal: <what I think we should do>

→ How should I proceed?
```

After all skills complete, announce:

```
BUNDLE COMPLETE: <bundle-name>
Skills executed: <count>
Skills NA'd: <count> (<names>)
Mode: step-by-step | auto
Issues: <count or "none">

→ What's next?
```

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "I'll skip triage since all skills clearly apply" | Triage catches context the agent misses. A 30-second triage saves 10 minutes of unnecessary work. Run it. |
| "I'll NA this skill since it seems unlikely to matter" | You don't decide NAs alone. Present to the user with proof, get explicit approval per item. |
| "Auto mode means I can skip verification" | Auto mode skips approval gates between skills. It does NOT skip verification within skills. |
| "The user said 'just do it' so I'll skip triage" | "Just do it" selects auto mode in Phase 2. Triage still runs in Phase 1. |
| "This bundle doesn't fit perfectly, I'll improvise" | If no bundle fits, don't use one. Load skills individually via taskflow routing. |
| "I can see from logs that this is fine, I'll skip it" | Logs are not proof. Load the skill, do the work, or present proof and get NA approval. |

## Red Flags

- Agent loads a bundle but skips triage
- Agent marks a skill NA without user approval
- Agent re-triages mid-execution
- Agent skips a skill's verification in auto mode
- Agent proceeds past a blocker without user direction
- Agent invents a bundle that doesn't exist in `bundles/`

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


Before considering a bundle execution complete:

- [ ] Phase 1: Triage was run and all NAs were individually approved by user with proof presented
- [ ] Phase 2: User explicitly chose step-by-step or auto mode
- [ ] Phase 3: Every executed skill's Process was followed 100%
- [ ] Phase 3: Every executed skill's Verification checklist passed
- [ ] Phase 3: All blockers were surfaced via TASKFLOW BLOCKER protocol
- [ ] Completion announcement was made with execution summary

## Bundle YAML Schema Reference

Bundle files live in `bundles/<name>.yaml` and follow this structure:

```yaml
name: bundle-name          # kebab-case, matches filename
description: One-line purpose
frequency: daily | 2-3x/week | weekly
triggers:                  # Phrases that map to this bundle
  - "trigger phrase"
skills:                    # Ordered list of skills
  - name: skill-name       # Must match a directory in skills/
    order: 1               # Execution order
    purpose: Why included  # Shown during triage
```
