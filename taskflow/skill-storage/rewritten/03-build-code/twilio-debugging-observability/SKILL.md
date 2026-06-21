---
name: twilio-debugging-observability
description: >
---

# Twilio Debugging Observability

## Overview

Twilio provides several layers of debugging and observability: the Console Debugger for interactive troubleshooting, the Monitor REST API for programmatic alert queries, Event Streams for real-time error streaming, and status callbacks for per-resource delivery tracking. This skill covers the systematic approach to diagnosing issues and setting up production monitoring.


---

## Prerequisites

- Twilio account with `TWILIO_ACCOUNT_SID` and `TWILIO_AUTH_TOKEN` -- see `twilio-iam-auth-setup`
- SDK: `pip install twilio requests` / `npm install twilio`
- For Event Streams: a publicly accessible HTTPS endpoint or AWS Kinesis stream

---

## Quickstart

Check for recent errors on your account using the Monitor Alerts API.

**Python**
```python
import os
from twilio.rest import Client

client = Client(os.environ["TWILIO_ACCOUNT_SID"], os.environ["TWILIO_AUTH_TOKEN"])

alerts = client.monitor.alerts.list(log_level="error", limit=10)
for alert in alerts:
    print(f"{alert.date_created}: [{alert.error_code}] {alert.alert_text}")
```

**Node.js**
```node
const twilio = require("twilio");
const client = twilio(process.env.TWILIO_ACCOUNT_SID, process.env.TWILIO_AUTH_TOKEN);

const alerts = await client.monitor.alerts.list({ logLevel: "error", limit: 10 });
alerts.forEach(a => {
    console.log(`${a.dateCreated}: [${a.errorCode}] ${a.alertText}`);
});
```

---

## Monitoring Checklist

Set up before going to production:

| What to monitor | How | Alert threshold |
|---|---|---|
| Webhook errors | Debugger webhook or Event Streams (`com.twilio.error-logs.error.logged`) | Any error |
| Message delivery failures | Status callback `failed`/`undelivered` | > 2% failure rate |
| Call completion rate | Status callback `completed` vs total | < 95% completion |
| Webhook response time | Your APM (DataDog, New Relic) | p95 > 5 seconds |
| 429 rate limit hits | Count in your backoff handler | > 5% of requests |
| Account configuration changes | Monitor Events API | Any unexpected change |
| Recording failures | Recording status callback `failed`/`absent` | Any failure |

---

## CANNOT

- **Cannot fetch more than 10,000 alerts per request** — Use date range filters for large accounts
- **Cannot get full HTTP request/response from alert list** — Only available when fetching a single alert by SID
- **Cannot combine multiple filters on Events API** — One additional field (ResourceSid, ActorSid, SourceIpAddress) plus date range per request
- **Cannot delete an Event Streams sink before its subscription** — Must delete the subscription first
- **Cannot guarantee status callback delivery or order** — Best-effort. Use composite keys for idempotency.
- **Cannot rely on a static error code list** — New error codes are added without notice. Always link to the full reference rather than hardcoding.

---

## Next Steps

- **Webhook architecture:** `twilio-webhook-architecture`
- **Scale webhook handling:** `twilio-reliability-patterns`
- **Compliance monitoring:** `twilio-compliance-traffic`
- **Credential security:** `twilio-iam-auth-setup`



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
