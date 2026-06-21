---
name: genplay-formatting
description: Genplay v3 machine-readable format, scene markers, and DNA cross-references. Proprietary format for AI generators. Use when converting screenplays to Genplay v3 or validating Genplay output.
---

# Genplay Formatting

## Overview

Converts screenplays into Genplay v3 — the proprietary machine-readable format that drives AI video generators. Genplay is a JSON/Markdown hybrid with scene maps, DNA cross-references, camera vectors, lighting rigs, and production metadata.

## The Process

### Step 1: Scene Decomposition

Extract every scene from the screenplay into machine-readable objects:
- Scene number, slugline, location DNA ID
- Characters present (with CDNA IDs)
- Dialogue blocks (with character assignment)
- Action descriptions (converted to camera/shooting notes)
- Props/assets (with ADNA IDs)

### Step 2: DNA Cross-Reference Resolution

Every CDNA, LDNA, and ADNA ID must resolve to an existing record. Unresolved IDs = production failure. Validate all references.

### Step 3: Camera and Lighting Annotation

For each scene, specify:
- Shot type (CU, MS, WS, OTS, POV, etc.)
- Camera movement (static, dolly, handheld, gimbal)
- Lighting setup (key direction, fill, rim, color temperature)
- Focus depth and subject

### Step 4: Schema Validation

Genplay v3 must pass schema validation: all required fields present, all IDs resolve, scene markers sequential, no orphaned references.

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
