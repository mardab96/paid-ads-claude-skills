---
name: tracking-signal-quality-audit-paid-ads
description: Audits paid ads tracking and signal quality across Google Ads, Meta Ads, GA4, GTM, Pixel, Conversions API, offline conversions, CRM stages, and native platform integrations. Use before scaling, after tracking changes, or when reported results look suspicious.
---

# Tracking and Signal Quality Audit - Paid Ads

When you need the shared quality bar, use `../references/output-standard.md` and `../references/paid-ads-principles.md` if they are available.

## Use this skill when

The user needs to know whether ad platforms are receiving the right conversion signal.

## Required input

Ask for any available source:

- Google Ads conversion actions.
- Meta Events Manager diagnostics.
- GA4 key events.
- GTM notes or container export.
- Pixel and CAPI status.
- CRM or offline conversion imports.
- Shopify, WooCommerce, HubSpot, CallRail, or other native integration notes.
- Auto-tagging, GCLID, GBRAID, WBRAID, UTM, redirect, or tracking template notes.
- Consent mode, enhanced conversions, server-side tagging, or custom domain notes.
- Business conversion hierarchy.

## Analysis workflow

1. Map the business conversion ladder.
2. Map each platform event and source.
3. Check primary optimization event fit.
4. Check duplication risk across tags, imports, server events, and native apps.
5. Check missing deeper outcomes such as qualified lead, purchase value, call quality, or closed won.
6. Check whether click IDs and UTMs survive redirects, templates, cookie banners, and landing page changes.
7. Check data delays and attribution differences before calling a platform mismatch an error.
8. If server-side tagging is used, check ownership, custom domain, consent handling, and redundancy.
9. Decide if the account is ready for bidding or budget changes.

## Output format

### Signal verdict

Ready / needs review / high risk.

### Event map

| Event | Source | Platform | Business value | Used for optimization | Issue |
|---|---|---|---|---|---|

### Issues

| Priority | Issue | Evidence | Why it matters | Owner |
|---|---|---|---|---|

## Guardrails

- Do not claim tracking is broken without evidence.
- Do not assume GA4, Google Ads, and Meta should match exactly.
- Do not recommend scaling if the optimization event is weak or duplicated.
