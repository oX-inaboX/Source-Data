---
name: saas-integrations
description: "SaaS platform integrations: Google Workspace (Gmail, Calendar, Drive, Sheets, Docs), Airtables (REST API), and Teams Meeting Pipeline (Microsoft Graph). Covers OAuth setup, CRUD operations, and common workflows."
version: 1.0.0
author: ox
---

# SaaS Integrations

Umbrella skill for third-party SaaS platform integrations. Each subsection covers one platform's API, auth setup, and common operations.

## Subsections

### 1. Google Workspace (`google-workspace`)
Gmail, Calendar, Drive, Contacts, Sheets, and Docs via OAuth2. See `references/google-workspace.md`.

**When:** Email, calendar, drive files, spreadsheets, documents.
**Auth:** OAuth2 via `setup.py` → `google_token.json`.
**Key refs:** `references/gmail-search-syntax.md`
**Scripts:** `scripts/google_api.py`, `scripts/setup.py`

### 2. Airtable (`airtable`)
Airtable REST API via curl. Records CRUD, filters, upserts. See `references/airtable.md`.

**When:** Database-like records, project tracking, CRM-like data.
**Auth:** Personal Access Token (PAT) in `$AIRTABLE_API_KEY`.
**Rate limit:** 5 req/sec/base.

### 3. Teams Meeting Pipeline (`teams-meeting-pipeline`)
Summarize Teams meetings via Microsoft Graph. See `references/teams-meeting-pipeline.md`.

**When:** Meeting summaries, action items, transcript extraction.
**Auth:** Azure AD app registration → `MSGRAPH_TENANT_ID`, `MSGRAPH_CLIENT_ID`, `MSGRAPH_CLIENT_SECRET`.
**CLI:** `hermes teams-pipeline <command>`
**Pitfall:** Graph subscriptions expire in 72 hours — must auto-renew.

## Shared SaaS Principles

1. **Auth first.** Always verify credentials before attempting operations.
2. **Read before write.** For mutations, confirm the target record/event with the user.
3. **Batch when possible.** Combine operations to stay under rate limits.
4. **Soft-delete by default.** Prefer trash over permanent delete; let the user confirm destructive ops.


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
