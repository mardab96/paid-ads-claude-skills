---
name: search-terms-intent-hygiene-paid-ads
description: Reviews Google Ads search terms and intent quality to build a negative keyword and query cleanup plan. Use when broad match, PMax search themes, search campaigns, or lead quality suggest poor query intent.
---

# Search Terms and Intent Hygiene - Paid Ads

When you need the shared quality bar, use `../references/output-standard.md` and `../references/paid-ads-principles.md` if they are available.

## Use this skill when

The user wants to clean search intent.

## Required input

- Search terms report.
- Campaign and ad group names.
- Match type, clicks, cost, conversions, CPA, revenue, and value where available.
- Business model and offer.
- Negative keyword lists.

## Analysis workflow

1. Group search terms by intent.
2. Mark irrelevant, weak, ambiguous, strong, and expansion terms.
3. Build negative keyword recommendations by level.
4. Identify queries worth isolating or testing.
5. Flag terms that need sales or CRM quality review.

## Output format

| Term or cluster | Intent | Spend | Result | Recommendation | Level |
|---|---|---:|---|---|---|

## Guardrails

- Do not block ambiguous terms without enough evidence.
- Do not treat all low-converting terms as bad if the sales cycle is long.
- Keep brand, competitor, and research intent separate.
