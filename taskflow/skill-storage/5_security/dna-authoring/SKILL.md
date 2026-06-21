---
name: dna-authoring
description: CDNA/LDNA/ADNA generation and validation. 500+ attribute profiles for characters, locations, and assets. Use when generating or validating DNA records.
---

# DNA Authoring

## Overview

Generates and validates deterministic DNA profiles — 500+ attribute JSON records for characters (CDNA), locations (LDNA), and assets (ADNA). Every attribute must be filled or explicitly marked as N/A. No default values. No duplicate signatures. Clone prevention is active at all times.

## The Process

### Step 1: Load the DNA Schema

Identify which DNA type is being authored and load the MEGA schema. CDNA, LDNA, and ADNA each have different required fields and attribute categories.

### Step 2: Deterministic Generation

Generate every attribute from the seed + channel DNA. Same seed + same channel = same DNA every time. No random values. No LLM hallucination of missing attributes.

### Step 3: Must-Have Field Population

Every Must-Have field must be populated with a specific, non-default value. Empty string is not a valid value for Must-Have fields. "Unknown" is not a valid value unless the schema explicitly allows it.

### Step 4: Clone Prevention

Before finalizing, check the new DNA signature against all existing records. If the signature matches an existing record within tolerance, the new record is a potential clone — flag and investigate before committing.

### Step 5: Validation

Run the DNA validator. Zero errors allowed. Zero warnings preferred (warnings must be documented with justification).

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
