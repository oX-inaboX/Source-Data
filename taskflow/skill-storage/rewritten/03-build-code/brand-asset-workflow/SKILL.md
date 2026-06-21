---
name: brand-asset-workflow
description: SVG-based logo and brand asset creation with iterative approval workflow. Use simple SVG text elements for rapid iteration, show one concept at a time, get user approval before building full variant sets. Use when user asks for a logo, brand mark, or visual identity.
---

# Brand Asset Workflow

## When to Use

- User asks for a logo, brand mark, or visual identity
- User wants to explore font/color/layout options for brand assets
- User needs SVG source files + PNG renders + favicon generation
- Any visual asset where the final output is a set of variants (lockup, horizontal, stacked, icon, mono)

## Core Pattern: Iterative Approval

**NEVER build the full variant set upfront.** The workflow is:

```
1. CONCEPT → Show ONE simple SVG concept → Get approval
2. ITERATE → Adjust in tiny increments (font +2, gap -3, etc.)
3. LOCK → User says "good" → Only NOW build full variant set
4. GENERATE → All SVGs → PNG renders → Favicon
```

## Directory Structure

```
studiofiles/brand/assets/
├── concepts/          # Working drafts (iterative)
├── logos/             # Final approved SVGs + PNGs
│   ├── s1g-lockup-dark.svg
│   ├── s1g-lockup-light.svg
│   ├── s1g-horizontal-dark.svg
│   ├── s1g-horizontal-light.svg
│   ├── s1g-stacked-dark.svg
│   ├── s1g-stacked-light.svg
│   ├── s1g-icon-dark.svg
│   ├── s1g-icon-light.svg
│   ├── s1g-mono-white.svg
│   ├── s1g-mono-black.svg
│   ├── s1g-mono-ember.svg
│   └── s1g-favicon.ico
└── audio/             # Sound marks
```

## Pitfalls

- **Never build all 29 logo files before showing the core concept.** User will hate wasting time on wrong direction.
- **Never describe the design in words** — render and let them see it first.
- **Don't use hand-crafted SVG paths for typographic logos.** System font `<text>` elements are faster to iterate and look better.
- **Single-character `<text>` elements ignore `letter-spacing`** — use `x` position to control spread.
- **rsvg-convert may clip** if the viewBox is too tight. Leave 15-20px breathing room on each side.
- **Keep viewBox square (1:1)** for icon/lockup logos unless the user requests a specific aspect ratio.
- **Always provide dark AND light variants** — logos must work on both backgrounds.

## Pitfalls

- **Never build all 29 logo files before showing the core concept.** User will hate wasting time on wrong direction.
- **Never describe the design in words** — render and let them see it first.
- **Don't use hand-crafted SVG paths for typographic logos.** System font `<text>` elements are faster to iterate and look better.
- **Single-character `<text>` elements ignore `letter-spacing`** — use `x` position to control spread.
- **rsvg-convert may clip** if the viewBox is too tight. Leave 15-20px breathing room on each side.
- **Keep viewBox square (1:1)** for icon/lockup logos unless the user requests a specific aspect ratio.
- **Always provide dark AND light variants** — logos must work on both backgrounds.

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


- [ ] Concept shown and approved before building variants
- [ ] SVG is the source format (PNG is a render, not the source)
- [ ] All variants exist: full lockup, horizontal, stacked, icon-only
- [ ] Both dark-background and light-background versions exist
- [ ] Monochrome variants (white, black, accent) exist
- [ ] Favicon .ico with 16/32/48/64px layers
- [ ] PNG renders at spec sizes using rsvg-convert
- [ ] brand-kit-reference.md manifest matches what's on disk

