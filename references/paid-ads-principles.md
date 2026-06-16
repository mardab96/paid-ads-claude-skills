# Paid ads principles

Use this when a skill needs a stricter paid ads quality bar.

## Evidence before diagnosis

Before naming a cause, check:

- date range
- sample size
- conversion lag
- tracking or site changes
- campaign changes
- budget changes
- creative changes
- offer or landing page changes
- seasonality or auction pressure
- business outcome quality

If the evidence is thin, label the finding as `hypothesis` or `needs_data`.

## Conversion and signal quality

Do not recommend scaling, bid strategy changes, or major budget moves until the optimization event is understood.

Check:

- the business conversion that matters
- platform conversion used for optimization
- primary vs secondary conversion role
- browser, server, import, native app, or CRM source
- possible duplicate counting
- consent and privacy constraints
- whether a deeper quality signal exists

For Google Ads, remember that conversion measurement can come from tags, phone calls, app actions, local actions, imports, and other sources.

For Meta Ads, browser and server events need clear event naming and deduplication logic where the same action is sent through both paths.

## Creative and landing page

Do not diagnose creative from frequency alone.

Check:

- CTR, CPC, CPM, CPA, CVR, spend, and conversion trend
- concept-level performance, not only ad IDs
- message match between ad and landing page
- whether the page contains the promise from the ad
- proof, objections, trust, form friction, and mobile friction

## Budget and scaling

A scale recommendation needs:

- stable enough conversion volume
- acceptable signal quality
- clear business value
- creative or inventory capacity
- monitoring triggers
- rollback conditions

Avoid large budget jumps unless the user explicitly accepts the risk.

## Experiments

A useful experiment readout needs:

- hypothesis
- primary metric
- control and variant
- start and end dates
- spend and sample
- tracking confidence
- confounders
- decision: scale, iterate, hold, stop, or rerun

Do not declare a winner from shallow conversion data if sales quality or revenue disagrees.
