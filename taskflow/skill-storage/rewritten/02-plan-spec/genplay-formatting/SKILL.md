---
name: genplay-formatting
description: Genplay v3 machine-readable format, scene markers, and DNA cross-references. Proprietary format for AI generators. Use when converting screenplays to Genplay v3 or validating Genplay output.
---

# Genplay Formatting

## Overview

Converts screenplays into Genplay v3 — the proprietary machine-readable format that drives AI video generators. Genplay is a JSON/Markdown hybrid with scene maps, DNA cross-references, camera vectors, lighting rigs, and production metadata.

## Quality Gates

- [ ] All DNA IDs resolve to existing records
- [ ] Scene markers are sequential
- [ ] Every scene has camera and lighting annotations
- [ ] Schema validation passes with zero errors

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


- [ ] Genplay v3 schema validator passes
- [ ] All cross-references verified (no broken links)
- [ ] Every scene is production-actionable

