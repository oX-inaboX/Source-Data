---
name: agentphone
description: Build AI phone agents with AgentPhone API. Use when the user wants to make phone calls, send/receive SMS, manage phone numbers, create voice agents, set up webhooks, or check usage — anything related to telephony, phone numbers, or voice AI.
---

# AgentPhone

## When to Use

- Use when the user wants to create or manage AI phone agents, voice agents, or telephony automations
- Use when the user needs to buy, assign, release, or inspect phone numbers tied to an agent workflow
- Use when the user wants to place outbound calls, inspect transcripts, or send and receive SMS through AgentPhone
- Use when the user is configuring webhooks, hosted voice mode, or account-level usage for AgentPhone
- Use only with explicit user intent before actions that spend money, send messages, place calls, or release phone numbers

**Base URL:** `https://api.agentphone.to/v1`

**Docs:** [docs.agentphone.to](https://docs.agentphone.to)

**Console:** [agentphone.to](https://agentphone.to)

---

## How It Works

AgentPhone lets you create AI agents that can make and receive phone calls and SMS messages. Here's the full lifecycle:

1. You sign up at [agentphone.to](https://agentphone.to) and get an API key
2. You create an **Agent** — this is the AI persona that handles calls and messages
3. You buy a **Phone Number** and attach it to the agent
4. You configure a **Webhook** (for custom logic) or use **Hosted Mode** (built-in LLM handles the conversation)
5. Your agent can now make outbound calls, receive inbound calls, and send/receive SMS

```
Account
└── Agent (AI persona — owns numbers, handles calls/SMS)
    ├── Phone Number (attached to agent)
    │   ├── Call (inbound/outbound voice)
    │   │   └── Transcript (call recording text)
    │   └── Message (SMS)
    │       └── Conversation (threaded SMS exchange)
    └── Webhook (per-agent event delivery)
Webhook (project-level event delivery)
```

## Authentication

All API requests require your API key in the `Authorization` header:

```
Authorization: Bearer YOUR_API_KEY
```

Get your API key at [agentphone.to](https://agentphone.to).

---

## Webhook Events

When a call or message comes in, AgentPhone sends an HTTP POST to your webhook URL with the event payload.

## Response Format

**Success:**

```json
{
  "id": "resource_id",
  "..."
}
```

**List:**

```json
{
  "data": [...],
  "total": 42
}
```

**Error:**

```json
{
  "detail": "Description of what went wrong"
}
```

**Common status codes:**

| Code | Meaning |
|------|---------|
| `200` | Success |
| `201` | Created |
| `400` | Bad request (validation error, missing params) |
| `401` | Unauthorized (missing or invalid API key) |
| `402` | Payment required (insufficient balance) |
| `404` | Resource not found |
| `429` | Rate limited |
| `500` | Server error |

---

## Ideas: What You Can Build

Now that your agent has a phone number, here are things you can do:

- **Appointment scheduling** — Call businesses to book appointments on your human's behalf. Handle the back-and-forth conversation autonomously.
- **Customer support hotline** — Set up an agent with a system prompt that knows your product. It handles inbound calls 24/7.
- **Outbound sales calls** — Make calls to leads with a tailored pitch. Check transcripts to see how each call went.
- **SMS notifications** — Send appointment reminders, order updates, or alerts to your users via SMS.
- **Phone verification** — Call or text users to verify their phone numbers during signup.
- **IVR replacement** — Replace clunky phone trees with a conversational AI that understands natural language.
- **Meeting reminders** — Call or text participants before meetings to confirm attendance.
- **Lead qualification** — Call inbound leads, ask qualifying questions, and log the results.
- **Personal assistant** — Give your AI a phone number so it can handle calls and texts on your behalf — scheduling, reminders, and follow-ups.

These are starting points. Having your own phone number means your agent can do anything a human can do over the phone, autonomously.

---

## Additional Resources

- [API Reference](https://docs.agentphone.to/api-reference)
- [Official Docs](https://docs.agentphone.to)
- [Console](https://agentphone.to)

## Limitations

- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
