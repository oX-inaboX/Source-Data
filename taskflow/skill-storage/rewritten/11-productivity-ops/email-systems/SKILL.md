---
name: email-systems
description: Email has the highest ROI of any marketing channel. $36 for every
---

# Email Systems

## When to Use

Use this skill when the request clearly matches the capabilities and patterns described above.

## Principles

- Transactional vs Marketing separation | Description: Transactional emails (password reset, receipts) need 100% delivery.
Marketing emails (newsletters, promos) have lower priority. Use separate
IP addresses and providers to protect transactional deliverability. | Examples: Good: Password resets via Postmark, marketing via ConvertKit | Bad: All emails through one SendGrid account
- Permission is everything | Description: Only email people who asked to hear from you. Double opt-in for marketing.
Easy unsubscribe. Clean your list ruthlessly. Bad lists destroy deliverability. | Examples: Good: Confirmed subscription + one-click unsubscribe | Bad: Scraped email list, hidden unsubscribe, bought contacts
- Deliverability is infrastructure | Description: SPF, DKIM, DMARC are not optional. Warm up new IPs. Monitor bounce rates.
Deliverability is earned through technical setup and good behavior. | Examples: Good: All DNS records configured, dedicated IP warmed for 4 weeks | Bad: Using free tier shared IP, no authentication records
- One email, one goal | Description: Each email should have exactly one purpose and one CTA. Multiple asks
means nothing gets clicked. Clear single action. | Examples: Good: "Click here to verify your email" (one button) | Bad: "Verify email, check out our blog, follow us on Twitter, refer a friend..."
- Timing and frequency matter | Description: Wrong time = low open rates. Too frequent = unsubscribes. Let users
set preferences. Test send times. Respect inbox fatigue. | Examples: Good: Weekly digest on Tuesday 10am user's timezone, preference center | Bad: Daily emails at random times, no way to reduce frequency

## SPF (Sender Policy Framework)

TXT record: v=spf1 include:_spf.google.com include:sendgrid.net ~all

## DKIM (DomainKeys Identified Mail)

TXT record provided by your email provider
Adds cryptographic signature to emails

## DMARC (Domain-based Message Authentication)

TXT record: v=DMARC1; p=quarantine; rua=mailto:dmarc@yourdomain.com

# Verify setup:
- Send test email to mail-tester.com
- Check MXToolbox for record validation
- Monitor DMARC reports

## Option 1: Dedicated IP (high volume)

- Get dedicated IP from your provider
- Warm it up slowly (start with 100/day)
- Maintain consistent volume

## Option 2: Transactional-only provider

- Postmark (very strict, great reputation)
- Includes shared pool with high standards

## Separate concerns:

- Transactional: Postmark or Resend
- Marketing: ConvertKit or Customer.io
- Never mix marketing and transactional

## Hard bounces:

Remove immediately on first occurrence
Invalid address, domain doesn't exist

## Soft bounces:

Retry 3 times over 72 hours
After 3 failures, treat as hard bounce

## Implementation:

```typescript
// Webhook handler for bounces
app.post('/webhooks/email', (req, res) => {
  const event = req.body;
  if (event.type === 'bounce') {
    await markEmailInvalid(event.email);
    await removeFromAllLists(event.email);
  }
});
```

## Monitor:

Track bounce rate by campaign
Alert if bounce rate exceeds 1%

## Visible:

- Above the fold in email footer
- Clear text, not hidden
- Not styled to be invisible

## One-click:

- Link directly unsubscribes
- No login required
- No "are you sure" hoops

## List-Unsubscribe header:

```
List-Unsubscribe: <mailto:unsubscribe@example.com>,
  <https://example.com/unsubscribe?token=xxx>
List-Unsubscribe-Post: List-Unsubscribe=One-Click
```

## Preference center:

Option to reduce frequency instead of full unsubscribe

## Explicit opt-in:

- User actively chooses to receive email
- Not pre-checked boxes
- Clear what they are signing up for

## Double opt-in:

- Confirmation email with link
- Only add to list after confirmation
- Best practice for marketing lists

## What you cannot do:

- Buy email lists
- Scrape emails from websites
- Add conference contacts without consent
- Use partner/customer lists without consent

## Transactional exception:

Password resets, receipts, account alerts
do not need marketing opt-in

## 60/40 rule:

- At least 60% text content
- Images for enhancement, not content

## Always include:

- Alt text on every image
- Key message in text, not just image
- Fallback for images-off view

## Test:

- Preview with images disabled
- Should still be usable

# Example:
```html
<img
  src="hero.jpg"
  alt="Save 50% this week - use code SAVE50"
  style="max-width: 100%"
/>
<p>Use code <strong>SAVE50</strong> to save 50% this week.</p>
```

## In HTML:

```html
<div style="display:none;max-height:0;overflow:hidden;">
  Your preview text here. This appears in inbox preview.
  <!-- Add whitespace to push footer text out -->
  &nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;
</div>
```

## With React Email:

```tsx
<Preview>
  Your preview text here. This appears in inbox preview.
</Preview>
```

## Best practices:

- Complement the subject line
- 40-100 characters optimal
- Create curiosity or value
- Different from first line of email

## Limitations

- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
