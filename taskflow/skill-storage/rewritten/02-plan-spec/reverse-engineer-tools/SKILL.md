---
name: reverse-engineer-tools
description: Research commercial AI tools/APIs to extract their techniques, prompt formats, model choices, and architecture — then produce a buildable implementation spec for an in-house replacement. Use when Ox says 'copy X', 'rebuild Y', 'make our own version of Z', or wants to understand how a commercial...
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

## Pitfalls

- **Sub-agent timeouts:** delegate_task has a 600s ceiling. Deep research with many web_fetch calls exceeds this. Keep sub-agent tasks to 3-4 tool calls max, or do the research directly from the orchestrator.
- **API rate limits:** Concurrent web searches from multiple sub-agents trigger 429 errors. Stagger spawns or batch queries.
- **Protected skills cannot be patched:** Hub-installed skills (academic-deep-research, github-workflows, etc.) cannot be modified. If you loaded a skill and found issues, note it in your report but don't try to patch it — create a new complementary skill instead.
- **Don't just describe — extract:** The output is not a literature review. Every finding must have an implementation implication. "Higgsfield uses IP-Adapter FaceID" → "Use IP-Adapter FaceID with these settings: weight=0.8, reference=front+side photos."
- **Don't pad with tables:** Narrative implementation spec, not academic report. Tables only for model comparison and settings reference.
- **Direct links mandatory:** Every API provider, model, GitHub repo must have a working URL. No "search for X" — give the exact link.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
