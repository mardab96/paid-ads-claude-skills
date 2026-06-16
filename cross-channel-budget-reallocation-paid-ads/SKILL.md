---
name: cross-channel-budget-reallocation-paid-ads
description: Builds a Google Ads and Meta Ads budget reallocation plan using performance, conversion quality, tracking confidence, channel role, and business constraints. Use when the user asks where to add, hold, reduce, or pause spend across paid channels.
---

# Cross-Channel Budget Reallocation - Paid Ads

When you need the shared quality bar, use `../references/output-standard.md` and `../references/paid-ads-principles.md` if they are available.

## Use this skill when

The user needs a budget decision across paid channels.

Common requests:

- "Where should we move budget?"
- "Should we scale Google or Meta?"
- "Which campaigns should lose spend?"
- "Build a reallocation plan."

## Required input

- Current spend by channel and campaign.
- CPA, ROAS, conversion volume, CVR, CTR, CPC, CPM.
- Lead quality or revenue by source, if available.
- Tracking confidence.
- Budget constraints.
- Sales or inventory constraints.

## Analysis workflow

1. Map each channel role: capture demand, create demand, remarketing, testing, retention.
2. Rank campaigns by business result, not only platform conversions.
3. Check tracking confidence and lead quality.
4. Identify campaigns safe to scale, hold, reduce, or pause.
5. Add monitoring triggers and rollback conditions.

## Output format

### Budget verdict

- Scale candidates.
- Hold candidates.
- Reduction candidates.
- Pause candidates.

### Reallocation table

| Campaign | Current spend | Proposed action | Reason | Risk | Monitoring trigger |
|---|---:|---|---|---|---|

## Guardrails

- Do not move budget based only on CPA if conversion quality differs.
- Do not cut learning campaigns without checking role and time window.
- Do not recommend aggressive scaling when signal quality is weak.
