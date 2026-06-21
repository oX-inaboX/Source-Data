---
name: saas-integrations
description: SaaS platform integrations: Google Workspace (Gmail, Calendar, Drive, Sheets, Docs), Airtables (REST API), and Teams Meeting Pipeline (Microsoft Graph). Covers OAuth setup, CRUD operations, and common workflows.
---

# SaaS Integrations

## Shared SaaS Principles

1. **Auth first.** Always verify credentials before attempting operations.
2. **Read before write.** For mutations, confirm the target record/event with the user.
3. **Batch when possible.** Combine operations to stay under rate limits.
4. **Soft-delete by default.** Prefer trash over permanent delete; let the user confirm destructive ops.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
