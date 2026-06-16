---
name: paid-ads-account-triage
description: Reviews Google Ads, Meta Ads, landing page, tracking, and business context to identify the top paid ads issues worth acting on first. Use when the user says the account is messy, performance is unclear, or they need a first-pass diagnosis before deeper audits.
---

# Paid Ads Account Triage

When you need the shared quality bar, use `../references/output-standard.md` and `../references/paid-ads-principles.md` if they are available.

## Use this skill when

The user needs a first-pass paid ads diagnosis across channels.

Common requests:

- "Audit this paid ads account."
- "Where should we start?"
- "Performance is down and I do not know why."
- "Find the biggest issue before we go deeper."

## Required input

Ask for what is available:

- Google Ads and Meta Ads summaries.
- Campaign, ad set, ad group, ad, or asset exports.
- Spend, conversions, CPA, ROAS, CVR, CTR, CPC, CPM.
- Landing page URL or screenshots.
- Tracking notes.
- CRM or sales feedback.
- Business goal and constraints.

## Analysis workflow

1. Identify the business result that matters.
2. Map spend by channel, campaign, and objective.
3. Check whether the reported conversion matches the business result.
4. Look for the largest spend, signal, creative, page, or lead quality issue.
5. Separate platform issues from offer, page, tracking, and follow-up issues.
6. Pick the top 3 issues by business impact, confidence, and effort.

## Output format

### Executive verdict

- Account state: healthy / needs review / high risk.
- Top issue.
- What to check next.

### Triage table

| Priority | Finding | Evidence | Confidence | Business impact | Next step |
|---|---|---|---|---|---|

### Missing data

List data that would change the diagnosis.

## Guardrails

- Do not present a single metric as the cause.
- Do not recommend channel cuts without spend and conversion context.
- Do not recommend budget increases until tracking and conversion quality are understood.
