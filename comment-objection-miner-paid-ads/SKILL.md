---
name: comment-objection-miner-paid-ads
description: Mines paid ads comments, replies, DMs, reviews, and sales objections to find repeated concerns, FAQ gaps, creative hooks, landing page fixes, offer issues, and response priorities. Use when comments or sales feedback can improve ads and pages.
---

# Comment and Objection Miner - Paid Ads

When you need the shared quality bar, use `../references/output-standard.md` and `../references/paid-ads-principles.md` if they are available.

## Use this skill when

The user wants to turn comments or objections into better paid ads.

## Required input

- Ad comments.
- Replies or DMs.
- Review snippets.
- Sales objections.
- Landing page URL.
- Ad copy and offer.

## Analysis workflow

1. Cluster comments and objections.
2. Separate buying questions, distrust, confusion, price concerns, and product fit issues.
3. Map each cluster to ad copy, creative, landing page, FAQ, or sales follow-up.
4. Suggest response and content priorities.

## Decision rules

Comments are qualitative signal; these rules keep the output honest about how much signal there is. Thresholds are heuristics; say which one you adjusted.

- Recurring theme: 3+ independent commenters (not one thread) raising the same objection [heuristic]; one vivid comment is an anecdote and is labeled as such.
- Sample floor: under ~30 genuine (non-spam) comments, the whole output is "directional, low sample" and no fix gets high confidence [heuristic].
- Fix routing by cluster share of genuine comments: 20%+ -> ad or landing page change; 5-20% -> FAQ or reply material; under 5% -> log only [heuristic].
- "Change the offer" requires the objection to be about substance (price, terms, availability) AND the largest cluster; copy fixes come first everywhere else.
- Human response queue: legal / medical / finance claims, unresolved support complaints, and plausibly high-intent questions. Everything else batches.

## Output format

Owner-decision labels in output tables use the shared enum from `../references/output-standard.md`: `do_now / test / investigate / monitor / ignore / approval_needed`. Evidence labels use `export / screenshot / url / notes / hypothesis / needs_data`.

| Cluster | Evidence | Meaning | Fix | Owner |
|---|---|---|---|---|

### Missing data

Name the exact exports or fields that would change the diagnosis, and which finding each one would firm up.

### Approval gates

List what needs a human yes before anything moves: budget changes, pauses, negative lists, tracking edits, page changes. Nothing in this output is an instruction to execute.

## Guardrails

- Do not reveal private customer data.
- Do not answer legal, medical, financial, or policy-sensitive claims without review.
- Do not invent testimonials or proof.
