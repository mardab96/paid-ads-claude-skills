# Copy-paste prompts

## Paid ads account triage

```text
Review this paid ads account and find the top 3 issues worth acting on this week.

Business model:
[ecommerce / B2B lead gen / local services / SaaS / other]

Goal:
[sales / qualified leads / calls / demo requests / revenue / other]

Data attached:
[Google Ads exports / Meta Ads exports / GA4 / CRM notes / landing page URL / screenshots]

Constraints:
[budget / margin / sales capacity / legal / creative capacity / tracking limits]
```

## Lead quality feedback loop

```text
Check whether our paid ads are generating the right kind of leads.

Platform reports:
[paste Google Ads or Meta Ads summary]

CRM or sales feedback:
[paste lead quality notes, stages, disqualification reasons, call notes, deal status]

What I need:
Tell me if the issue looks like traffic quality, offer mismatch, weak follow-up, tracking, or missing qualification signal.
```

## Scale readiness

```text
Decide whether this account is ready for more budget.

Current spend:
[daily/monthly]

Current result:
[CPA / ROAS / CVR / qualified lead rate / revenue]

Recent changes:
[budget, creative, landing page, tracking, offer, bid strategy]

Data attached:
[exports or screenshots]

Output:
Give me a scale / hold / fix verdict with the risk to monitor.
```

## Wasted spend finder

```text
Find where this account is leaking money.

Business conversion:
[what a real result is: purchase / qualified lead / booked call]

Target CPA or ROAS:
[number]

Data attached:
[segment exports: campaigns, placements, search terms, audiences, geos, devices]

Constraints:
[what cannot be cut: brand terms, contractual placements, test budgets]
```

## Search terms and intent hygiene

```text
Clean up the search intent in this account.

Business model:
[what you sell and to whom]

Data attached:
[search terms report with cost, clicks, conversions; current negative lists]

Target CPA:
[number]

Output:
Negative keyword plan by level (ad group / campaign / shared list), with the evidence floor stated per negation.
```

## Performance anomaly explainer

```text
Explain why [metric] changed on [date range].

Baseline:
[normal period for comparison, or "use trailing 28 days"]

Data attached:
[daily exports by campaign; change log for the window]

Recent changes:
[budget, creative, landing page, tracking, promo, seasonality]

Output:
First tell me whether this is even an anomaly at my volume, then ranked hypotheses with how to verify each.
```

## Bidding and learning sanity check

```text
Check whether my bidding setup makes sense before I change anything.

Data attached:
[per campaign: bid strategy, target, conversions last 30 days, budget, learning status]

Optimization event:
[what the platform optimizes toward, and whether it is the real business result]

Recent changes:
[target moves, strategy changes, budget jumps in the last 2 weeks]
```

## Creative fatigue and angle review

```text
Tell me if creative is the problem, and what to replace.

Data attached:
[ad-level export for 30-60 days: spend, frequency, CTR, CPM, CPA per ad]

Target CPA:
[number]

Creative context:
[names or descriptions of concepts; comment samples if available]

Output:
Status per concept with the evidence, and replacement angles only for what earned them.
```

## Campaign structure debt audit

```text
Audit this account structure before we scale.

Data attached:
[campaign and ad set/group export with objectives, budgets, conversions, learning status]

Business context:
[why campaigns are split the way they are, if known; reporting constraints]

Output:
Merge / keep / archive per campaign with the volume math, plus migration mechanics for every merge.
```

## Cross-channel budget reallocation

```text
Build a budget reallocation plan across Google and Meta.

Business result:
[the number that matters, and its source of truth: CRM / backend / platform]

Data attached:
[per channel and campaign: spend, conversions, CPA/ROAS for 30 days]

Constraints:
[max weekly shift, channel roles that must stay covered, seasonality]
```

## Landing page conversion review

```text
Review this landing page for paid traffic.

Page:
[URL or screenshots, mobile and desktop]

The ad sending traffic:
[copy and creative, or a description of the promise]

Data attached:
[clicks and conversions per URL if available]

Output:
Findings by severity (blocker / major / minor), priority-ordered, direction-only impact estimates unless a benchmark exists.
```

## Offer and message match audit

```text
Check whether my funnel says one thing all the way through.

Funnel steps attached:
[ad copy, landing page, form, follow-up email or sales script]

Output:
Mismatches ranked contradiction > omission > tone drift, one owner surface per fix.
```

## Tracking and signal quality audit

```text
Audit whether my ad platforms receive the right conversion signal.

Data attached:
[Google Ads conversion actions, Meta Events Manager diagnostics, GA4 key events, GTM notes, CRM import setup]

Business conversion ladder:
[what counts, from shallow to deep: click, lead, qualified lead, sale, revenue]

Recent tracking changes:
[what changed and when]

Output:
Ready / needs review / high risk with the criteria that produced the verdict, and the post-fix proof procedure.
```

## Performance Max control review

```text
Review my PMax campaigns for control and cannibalization.

Data attached:
[PMax campaign export, asset group performance, search insights, brand campaign status]

Business context:
[ecommerce or lead gen; feed status if ecommerce]

Output:
Issues with evidence, the brand-exclusion tradeoff stated honestly, and what NOT to touch until signal quality is confirmed.
```

## Advantage+ control review

```text
Review my Advantage+ setup.

Data attached:
[campaign export 30-60 days, creative mix, product set performance, optimization event, budget history]

Known remarketing campaigns:
[list, so overlap can be checked]

Output:
Findings with the concentration math, and the incrementality question named if Advantage+ overlaps remarketing.
```

## Product feed and catalog QA

```text
QA my product feed for paid ads.

Data attached:
[merchant diagnostics export, disapprovals, product-level spend and revenue]

Output:
Issues ranked by revenue share of affected SKUs, not by error count; fix-at-scale recommendations for shared defects.
```

## Comment and objection miner

```text
Mine these ad comments for objections worth acting on.

Comments attached:
[export or paste; say which ads/campaigns they come from]

Ad and landing page context:
[copy or URL]

Output:
Clusters with commenter counts, fixes routed by cluster share, and the human response queue.
```

## Competitor auction pressure review

```text
Tell me if competitors are actually the reason performance moved.

Data attached:
[auction insights for two comparable periods, impression share columns, CPC and conversion trends]

Output:
Verdict on the costs-then-outcomes sequence, with IS-budget vs IS-rank read separately, and the response ladder.
```

## Experiment readout

```text
Read out this test and tell me what to do.

Hypothesis:
[what the test was supposed to prove]

Setup:
[control vs variant, dates, budget split, what changed mid-flight if anything]

Numbers:
[per arm: traffic, conversions, deeper metrics if available]

Output:
Sample adequacy first, then the verdict: scale / iterate / hold / stop / rerun.
```

## Weekly operator readout

```text
Prepare this week's paid ads readout.

Data attached:
[this week vs last week by channel; change log; tests running]

Audience:
[founder / client / team]

KPI:
[the number that matters and its target]

Output:
What changed (noise band applied), what we do next, what needs approval, what we are not touching yet.
```
