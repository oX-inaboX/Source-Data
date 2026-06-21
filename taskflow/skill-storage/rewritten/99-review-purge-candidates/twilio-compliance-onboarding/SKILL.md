---
name: twilio-compliance-onboarding
description: >
---

# Twilio Compliance Onboarding

## Overview

Most Twilio channels require registration or approval before traffic flows. **Skipping this step is the #1 onboarding mistake** — developers build first, then discover messages are blocked or calls labeled as spam.

**Lifecycle:** Choose numbers/senders (`twilio-numbers-senders`) → Register them (this skill) → Follow traffic rules (`twilio-compliance-traffic`)

---

## A2P 10DLC — Deep Dive

A2P 10DLC is the most common program and the most common source of onboarding delays.

## Toll-Free Verification

Required for US/Canada toll-free SMS. Simpler than A2P 10DLC.

- Submit via Console (Active Numbers → Regulatory Information tab) or [API](https://www.twilio.com/docs/messaging/compliance/toll-free/api-onboarding)
- Requires: paid account, Customer Profile, business name, website, use case description, sample message, opt-in type
- **Unverified toll-free numbers cannot send SMS to US/Canada** — status shows "Restricted"
- If rejected: resubmit within 7 days for priority review. After 7 days, number reverts to Restricted and resubmission goes to back of queue
- ISVs must have an approved Primary Business Profile before submitting for secondary customers
- 527 political organizations require Campaign Verify tokens before Console submission
- Don't use multiple toll-free numbers for the same use case ("snowshoeing")

**Docs:** [Console onboarding](https://www.twilio.com/docs/messaging/compliance/toll-free/console-onboarding) | [Why rejected?](https://help.twilio.com/articles/9321443984155-Why-Was-My-Toll-Free-Verification-Rejected-)

---

## RCS Onboarding

4-6 weeks minimum. RCS has a detailed 7-part compliance process covering sender profile, privacy/ToS, eligibility, campaign details, opt-in/consent, sample messages, and common rejection reasons.

**See `twilio-rcs-messaging` for the full onboarding guide, sending patterns, and device support.**

Quick summary: Create RCS Sender in Console → complete compliance submission → Twilio specialist reviews → Google + carrier approval → add to Messaging Service → go live.

**Docs:** [RCS onboarding](https://www.twilio.com/docs/rcs/onboarding) | [Compliance guide](https://help.twilio.com/articles/49174994355355-RCS-Compliance-Onboarding-Guide) | [Regional availability](https://www.twilio.com/docs/rcs/regional)

---

## CANNOT

- **Cannot skip A2P registration for US 10DLC** — Mandatory for all senders, no exceptions for small volume
- **Cannot register Sole Proprietor A2P via API** — Console only
- **Cannot combine unrelated use cases without Mixed campaign** — Use the "Mixed" use case category to register 2-5 sub-use cases under one campaign
- **Cannot require A2P registration for Verify traffic** — Twilio Verify is exempt from A2P registration
- **Cannot use voice trust programs without Trust Hub** — All voice programs require an approved Trust Hub Primary Customer Profile
- **Cannot use Branded Calling on landlines** — Mobile-only. US: Public Beta (T-Mobile, Verizon). Non-US: availability varies by country and carrier — check eligibility for your specific numbers. Use CNAM for landlines.

---

## Next Steps

- **Channel overview and onboarding guide:** `twilio-messaging-overview`
- **Choose the right number type first:** `twilio-numbers-senders`
- **Follow traffic rules after registration:** `twilio-compliance-traffic`
- **Set up Messaging Services for number pools:** `twilio-messaging-services`
- **Send SMS after registration:** `twilio-sms-send-message`
- **Secure your account:** `twilio-security-hardening`



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
