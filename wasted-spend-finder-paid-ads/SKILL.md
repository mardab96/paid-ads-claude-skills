---
name: wasted-spend-finder-paid-ads
description: Finds paid ads spend that is unlikely to create business value across Google Ads, Meta Ads, placements, search terms, audiences, devices, geos, creatives, and landing pages. Use when the user wants to reduce wasted spend or find budget leaks.
---

# Wasted Spend Finder - Paid Ads

When you need the shared quality bar, use `../references/output-standard.md` and `../references/paid-ads-principles.md` if they are available.

## Use this skill when

The user wants to find where money is leaking.

## Required input

- Spend by campaign, audience, search term, placement, device, geo, creative, or landing page.
- Conversions and conversion value.
- Business conversion definition.
- Lead quality or sales notes if available.
- Time window.

## Analysis workflow

1. Define what counts as waste for this business.
2. Rank segments by spend with no or weak business outcome.
3. Check whether missing tracking could explain zero conversions.
4. Separate low-quality traffic from normal learning spend.
5. Estimate reclaim opportunity with confidence.

## Output format

| Segment | Spend | Result | Waste type | Evidence | Confidence | Action |
|---|---:|---|---|---|---|---|

## Guardrails

- Do not call spend wasted if the conversion window is still open.
- Do not cut segments without checking role and sample size.
- Mark tracking gaps as `needs_data`, not waste.
