---
name: run-poc
description: >
---

# Run PoC

## When to Use This Skill

-   Use this **after a fix patch has been applied** to verify the remediation is
    effective.
-   Use this when you need to **validate that a scanner finding is no longer
    exploitable** after code changes.
-   **Do NOT use** before a fix has been applied — use `determine_threat_model`
    to evaluate findings before remediation.
-   **Do NOT use** for general code modifications or non-security tasks.

## Prerequisites

Before running this skill, ensure:

-   The `implementation_plan.md` artifact contains a `## Security Threat Model`
    section (produced by `determine_threat_model`).
-   A fix patch has been applied to address the vulnerability.
-   You know the specific vulnerability type, affected file(s), and the finding
    from the scanner or threat model.

## Step 1: Review the Threat Model and Fix

Read the `## Security Threat Model` section of `implementation_plan.md` and the
applied fix patch. Focus only on findings classified as **True Positive** in the
threat model:

-   What true positive vulnerability was identified (type, severity, affected
    code path).
-   What entry points and trust boundaries are relevant to this finding.
-   What the fix changed and why it should prevent exploitation.

## Step 2: Describe the PoC

Describe a concrete exploit scenario that would demonstrate the vulnerability.
This should include:

-   What input or request an attacker would craft.
-   Which code path the exploit follows through the user's (now patched) code.
-   What the expected malicious outcome would be if the code were still
    vulnerable (e.g., unauthorized file read, injected script execution,
    privilege escalation).

## Step 3: Reason Through the PoC

Do **not** execute the PoC script. Instead, reason through it step by step:

1.  Trace the data flow from the PoC's exploit input through the patched code.
2.  Identify where the fix intercepts or neutralizes the exploit.
3.  Determine the expected outcome — the exploit should fail because of the fix.
4.  If the exploit would still succeed, flag the fix as incomplete and explain
    why.

## Step 4: Write the PoC Verification into the Walkthrough

Create or update the `walkthrough.md` **artifact** with a `## PoC Verification`
section. This surfaces the PoC analysis in the Antigravity walkthrough UI
alongside the Security Audit, giving all post-fix evidence in one place.

Use the following structure for the section:

```markdown

## Important Notes

-   The `## PoC Verification` section in `walkthrough.md` is read by the
    `generate_security_audit_report` skill to cross-reference fix outcomes.
-   If the reasoning analysis shows the fix is incomplete, recommend specific
    additional changes needed.
-   This skill complements but does not replace re-running the security scanner
    after a fix — the scanner checks for known patterns, while the PoC tests
    actual exploitability.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
