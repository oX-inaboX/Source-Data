---
name: brand-asset-workflow
description: "SVG-based logo and brand asset creation with iterative approval workflow. Use simple SVG text elements for rapid iteration, show one concept at a time, get user approval before building full variant sets."
version: 1.0.0
author: ox
category: creative
---

# Brand Asset Workflow

Create logos, brand marks, and visual identity assets using SVG + rsvg-convert, iterating in small approval-gated steps.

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

## Step-by-Step Procedure

### Step 1: Initial Concept
- Create a single SVG in `studiofiles/brand/assets/concepts/`
- Use simple SVG `<text>` elements (Arial/Helvetica system fonts) — NOT hand-crafted paths
- System fonts render identically across machines and allow rapid font-size/weight/color changes
- Render to PNG: `rsvg-convert -w 600 -o concept.png concept.svg`
- Show the path to the user. Do NOT describe the design in words — let them see it.

### Color Exploration Pattern
When the user is unsure about palette:
1. Show **5 options** with a clear name + hex + one-line vibe description
2. Render each option so they can see them side by side
3. Let them pick a direction (accent color, text color, or both)
4. If they don't like any, ask what energy/vibe they want instead of guessing more colors
5. If they like the original but want to tweak, change ONE element at a time (text color OR accent, never both)
6. Common color axes to explore: warm↔cool contrast, high↔low contrast against background, tone-on-tone vs distinct accent

### Step 2: Iterate in Tiny Increments
- Adjust ONE parameter per turn (font size, letter spacing, line gap, color)
- Use `patch()` for targeted SVG changes — never rewrite the whole file
- User says "font +2" or "gap -3" — apply literally, render, show
- Common adjustments:
  - `font-size="N"` — point size
  - `letter-spacing="N"` — CSS letter-spacing units
  - `y="N"` — baseline position (controls line gaps)
  - `x="N"` — horizontal position of individual characters
  - `fill="#HEX"` — color
  - `viewBox="x y w h"` — crop/padding around content

### Step 3: Locked Design → Full Variant Set
Only after user approves the core concept, build all variants:
- Full lockup (icon + "STUDIO1 GENERATIONS")
- Horizontal (icon + text inline)
- Stacked (icon above text)
- Icon-only (the S1G mark alone)
- Monochrome variants (white, black, accent-only)
- Each variant needs: dark background version + light background version

### Step 4: PNG Renders + Favicon
```bash
# Single render
rsvg-convert -w WIDTH -o OUTPUT.png INPUT.svg

# Multi-res favicon (ImageMagick)
convert icon-16.png icon-32.png icon-48.png icon-64.png favicon.ico

# Web app manifest icons
convert icon.png -resize 192x192 favicon-192.png
convert icon.png -resize 512x512 favicon-512.png
```

## SVG Text Positioning

### Multi-letter logos with different colors per character
For multi-letter logos where each character needs a different color, use **separate `<text>` elements with explicit x coordinates**:

```svg
<text x="136" y="150" font-family="Arial,Helvetica,sans-serif"
      font-size="116" font-weight="800" fill="#E0D5C4"
      text-anchor="middle" letter-spacing="6">S</text>
<text x="200" y="150" font-family="Arial,Helvetica,sans-serif"
      font-size="116" font-weight="800" fill="#E85D3A"
      text-anchor="middle" letter-spacing="6">1</text>
<text x="270" y="150" font-family="Arial,Helvetica,sans-serif"
      font-size="116" font-weight="800" fill="#E0D5C4"
      text-anchor="middle" letter-spacing="6">G</text>
```

### Single-character color change within a word
For multi-word text where only one character changes color, use `<tspan>`:

```svg
<text x="200" y="192" text-anchor="middle" letter-spacing="5">
  <tspan fill="#E0D5C4">STUDIO</tspan><tspan fill="#E85D3A">1</tspan>
</text>
```

### 3-Line Stacked Logo Spacing
For vertically stacked logos (S1G / STUDIO1 / GENERATIONS):

