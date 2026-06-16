---
name: campaign-structure-debt-audit-paid-ads
description: Audits paid ads account structure across Google Ads and Meta Ads to find fragmentation, duplicated campaign roles, stale tests, mixed intent, weak naming, and budget split issues. Use before account cleanup, scaling, or weekly planning.
---

# Campaign Structure Debt Audit - Paid Ads

When you need the shared quality bar, use `../references/output-standard.md` and `../references/paid-ads-principles.md` if they are available.

## Use this skill when

The user suspects the account structure is hurting performance or making decisions slow.

## Required input

- Campaign and ad group or ad set exports.
- Objective, bid strategy, budget, status, naming, date created.
- Spend and conversions by campaign.
- Audience, keyword, asset group, or placement notes where available.

## Analysis workflow

1. Map each campaign's job.
2. Identify duplicated roles.
3. Find under-volume campaigns that cannot learn.
4. Find over-consolidated campaigns with mixed intent or mixed offer.
5. Flag stale experiments and legacy debt.
6. Propose cleanup actions with risk.

## Output format

| Campaign | Current role | Issue | Evidence | Proposed action | Risk |
|---|---|---|---|---|---|

End with:

- merge candidates
- keep separate candidates
- archive candidates
- needs_data

## Guardrails

- Do not recommend consolidation only because there are many campaigns.
- Do not recommend splitting only because reporting is messy.
- Consider learning history before structural changes.
