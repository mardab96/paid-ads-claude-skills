---
name: offer-message-match-audit-paid-ads
description: Checks whether paid ads, landing pages, lead forms, emails, and sales follow-up communicate the same offer, promise, audience, proof, CTA, and next step. Use when paid traffic gets clicks but low conversion or poor lead quality.
---

# Offer and Message Match Audit - Paid Ads

When you need the shared quality bar, use `../references/output-standard.md` and `../references/paid-ads-principles.md` if they are available.

## Use this skill when

The user wants to know whether the funnel sells one clear promise.

## Required input

- Ad copy and creative.
- Landing page copy.
- Lead form questions.
- Email or sales follow-up, if available.
- Customer segment and offer.
- Performance by angle, if available.

## Analysis workflow

1. Extract promise, audience, pain, proof, mechanism, and CTA from each funnel step.
2. Find mismatches between ad, page, form, and follow-up.
3. Identify overpromises, vague claims, and missing proof.
4. Recommend copy or funnel fixes.

## Output format

| Funnel step | Current message | Mismatch | Risk | Fix |
|---|---|---|---|---|

## Guardrails

- Do not create new proof.
- Do not rewrite the full funnel unless asked.
- Keep recommendations tied to the existing offer.
