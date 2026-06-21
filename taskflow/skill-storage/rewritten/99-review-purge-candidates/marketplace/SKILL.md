---
name: marketplace
description: Vercel Marketplace expert guidance — discovering, installing, and building integrations, auto-provisioned environment variables, unified billing, and the vercel integration CLI. Use when consuming third-party services, building custom integrations, or managing marketplace resources on Vercel.
---

# Vercel Marketplace

## Unified Billing

Marketplace integrations use Vercel's unified billing system:

- **Single invoice**: All integration charges appear on your Vercel bill
- **Usage-based**: Pay for what you use, scaled per integration's pricing model
- **Team-level billing**: Charges roll up to the Vercel team account
- **No separate accounts**: No need to manage billing with each provider individually

```bash
# Check current usage balance for an integration
vercel integration balance datadog
vercel integration balance neon
```

## Common Integration Categories

| Category              | Popular Integrations                          | Auto-Provisioned Env Vars               |
| --------------------- | --------------------------------------------- | --------------------------------------- |
| Databases             | Neon, Supabase, PlanetScale, MongoDB, Turso   | `POSTGRES_URL`, `DATABASE_URL`          |
| Cache/KV              | Upstash Redis                                 | `KV_REST_API_URL`, `KV_REST_API_TOKEN`  |
| Auth                  | Clerk, Auth0, Descope                         | `CLERK_SECRET_KEY`, `AUTH0_SECRET`      |
| CMS                   | Sanity, Contentful, Storyblok, DatoCMS        | `SANITY_PROJECT_ID`, `CONTENTFUL_TOKEN` |
| Monitoring            | Datadog, Sentry, Checkly, New Relic           | `SENTRY_DSN`, `DD_API_KEY`             |
| Payments              | Stripe                                        | `STRIPE_SECRET_KEY`                     |
| Feature Flags         | LaunchDarkly, Statsig, Hypertune              | `LAUNCHDARKLY_SDK_KEY`                  |
| AI Agents & Services  | CodeRabbit, Braintrust, Sourcery, Chatbase    | varies by integration                   |
| Video                 | Mux                                           | `MUX_TOKEN_ID`, `MUX_TOKEN_SECRET`     |
| Messaging             | Resend, Knock, Novu                           | `RESEND_API_KEY`                        |
| Searching             | Algolia, Meilisearch                          | `ALGOLIA_APP_ID`, `ALGOLIA_API_KEY`    |
| Commerce              | Shopify, Swell, BigCommerce                   | `SHOPIFY_ACCESS_TOKEN`                  |

## Observability Integration Path

Marketplace observability integrations (Datadog, Sentry, Axiom, Honeycomb, etc.) connect to Vercel's **Drains** system to receive telemetry. Understanding the data-type split is critical for correct setup.

## Decision Matrix

| Need                                      | Use                                                | Why                                            |
| ----------------------------------------- | -------------------------------------------------- | ---------------------------------------------- |
| Add a database to your project            | `vercel integration add neon`                      | Auto-provisioned, unified billing              |
| Browse available services                 | `vercel integration discover`                      | CLI-native catalog search                      |
| Get setup steps for an integration        | `vercel integration guide <name> --framework <fw>` | Framework-specific, agent-friendly setup guide |
| CLI redirects to dashboard during install | `vercel integration open <name>`                   | Fallback to complete provider web flow         |
| Check integration usage/cost              | `vercel integration balance <name>`                | Billing visibility per integration             |
| Build a SaaS integration                  | Integration SDK + manifest                         | Full lifecycle management                      |
| Centralize billing                        | Marketplace integrations                           | Single Vercel invoice                          |
| Auto-inject credentials                   | Marketplace auto-provisioning                      | No manual env var management                   |
| Add observability vendor                  | `vercel integration add <vendor>`                  | Auto-creates log/trace drains                  |
| Export Speed Insights / Web Analytics     | Manual drain via REST API                          | Not auto-configured by vendor install          |
| Manage integrations programmatically      | Vercel REST API                                    | `/v1/integrations` endpoints                   |
| Test integration locally                  | `vercel dev`                                       | Local development server with Vercel features  |

## Cross-References

- **Drain configuration, payload formats, signature verification** → `⤳ skill: observability`
- **Drains REST API endpoints** → `⤳ skill: vercel-api`
- **CLI log streaming (`--follow`, `--since`, `--level`)** → `⤳ skill: vercel-cli`
- **Safe project setup sequencing (link, env pull, then run db/dev)** → `⤳ skill:bootstrap`
- **Headless CMS integrations (Sanity, Contentful)** → `⤳ skill:cms`

## Official Documentation

- [Vercel Marketplace](https://vercel.com/marketplace)
- [Building Integrations](https://vercel.com/docs/integrations)
- [Integration CLI](https://vercel.com/docs/cli/integration)
- [Integration Webhooks](https://vercel.com/docs/integrations#webhooks)
- [Environment Variables](https://vercel.com/docs/environment-variables)
- [Drains Overview](https://vercel.com/docs/drains)
- [Drains Security](https://vercel.com/docs/drains/security)



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