- **Line 1 (S1G):** Dominant size (110-120pt). Center letter (the "1") at x=200, letters spread symmetrically outward. S at ~136, G at ~270.
- **Line 2 (STUDIO1):** ~35pt. Gap from line 1 baseline: ~42px. Font weight 700.
- **Line 3 (GENERATIONS):** ~28pt. Gap from line 2 baseline: ~29px. Font weight 300.
- **Ratio rule:** Line 2→3 gap should be ~69% of Line 1→2 gap (proportional to font size difference).
- When increasing ALL font sizes by +N, the line gap percentages need rebalancing — larger text needs proportionally more breathing room.

### ViewBox Cropping

After the logo is finalized, crop the viewBox tight around the content:

```svg
<!-- viewBox="minX minY width height" -->
<!-- Tight crop with ~10% padding on each side -->
<svg viewBox="70 20 260 270" ...>
```

The viewBox should have:
- Enough top padding for S1G ascenders (~15-20px)
- Enough bottom padding for GENERATIONS baseline (~20-30px)
- Balanced side padding (~10-15% of content width)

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

### Font Compatibility

- **Linux systems do NOT have Arial or Helvetica.** `fc-match Arial` returns Liberation Sans (metrically compatible but visually different). Use the font stack `font-family="Liberation Sans, Arial, Helvetica, sans-serif"` in SVGs to match what's available.
- **SVG text renders differently across environments.** rsvg-convert (Cairo), browsers (WebKit/Blink), and ImageMagick all produce subtly different anti-aliasing and character spacing. Always render the final SVG through the same pipeline: `rsvg-convert -w WIDTH -o output.png input.svg`.
- **If SVG text looks bad in a browser but the PNG is good**, the issue is font availability on the render machine, not the SVG itself.

### Rapid SVG Editing Pattern

For rapid iteration during logo design, use `patch()` not `write_file`:

```python
# Apply one micro-adjustment per turn
patch(path="concept.svg",
      old_string='font-size="100"',
      new_string='font-size="105"')
# Then re-render
terminal("rsvg-convert -w 600 -o concept.png concept.svg")
```

This is faster than rewriting the entire SVG file for ±1-2pt changes and preserves all unchanged content.

### Pixel-Level Overlap Verification

When logo letters need to overlap (tight monogram), verify by analyzing the rendered PNG with numpy:

```python
from PIL import Image
import numpy as np
img = Image.open('concept.png')
arr = np.array(img)
bg = np.array([13, 13, 15])  # approximate background color
is_content = np.any(arr > bg + 10, axis=2)
# Check a horizontal row through the letter bodies
row = is_content[145]
cols = np.where(row)[0]
# Count gaps > 10px — each gap means letters aren't touching
gaps = sum(1 for i in range(1, len(cols)) if cols[i] - cols[i-1] > 10)
print(f"Letter groups: {gaps+1}")  # 1 = fully merged monogram
```

Target: 1 letter group at the main letter body height (y=140-150 for 120pt text). If 2+ groups exist, tighten x positions.

### Cleanup After Variant Exploration

Color and font experiments produce many files. After the user locks a direction:

```bash
# Delete everything except final files
find logos/ -type f ! -name 's1g-primary.*' ! -name 's1g-icon.*' ! -name 's1g-favicon*' -delete
# Or use Python for precise prefix-based cleanup
import os
for f in os.listdir('logos/'):
    if not any(f.startswith(p) for p in keep_prefixes):
        os.remove(os.path.join('logos/', f))
```

Keep only: primary (lockup), icon (square), favicons. Everything else was an experiment.

### Favicon Regeneration

When the logo changes, ALL favicons need regeneration because favicon.ico embeds bitmap renders, not SVG references:

```bash
rsvg-convert -w 512 -o icon.png icon.svg
convert icon.png -resize 16x16 favicon-16.png
# ... repeat for 32, 48, 64, 192, 512 ...
convert favicon-16.png favicon-32.png favicon-48.png favicon-64.png favicon.ico
```

The favicon.ico must be the LAST step — it depends on all the single-resolution PNGs existing first.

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
