---
name: design-tools
description: Design artifacts: one-off HTML prototypes, design token specs (DESIGN.md), popular design system references, and hand-drawn diagrams. Use for any design work from quick mockups to formal design systems.
---

# Design Tools

## §1 Design Process (claude-design)

Use for from-scratch designed artifacts (landing pages, prototypes, decks, component labs).

## §2 DESIGN.md Token Spec

Use when the deliverable is a formal design-system spec file (not a rendered artifact).

## §3 Popular Design Systems Reference

54 real-world design systems available as templates. Load with:
```
skill_view(name="design-tools", file_path="references/<site>.md")
```

## §4 Sketch/Quick Mockups

For throwaway HTML mockups (2-3 design variants to compare):
- Use `claude-design` process for the design thinking
- Use `popular-web-designs` templates for brand-specific looks
- Use `design-md` for formal token specs

## Pitfalls

- Component variants are **sibling keys** (`button-primary-hover`), not nested
- Hex colors must be quoted strings
- Section order is enforced: Overview → Colors → Typography → Layout → Components



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
