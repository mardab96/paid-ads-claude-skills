---
name: performance-anomaly-explainer-paid-ads
description: Explains paid ads performance spikes and drops using baseline comparison, variance, volume, tracking changes, auction shifts, creative changes, landing page changes, and seasonality. Use when CPA, ROAS, CVR, CPC, CPM, or lead volume changes suddenly.
---

# Performance Anomaly Explainer - Paid Ads

When you need the shared quality bar, use `../references/output-standard.md` and `../references/paid-ads-principles.md` if they are available.

## Use this skill when

The user asks why performance changed.

## Required input

- Metric that changed.
- Date range of change.
- Baseline period.
- Campaign and channel breakdown.
- Recent changes.
- Spend, impressions, clicks, conversions, CPA, ROAS, CVR, CTR, CPC, CPM.
- Tracking or site changes.

## Analysis workflow

1. Define the anomaly and baseline.
2. Check sample size and normal variance.
3. Split by channel, campaign, device, geo, audience, creative, and landing page where possible.
4. Check recent changes and tracking events.
5. Produce likely explanations with confidence.

## Output format

| Hypothesis | Evidence | Confidence | How to verify | Action |
|---|---|---|---|---|

## Guardrails

- Do not overreact to one day of data.
- Do not claim causality from correlation.
- Do not ignore tracking or conversion lag.
