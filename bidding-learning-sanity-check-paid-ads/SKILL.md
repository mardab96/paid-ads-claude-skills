---
name: bidding-learning-sanity-check-paid-ads
description: Reviews bid strategy, learning status, conversion volume, budget, optimization event quality, and recent changes across Google Ads and Meta Ads. Use before changing bid strategy, scaling budget, or diagnosing unstable delivery.
---

# Bidding and Learning Sanity Check - Paid Ads

## Use this skill when

The user wants to know if bidding or learning setup makes sense.

## Required input

- Bid strategy or campaign objective.
- Optimization event.
- Conversion volume by campaign.
- Budget and spend pacing.
- Learning status.
- Recent changes.
- Tracking confidence.

## Analysis workflow

1. Match bid strategy to conversion volume.
2. Check if budget supports the current learning setup.
3. Check whether the optimization event is deep enough and clean enough.
4. Identify campaigns stuck in learning or constrained by budget.
5. Recommend hold, simplify, change event, adjust budget, or investigate.

## Output format

| Campaign | Current setup | Issue | Evidence | Recommendation | Risk |
|---|---|---|---|---|---|

## Guardrails

- Do not recommend bid changes before checking signal quality.
- Do not recommend frequent changes that reset learning.
- Do not assume automation is bad because performance is unstable.
