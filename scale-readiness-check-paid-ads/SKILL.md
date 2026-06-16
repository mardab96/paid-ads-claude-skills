---
name: scale-readiness-check-paid-ads
description: Checks if a paid ads account is ready for more budget using conversion quality, tracking confidence, creative capacity, landing page capacity, bidding stability, marginal CPA or ROAS, and business constraints. Use before increasing spend.
---

# Scale Readiness Check - Paid Ads

When you need the shared quality bar, use `../references/output-standard.md` and `../references/paid-ads-principles.md` if they are available.

## Use this skill when

The user wants to increase budget or decide if scaling is safe.

## Required input

- Current budget and proposed increase.
- CPA, ROAS, CVR, conversion volume, revenue, or lead quality.
- Tracking confidence.
- Creative fatigue status.
- Landing page or checkout conversion.
- Sales, inventory, or delivery constraints.

## Analysis workflow

1. Check if the current result is real enough to scale.
2. Check tracking and business signal quality.
3. Check creative and landing page capacity.
4. Check bidding and learning stability.
5. Recommend scale, hold, fix first, or test small.

## Output format

### Scale verdict

Scale / test small / hold / fix first.

| Gate | Status | Evidence | Risk |
|---|---|---|---|

### Plan

| Step | Budget change | Monitoring trigger | Rollback |
|---|---:|---|---|

## Guardrails

- Do not recommend scaling if tracking or lead quality is weak.
- Do not ignore operational constraints.
- Do not recommend large jumps without monitoring triggers.
