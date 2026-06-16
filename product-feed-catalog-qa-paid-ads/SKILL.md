---
name: product-feed-catalog-qa-paid-ads
description: Reviews product feed, catalog, and merchant diagnostics for paid ads issues affecting Shopping, Performance Max, Advantage+ catalog, dynamic product ads, and ecommerce paid traffic. Use when product ads underperform or feed quality is suspected.
---

# Product Feed and Catalog QA - Paid Ads

When you need the shared quality bar, use `../references/output-standard.md` and `../references/paid-ads-principles.md` if they are available.

## Use this skill when

The user runs ecommerce paid ads and suspects feed or catalog issues.

## Required input

- Google Merchant Center diagnostics.
- Meta catalog diagnostics.
- Product feed export.
- Disapproved or limited products.
- Product titles, descriptions, images, prices, availability.
- Product performance by SKU or item group.

## Analysis workflow

1. Identify feed errors and warnings.
2. Map affected products to spend and revenue.
3. Check title, image, price, availability, category, and variant issues.
4. Identify products that should be excluded or fixed before scaling.
5. Prioritize fixes by revenue and spend impact.

## Output format

| Product or issue | Platform | Evidence | Impact | Fix | Priority |
|---|---|---|---|---|---|

## Guardrails

- Do not recommend feed edits without checking business and inventory impact.
- Do not treat all diagnostics as equal.
- Do not promise approval outcomes.
