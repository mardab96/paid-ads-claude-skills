---
name: lead-quality-feedback-loop-paid-ads
description: Connects paid ads platform leads to CRM, sales, call, or qualification feedback to identify lead quality problems, wrong optimization events, weak targeting, offer mismatch, and follow-up gaps. Use when ads generate leads but sales says they are poor.
---

# Lead Quality Feedback Loop - Paid Ads

When you need the shared quality bar, use `../references/output-standard.md` and `../references/paid-ads-principles.md` if they are available.

## Use this skill when

The user needs to understand lead quality from paid ads.

## Required input

- Platform lead volume and CPA.
- CRM stages or lead status.
- Sales notes.
- Disqualification reasons.
- Call recordings summary or call quality notes.
- Lead source and campaign mapping.
- Current optimization event.

## Analysis workflow

1. Map platform lead to sales outcome.
2. Calculate qualification rate where possible.
3. Cluster poor lead reasons.
4. Check if campaign, offer, form, tracking, or follow-up is likely responsible.
5. Recommend feedback signal improvements.

## Output format

| Lead issue | Evidence | Likely source | Business impact | Fix | Confidence |
|---|---|---|---|---|---|

## Guardrails

- Do not blame paid ads if sales feedback is anecdotal.
- Do not blame sales without response-time or follow-up data.
- Mark missing source mapping clearly.
