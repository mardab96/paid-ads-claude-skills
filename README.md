# 20 Claude Skills for Paid Ads

Full guide: [20 Claude Skills for Paid Ads](https://adlume.co/blog/20-claude-skills-for-paid-ads/) on the AdLume blog.

A pack of 20 practical Claude Skills for paid ads operators, founders, and lean growth teams working across Google Ads, Meta Ads, landing pages, tracking, and weekly performance decisions.

Every skill carries a `Decision rules` section with unit-carrying thresholds (each labeled as a starting heuristic to recalibrate per account), and every output ends with `Missing data` and `Approval gates` sections using the shared output standard. Four number-heavy jobs ship deterministic helpers in `scripts/` (anomaly baselines, experiment significance, wasted-spend ranking, search-term n-grams), so the arithmetic on long exports is computed, not eyeballed. `examples/copy-paste-prompts.md` has a ready starting prompt for all 20 skills.

This package builds on the earlier Google Ads and Meta Ads skill packs, but the job is different. Those packs are platform-specific. This one is built for the recurring cross-platform questions that usually decide whether paid traffic is working:

- where the budget is leaking
- whether the account has enough clean signal
- whether the issue is campaign, creative, offer, landing page, tracking, or lead quality
- what to change, hold, test, or escalate
- what a human needs to approve before anything touches spend

Every skill is a self-contained `SKILL.md` with triggers, required inputs, analysis workflow, output format, and guardrails. They work from exports, screenshots, URLs, reports, notes, and pasted customer or sales feedback. Live platform access is optional.

## What's inside

| # | Skill | Folder | Purpose |
|---|---|---|---|
| 1 | Paid Ads Account Triage | `paid-ads-account-triage` | Find the biggest performance issue before going deep into one platform |
| 2 | Cross-Channel Budget Reallocation | `cross-channel-budget-reallocation-paid-ads` | Decide where to add, hold, reduce, or pause spend across Google and Meta |
| 3 | Campaign Structure Debt Audit | `campaign-structure-debt-audit-paid-ads` | Spot fragmentation, duplication, stale campaigns, and mixed intent |
| 4 | Wasted Spend Finder | `wasted-spend-finder-paid-ads` | Find spend that does not create the business result you care about |
| 5 | Search Terms and Intent Hygiene | `search-terms-intent-hygiene-paid-ads` | Build a negative keyword and intent cleanup plan for search traffic |
| 6 | Creative Fatigue and Angle Review | `creative-fatigue-angle-review-paid-ads` | Separate tired creative from weak offers, poor traffic, or tracking noise |
| 7 | Landing Page Conversion Review | `landing-page-conversion-review-paid-ads` | Review landing pages for paid traffic clarity, trust, offer match, and friction |
| 8 | Offer and Message Match Audit | `offer-message-match-audit-paid-ads` | Check if ads, landing pages, and sales follow-up are selling the same promise |
| 9 | Tracking and Signal Quality Audit | `tracking-signal-quality-audit-paid-ads` | Review conversion events, Pixel/CAPI, GA4/GTM, and optimization event fit |
| 10 | Lead Quality Feedback Loop | `lead-quality-feedback-loop-paid-ads` | Connect platform leads to CRM or sales quality feedback |
| 11 | Performance Anomaly Explainer | `performance-anomaly-explainer-paid-ads` | Explain spikes and drops without overreacting to normal variance |
| 12 | Bidding and Learning Sanity Check | `bidding-learning-sanity-check-paid-ads` | Check whether bid strategy and learning status match volume, budget, and signal quality |
| 13 | Performance Max Control Review | `performance-max-control-review-paid-ads` | Diagnose PMax without turning the whole pack into a PMax-only asset |
| 14 | Advantage Plus Control Review | `advantage-plus-control-review-paid-ads` | Diagnose Advantage+ without blaming automation by default |
| 15 | Product Feed and Catalog QA | `product-feed-catalog-qa-paid-ads` | Find feed and catalog issues before Shopping or catalog ads take the blame |
| 16 | Comment and Objection Miner | `comment-objection-miner-paid-ads` | Turn comments, replies, and objections into ad, landing page, and FAQ improvements |
| 17 | Competitor and Auction Pressure Review | `competitor-auction-pressure-review-paid-ads` | Check if worsening performance is driven by auction pressure or weak execution |
| 18 | Experiment Readout | `experiment-readout-paid-ads` | Turn a paid ads test into a decision: scale, iterate, hold, or stop |
| 19 | Weekly Paid Ads Operator Readout | `weekly-paid-ads-operator-readout` | Produce a short weekly update with facts, hypotheses, next actions, and approvals |
| 20 | Scale Readiness Check | `scale-readiness-check-paid-ads` | Decide if the account is ready for more budget or needs fixes first |

## Quick start packs

| Situation | Skills to run | Decision you want |
|---|---|---|
| The account feels messy | Paid Ads Account Triage -> Campaign Structure Debt Audit -> Weekly Paid Ads Operator Readout | What matters this week and what can wait |
| CPA rose last week | Performance Anomaly Explainer -> Tracking and Signal Quality Audit -> Creative Fatigue and Angle Review | Is this real performance decline, tracking noise, creative fatigue, or auction pressure |
| Leads are cheap but bad | Lead Quality Feedback Loop -> Tracking and Signal Quality Audit -> Offer and Message Match Audit | Is the platform optimizing for the wrong signal or the offer attracting the wrong people |
| Before increasing budget | Scale Readiness Check -> Cross-Channel Budget Reallocation -> Bidding and Learning Sanity Check | Where to add spend, where to hold, and what risk to monitor |
| E-commerce paid traffic is stuck | Product Feed and Catalog QA -> Landing Page Conversion Review -> Wasted Spend Finder | Is the leak in feed, page, offer, campaign, or signal quality |

## How to install

### Option A - Claude Code

1. Clone or download this repository.
2. Copy the skill folders into your project's `.claude/skills/` directory, or into the user-level skills directory at `~/.claude/skills/`.
3. Start a new Claude Code session. Skills activate automatically when their description matches the conversation.

```bash
git clone https://github.com/mardab96/paid-ads-claude-skills.git
mkdir -p ~/.claude/skills/scripts
mkdir -p ~/.claude/skills/references
cp -r paid-ads-claude-skills/*paid-ads* ~/.claude/skills/
cp paid-ads-claude-skills/references/paid-ads-output-standard.md \
   paid-ads-claude-skills/references/paid-ads-principles.md \
   ~/.claude/skills/references/
cp paid-ads-claude-skills/scripts/anomaly_baseline.py \
   paid-ads-claude-skills/scripts/experiment_significance.py \
   paid-ads-claude-skills/scripts/ngram_terms.py \
   paid-ads-claude-skills/scripts/wasted_spend_rank.py \
   ~/.claude/skills/scripts/
```

The four Python helpers are the only scripts the skills call. The skills read two references, `paid-ads-output-standard.md` and `paid-ads-principles.md`, so only those two are installed. `references/skill-design-principles.md` is guidance for people writing or editing skills in this pack. It stays in the cloned folder. The validator stays there too, so neither lands in your shared skills directory.

**Upgrading from an earlier install.** This version renames `references/output-standard.md` to `references/paid-ads-output-standard.md`. Several packs in this series used the plain name, and a shared `~/.claude/skills/references/` kept whichever pack was installed last. The `cp` commands above add the new file and remove nothing, so an older `~/.claude/skills/references/output-standard.md` stays in place. Do not delete it blindly: it may belong to another pack or be your own edit. Other packs in this series (Landing Pages, LinkedIn, GTM, B2B, Marketing Workflows, Codex Sol) still ship their own `references/output-standard.md`, so keep that file if you use any of them.

1. Hash the installed file: `shasum -a 256 ~/.claude/skills/references/output-standard.md`.
2. Hash this pack's earlier copy from the repo history: `git -C paid-ads-claude-skills show $(git -C paid-ads-claude-skills rev-list -1 HEAD -- references/output-standard.md)~1:references/output-standard.md | shasum -a 256`.
3. Same hash: it is this pack's earlier file and this pack no longer cites it, so you may delete it by hand. Different hash, or you edited it: keep it, or move it to a backup folder.

### Option B - Other Claude environments

The skills are plain Markdown with YAML frontmatter. Paste the relevant `SKILL.md` into context when you want to use it. A skill that cites a file under `references/` or `scripts/` works best installed as a folder, so those files resolve; if you paste only the `SKILL.md`, paste the cited file too.

## Bring your data

These skills work best with:

- Google Ads exports
- Meta Ads exports
- GA4 reports
- GTM notes or container exports
- Google Merchant Center diagnostics
- product feed or catalog exports
- landing page URLs or screenshots
- CRM exports
- sales notes
- call quality notes
- comments and objections
- weekly performance summaries

If you do not have all of it, start anyway. The skills mark missing evidence as `needs_data`.

## Guardrails

By default these skills do not:

- change budgets
- pause campaigns
- publish ads
- edit tracking setup
- change optimization events
- modify product feeds
- change landing pages
- send messages to customers or leads
- claim performance impact without evidence

Use them to structure diagnosis and prepare approval-ready recommendations.

## Source-backed quality gates

The pack is built around a few paid ads rules that should not be softened:

- **Conversion setup comes before bid strategy changes.** Google Ads requires conversion tracking before Target CPA bidding, and conversion settings affect what automated bidding can optimize toward.
- **Google Ads and GA4 numbers can differ even when setup is correct.** Date of transaction, counting method, conversion columns, invalid click filtering, cookie windows, and import delays can all create differences.
- **Ad-to-page match matters.** Google's Search ads guidance explicitly recommends matching ad promotions and products to the landing page.
- **Server-side tagging is not magic.** It can improve performance and security, but it introduces infrastructure, domain, redundancy, cost, consent, and routing questions.
- **Native commerce integrations can own conversion measurement.** Shopify's Google & YouTube app can map store events to Google Ads destinations, so a GTM-only audit is incomplete.
- **Skills should be concise and procedural.** Claude Code docs recommend keeping skill bodies focused, using descriptions for triggering, and moving shared material into supporting files.

## Quality checks

Run the validator before publishing or pushing changes. Run it from inside the cloned folder; the install commands above do not copy it into `~/.claude/skills/`.

```bash
cd paid-ads-claude-skills
node scripts/validate-skills.mjs
```

It checks:

- 20 `SKILL.md` files exist
- each skill has frontmatter
- each skill has a useful description
- each skill contains the required operating sections
- no non-ASCII dash characters slipped into skill files

## Output standard

Every useful output should separate evidence from hypothesis and end with a decision summary.

Core fields every skill uses in its findings table:

| Field | Allowed values |
|---|---|
| Evidence | `export`, `screenshot`, `url`, `notes`, `hypothesis`, `needs_data` (refine `notes` with a source, e.g. `notes (CRM)`) |
| Confidence | `low`, `medium`, `high` |
| Owner decision | `do_now`, `test`, `investigate`, `monitor`, `ignore`, `approval_needed` |

Optional columns a skill may add when they carry information: Severity
(`low`-`critical`), Business impact, Effort (`XS`-`L`). Every output ends with
`Missing data` and `Approval gates` sections.

Hard rule: if the skill lacks evidence, it must mark the finding as `hypothesis` or `needs_data`, not as fact.

## Examples and references

- Copy-paste prompts: [`examples/copy-paste-prompts.md`](examples/copy-paste-prompts.md)
- Output standard: [`references/paid-ads-output-standard.md`](references/paid-ads-output-standard.md)
- Skill design principles (contributors, cloned repo only): [`references/skill-design-principles.md`](references/skill-design-principles.md)
- Paid ads principles: [`references/paid-ads-principles.md`](references/paid-ads-principles.md)

## License and attribution

Free to use, modify, and redistribute for personal and commercial work. If you ship something built on top of these skills, a credit is appreciated but not required.

Built and maintained by [AdLume](https://adlume.co) - paid growth operator for AI-native teams.
