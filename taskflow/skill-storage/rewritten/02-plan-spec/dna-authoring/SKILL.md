---
name: dna-authoring
description: CDNA/LDNA/ADNA generation and validation. 500+ attribute profiles for characters, locations, and assets. Use when generating or validating DNA records.
---

# DNA Authoring

## Overview

Generates and validates deterministic DNA profiles — 500+ attribute JSON records for characters (CDNA), locations (LDNA), and assets (ADNA). Every attribute must be filled or explicitly marked as N/A. No default values. No duplicate signatures. Clone prevention is active at all times.

## Quality Gates

- [ ] All Must-Have fields populated with non-default, specific values
- [ ] Deterministic generation: same seed + channel = same output
- [ ] Clone prevention check passed
- [ ] Validator returns zero errors

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


- [ ] DNA schema validator passes
- [ ] Signature is unique within the channel registry
- [ ] Every Must-Have field has a specific value

