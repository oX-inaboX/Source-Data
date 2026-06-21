---
name: design-tools
description: "Design artifacts: one-off HTML prototypes, design token specs (DESIGN.md), popular design system references, and hand-drawn diagrams. Use for any design work from quick mockups to formal design systems."
version: 2.0.0
author: Hermes Agent (consolidated from claude-design, design-md, popular-web-designs, sketch)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [design, html, prototype, tokens, ui, design-system]
---

# Design Tools

Create design artifacts: HTML prototypes, design token specs, and visual references.

## §1 Design Process (claude-design)

Use for from-scratch designed artifacts (landing pages, prototypes, decks, component labs).

### Workflow
1. **Understand the brief** — what, who, constraints
2. **Gather context** — read supplied docs, screenshots, repo files
3. **Define the design system** — colors, type, spacing, radii, shadows, motion
4. **Choose format** — static comparison, clickable prototype, HTML deck, component lab
5. **Build** — single self-contained HTML file with embedded CSS/JS
6. **Verify** — file exists, open in browser, check console errors
7. **Report** — exact file path, what was created, verification status

### Design Principles
- **Start from context, not vibes** — inspect existing code, brand docs, screenshots first
- **Ask questions** when ambiguous — audience, fidelity, brand, variations
- **Default to 3 variations** — conservative, strong-fit, divergent
- **Avoid AI slop** — no generic SaaS layouts, no gradient-by-default, no filler content

### HTML Standards
- CSS variables for tokens, CSS grid for layout
- `prefers-reduced-motion` for non-trivial animation
- Mobile hit targets ≥ 44px, print text ≥ 12pt, deck text ≥ 24px
- Semantic HTML, real focus/hover states

### Deck Rules
- Fixed 1920×1080 canvas, keyboard navigation, localStorage persistence
- 1–2 background colors max, sparse slides, no speaker notes

### Anti-Slop Rules
Avoid: aggressive gradients, glassmorphism by default, emoji, generic SaaS cards, fake dashboards, stock-photo heroes, rainbow palettes, vague labels ("Insights", "Growth").

## §2 DESIGN.md Token Spec

Use when the deliverable is a formal design-system spec file (not a rendered artifact).

### File Anatomy
```yaml
---
version: alpha
name: MyBrand
colors:
  primary: "#1A1C1E"
typography:
  h1:
    fontFamily: Inter
    fontSize: 3rem
    fontWeight: 700
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "#FFFFFF"
---
```

### CLI
```bash
npx -y @google/design.md lint DESIGN.md
npx -y @google/design.md diff DESIGN.md DESIGN-v2.md
npx -y @google/design.md export --format tailwind DESIGN.md > tailwind.theme.json
npx -y @google/design.md export --format dtcg DESIGN.md > tokens.json
```

### Pitfalls
- Component variants are **sibling keys** (`button-primary-hover`), not nested
- Hex colors must be quoted strings
- Section order is enforced: Overview → Colors → Typography → Layout → Components

## §3 Popular Design Systems Reference

54 real-world design systems available as templates. Load with:
```
skill_view(name="design-tools", file_path="references/<site>.md")
```

### Quick Selection Guide
- **Developer tools/dashboards:** Linear, Vercel, Supabase, Raycast, Sentry
- **Documentation:** Mintlify, Notion, Sanity, MongoDB
- **Marketing/landing:** Stripe, Framer, Apple, SpaceX
- **Dark mode:** Linear, Cursor, ElevenLabs, Warp
- **Light/clean:** Vercel, Stripe, Notion, Cal.com
- **Playful:** PostHog, Figma, Lovable, Zapier
- **Premium:** Apple, BMW, Stripe, Superhuman
- **Data-dense:** Sentry, Kraken, Cohere, ClickHouse

### Font Substitution
| Proprietary | CDN Substitute |
|-------------|---------------|
| Geist Sans | Geist (Google Fonts) |
| sohne-var (Stripe) | Source Sans 3 |
| Berkeley Mono | JetBrains Mono |
| Circular (Spotify) | DM Sans |

## §4 Sketch/Quick Mockups

For throwaway HTML mockups (2-3 design variants to compare):
- Use `claude-design` process for the design thinking
- Use `popular-web-designs` templates for brand-specific looks
- Use `design-md` for formal token specs


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
