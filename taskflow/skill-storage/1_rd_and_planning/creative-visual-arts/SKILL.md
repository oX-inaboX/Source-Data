---
name: creative-visual-arts
description: "Creative visual output: diagrams, infographics, brand assets, generative art, hand-drawn sketches, and text-as-geometry. Covers architecture diagrams (SVG/HTML), infographics (layout×style matrix), brand asset workflows (SVG logos), ComfyUI (Stable Diffusion/Flux), Excalidraw (hand-drawn JSON), Pretext (DOM-free text layout), Sketch (HTML mockups), and Humanizer (de-AI text)."
version: 1.0.0
author: ox
---

# Creative & Visual Arts

Umbrella skill for all creative visual output. Each subsection covers one domain with its full workflow, design system, and pitfalls. Load this skill when the user asks to create any visual artifact — then follow the relevant subsection.

## Subsections

### 1. Architecture Diagrams (`architecture-diagram`)
Dark-themed SVG/HTML architecture/cloud/infra diagrams. See `references/architecture-diagram.md` for the full design system, color palette, and template.

**When:** System architecture, cloud infra, microservice topology, deployment diagrams.
**Output:** Single self-contained `.html` file with inline SVG.
**Key refs:** `references/architecture-diagram-template.html`

### 2. Infographics (`baoyu-infographic`)
21 layouts × 21 styles matrix for information graphics. See `references/infographic-layouts.md` and `references/infographic-styles.md`.

**When:** Visual summaries, 信息图, high-density info images.
**Output:** PNG via `image_generate` with structured prompt.
**Key refs:** `references/infographic-analysis-framework.md`, `references/infographic-base-prompt.md`

### 3. Brand Asset Workflow (`brand-asset-workflow`)
SVG-based logo and brand asset creation with iterative approval workflow. See `references/brand-asset-workflow.md`.

**When:** Logo design, brand marks, visual identity, favicon generation.
**Output:** SVG source + PNG renders + favicon `.ico`.
**Core pattern:** Show ONE concept → get approval → iterate in tiny increments → lock → build full variant set.

### 4. ComfyUI (`comfyui`)
Generate images, video, audio via ComfyUI (Stable Diffusion, Flux, SD3, AnimateDiff, Wan). See `references/comfyui.md`.

**When:** Image generation, img2img, inpainting, ControlNet, video generation.
**Output:** PNG/video files from workflow execution.
**Scripts:** `scripts/comfyui_setup.sh`, `scripts/run_workflow.py`, `scripts/health_check.py`

### 5. Excalidraw Diagrams (`excalidraw`)
Hand-drawn style diagrams as `.excalidraw` JSON files. See `references/excalidraw.md`.

**When:** Architecture sketches, flowcharts, sequence diagrams, concept maps.
**Output:** `.excalidraw` file → open at excalidraw.com.
**Key refs:** `references/excalidraw-colors.md`, `references/excalidraw-examples.md`

### 6. Pretext Creative Demos (`pretext`)
DOM-free text layout for ASCII art, typographic flow around obstacles, kinetic typography. See `references/pretext.md`.

**When:** Creative browser demos, text-as-geometry, generative typography.
**Output:** Single self-contained HTML file.
**Templates:** `templates/pretext-orb-flow.html`, `templates/pretext-donut-orbit.html`

### 7. Sketch (`sketch`)
Throwaway HTML mockups: 2-3 design variants to compare. See `references/sketch.md`.

**When:** UI/UX exploration, layout comparison, design direction mockups.
**Output:** 2-3 standalone HTML files in `sketches/` directory.

### 8. Humanizer (`humanizer`)
Strip AI-isms from text to make writing sound natural. See `references/humanizer.md`.

**When:** "Humanize this", "de-AI this", "make this sound less like ChatGPT".
**Output:** Rewritten text with natural voice.
**Key refs:** `references/humanizer-hodgeywood-voice.md`

## Shared Creative Principles

1. **Show, don't describe.** Render the artifact and let the user see it — don't describe it in words.
2. **Iterate in small steps.** Never build the full set before showing the core concept.
3. **Real content, no lorem ipsum.** Use actual prose, real data, meaningful text.
4. **Dark backgrounds, considered palette.** Default to dark themes for technical visuals; pick a palette and commit.


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
