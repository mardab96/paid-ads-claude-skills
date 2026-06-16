---
name: experiment-readout-paid-ads
description: Turns a paid ads test into a decision using hypothesis, setup, dates, budget, metrics, sample size, tracking confidence, business result, and next action. Use after creative, offer, landing page, audience, bidding, or channel tests.
---

# Experiment Readout - Paid Ads

When you need the shared quality bar, use `../references/output-standard.md` and `../references/paid-ads-principles.md` if they are available.

## Use this skill when

The user needs to decide what a test means.

## Required input

- Test hypothesis.
- Start and end dates.
- Control and variant.
- Budget and traffic split.
- Metrics and conversion definition.
- Tracking confidence.
- Business notes.

## Analysis workflow

1. Restate the hypothesis.
2. Check if the test was set up cleanly.
3. Compare outcome metrics and business result.
4. Check sample size and confounding changes.
5. Decide: scale, iterate, hold, stop, or rerun.

## Output format

| Test | Result | Confidence | Decision | Next action |
|---|---|---|---|---|

## Guardrails

- Do not declare a winner from weak sample size.
- Do not ignore tracking changes during the test.
- Do not recommend scaling a test that won on shallow conversions but lost on lead quality.
