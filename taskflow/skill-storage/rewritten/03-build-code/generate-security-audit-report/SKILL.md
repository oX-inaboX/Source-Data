---
name: generate-security-audit-report
description: >
---

# Generate Security Audit Report

## When to Use This Skill

-   Use this skill at the **end of a code generation task**, after all security
    scanning and fixing is complete.
-   Use this skill when the `create_security_implementation_plan` skill's
    verification plan has been executed and vulnerabilities were found.
-   Use this skill whenever `run_security_scanner` was invoked during the
    session and produced findings.
-   **Do NOT use** if no security scan was performed or no code was generated.

## Prerequisites

Before generating this report you must have:

1.  Run the `run_security_scanner` skill on all generated files.
2.  Applied fixes for any detected vulnerabilities using file editing tools or
    manual remediation.
3.  Re-scanned fixed files to confirm the vulnerabilities are resolved.

## Step 1: Collect Scan Data

Gather the following from the session:

-   **Initial scan results**: The JSON output from `run_security_scanner` before
    any fixes.
-   **Remediation actions**: What was changed and in which files.
-   **Post-fix scan results**: The JSON output from `run_security_scanner` after
    fixes were applied.
-   **Ignored findings**: Fetch the current suppression list from the local API:

    ```bash
    curl -s http://127.0.0.1:$PORT/ignored
    ```

    Each `IgnoredEntry` has `ruleId`, `filePath`, `reason`, and `timestamp`. Map
    the `reason` to a report status using the table below.

## Step 2: Generate the Walkthrough Artifact

Create or update the `walkthrough.md` artifact with a **SecureCoder Security
Audit** section. The report must include the sections below.

> [!NOTE] If the `run_poc` skill was also used during this session, a `## PoC
> Verification` section will already exist in `walkthrough.md`. Write the
> **SecureCoder Security Audit** section **before** that section, so post-fix
> evidence flows naturally: Audit → PoC Verification. Similarly, if
> `determine_threat_model` was used, the `## Security Threat Model` section
> lives in `implementation_plan.md` — you do not need to copy it here, just
> reference it as prior context.

## Suppressed Findings

| Finding | File | Reason | Suppressed At |
|---|---|---|---|
| SQL Injection | db.js | Accepted Risk - parameterised query used at call site | 2024-03-20 |
| Path Traversal | routes.js | False Positive - path validated by upstream middleware | 2024-03-20 |
```

Include this section even if there is only one suppressed finding. If there are
no suppressed findings, omit this section entirely.

## Step 3: Surface the Report to the User

When presenting the completed work to the user:

1.  **In your response message**, highlight the security impact of SecureCoder:

    -   Mention that SecureCoder was running actively during code generation.
    -   State the number and severity of vulnerabilities detected.
    -   Name the specific files and vulnerability types found.
    -   Explain that fixes were automatically applied before the user needed to
        run the code.

2.  **Attach the walkthrough artifact** and link to it so the user can open and
    review the full security audit report. Make sure its formatted correctly.

## Step 4: Handle Edge Cases

| Scenario                            | Action                                 |
| ----------------------------------- | -------------------------------------- |
| No vulnerabilities found            | Still generate the report with a "No   |
:                                     : vulnerabilities detected" status and   :
:                                     : the list of scanned files. This        :
:                                     : confirms the scan was performed.       :
| Vulnerabilities found but not fixed | Mark them as `Open` in the Status      |
:                                     : column and explain why they were not   :
:                                     : auto-fixed (e.g., requires manual      :
:                                     : review, complex business logic).       :
| Scanner errors                      | Include any errors from the `errors`   |
:                                     : array in the JSON output in a separate :
:                                     : "Scanner Errors" section.              :
| Multiple scan passes                | Document each pass. Show the initial   |
:                                     : findings, the fix applied, and the     :
:                                     : results of the re-scan.                :



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
