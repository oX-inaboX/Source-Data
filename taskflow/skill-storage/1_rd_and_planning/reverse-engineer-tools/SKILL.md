---
name: reverse-engineer-tools
description: "Research commercial AI tools/APIs to extract their techniques, prompt formats, model choices, and architecture — then produce a buildable implementation spec for an in-house replacement. Use when Ox says 'copy X', 'rebuild Y', 'make our own version of Z', or wants to understand how a commercial tool works under the hood. Distinct from academic-deep-research (less citation rigor, more implementation extraction) and generic planning (specific to the research→extract→rebuild pipeline)."
triggers:
  - copy tool
  - rebuild app
  - make our own
  - reverse engineer
  - how does X work
  - implement X in-house
  - replace X with custom
  - don't pay for X
  - doesn't run on linux
---

# Reverse Engineer Tools 🔧

## When to Use

Ox asks you to replicate a commercial tool's capabilities with a custom, self-hosted, or Linux-compatible alternative. Common patterns:

- "Copy Higgsfield but make it run on Linux"
- "I don't want to pay for X, build our own"
- "How does [commercial tool] work? Rebuild it for our pipeline"
- "Extract the prompt formats and settings from [app] so we can use them"

## Core Workflow

This is NOT academic research. The goal is **actionable extraction** — get the techniques, settings, prompt formats, and architecture into a spec that an implementer can use immediately.

### Phase 1: Initial Engagement (STOP POINT)

Ask 2-3 clarifying questions:

1. **What's the actual goal?** Replicate the full tool, or just specific capabilities (character consistency, motion, etc.)?
2. **What's the target stack?** Self-hosted, rented GPU, API-only, or hybrid? Any existing infrastructure?
3. **What's the output format?** Images, video, or both?

Reflect understanding back. Wait for approval.

### Phase 2: Research Plan (STOP POINT)

Present themes and deliverables. For each theme, specify:
- What to research (architecture, model choices, prompt formats, settings)
- Which sources to check (official docs, reverse-engineering repos, community discussions, GitHub)
- What the output will be (findings + implementation recommendation)

Wait for explicit approval before Phase 3.

### Phase 3: Extraction Research (NO STOPS)

For each theme, complete two cycles:

#### Cycle 1: Landscape & Architecture
1. Search for official docs, blog posts, community discussions
2. Search GitHub for open-source replications or similar tools
3. Identify the model stack (what diffusion/video models does it use?)
4. Identify the consistency techniques (IP-Adapter, LoRA, ControlNet, etc.)
5. Identify the prompt formats and settings

#### Cycle 2: Deep Extraction
1. Fetch primary sources (GitHub repos, reverse-engineering writeups, API docs)
2. Extract exact prompt formats, parameter ranges, model configurations
3. Map the user-facing features to underlying techniques
4. Identify gaps (what's undocumented vs. what you can extract)

### Required Analysis Between Tool Calls

After each tool call:
- Connect findings to prior results
- Note technique overlaps with other tools
- Flag what's confirmed vs. what's inferred
- Track implementation complexity (easy/medium/hard to replicate)

### Phase 4: Implementation Spec

Synthesize all findings into a single actionable document containing:

1. **Architecture Overview** — How the replacement system should be structured
2. **Model Matrix** — Which models to use for each purpose, with direct API links and pricing
3. **Prompt Format Library** — Ready-to-use prompt templates with exact syntax
4. **Settings Reference** — Exact parameters (CFG, steps, samplers, LoRA strengths, resolutions)
5. **Integration Blueprint** — How to connect into the existing pipeline/dashboard
6. **Quick-Start Checklist** — Ordered steps to get from zero to running
7. **Confidence Assessment** — What's confirmed vs. what needs experimentation

## Minimum Requirements

- Two full research cycles per theme.
- Multiple sources per claim; contradictions addressed.
- Direct API links and pricing for every recommended model.
- Exact prompt formats (not descriptions — actual templates).
- Settings with specific values, not ranges.
- Implementation spec is self-contained — an implementer can build from it without re-researching.

## Pitfalls

- **Sub-agent timeouts:** delegate_task has a 600s ceiling. Deep research with many web_fetch calls exceeds this. Keep sub-agent tasks to 3-4 tool calls max, or do the research directly from the orchestrator.
- **API rate limits:** Concurrent web searches from multiple sub-agents trigger 429 errors. Stagger spawns or batch queries.
- **Protected skills cannot be patched:** Hub-installed skills (academic-deep-research, github-workflows, etc.) cannot be modified. If you loaded a skill and found issues, note it in your report but don't try to patch it — create a new complementary skill instead.
- **Don't just describe — extract:** The output is not a literature review. Every finding must have an implementation implication. "Higgsfield uses IP-Adapter FaceID" → "Use IP-Adapter FaceID with these settings: weight=0.8, reference=front+side photos."
- **Don't pad with tables:** Narrative implementation spec, not academic report. Tables only for model comparison and settings reference.
- **Direct links mandatory:** Every API provider, model, GitHub repo must have a working URL. No "search for X" — give the exact link.

## References

- `references/technique-extraction-guide.md` — how to map user-facing features to underlying model techniques
- `references/model-matrix-template.md` — template for comparing models with pricing and links
- `references/prompt-format-library.md` — common prompt structures for image/video generation


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
