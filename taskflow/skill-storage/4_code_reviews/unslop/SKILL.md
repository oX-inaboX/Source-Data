---
name: unslop
description: Eradicates mechanical AI slop from code, prose, UI, and repository structures using deterministic scanning and targeted refactoring. Use after writing or editing any file, during code review, or when output reads like generic AI-generated text. Must score 0 before any task is marked complete.
---

# Unslop

Refines, reviews, and refactors AI-generated artifacts (code, prose, UI, and repository structures) by systematically removing mechanical slop and replacing it with specific, human-grade, maintainable outputs.

## How It Works

1. **Deterministic Scanning:** Run `unslop-scanner.py` to get a mathematically precise baseline of mechanical slop (banned words, empty catches, mega-file length, deep path nesting).
2. **Context Detection:** Analyze the target artifact and determine its primary domain: **Code/Architecture**, **Writing/Documentation**, **Design/UI**, or **Repository Structure**.
3. **Targeted Eradication:** Based on the domain, scan the artifact for known red flags that the scanner caught, plus contextual issues the script cannot catch.
4. **Refactoring and Explanation:** Rewrite the offending sections with a brief, direct rationale.

## Usage

```bash
python skills/unslop/scripts/unslop-scanner.py <filepath> --human
```

**The Auto-Scanner Rule (CRITICAL):**
Whenever you review an existing file, OR whenever you have just finished writing/editing a file yourself, you **MUST** run the scanner script to establish a baseline or verify your own work.

**Trigger Phrases:**

- "Unslop this file"
- "Review this code for AI patterns"
- "Check my repo structure"
- "Humanize this document"
- "Run slop check"

## Anti-patterns to Avoid

- **Do not swap synonyms.** If a sentence uses "delve," do not replace it with "explore." Rewrite the sentence so it is concrete and specific.
- **Do not auto-fix missing logic by guessing.** If you find a `TODO: implement`, replace it with a strict error boundary (`throw new Error("Not Implemented")`) or ask the user.
- **Do not accept Mega-Files or Deep Nesting.** If a file is over 500 lines or 5 directories deep, recommend splitting or flattening.
- **Do not be polite.** Do not apologize for finding slop. Just output the fixed artifact.

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.


After completing an Unslop session, verify with a closed loop:

1. **Run the Scanner:** `python skills/unslop/scripts/unslop-scanner.py <filepath> --human`
2. **Check the Score:** If slop penalty > 0, fix the exact lines listed and re-run. Do not stop until output states: `Status: CLEAN. No mechanical slop detected.`
3. **Manual Sanity Checks:**
   - Are all errors explicitly raised and logged?
   - Is the file path shallow and the file length under 500 lines?
   - Does the UI code contain any meaningless/unlabeled placeholder charts?