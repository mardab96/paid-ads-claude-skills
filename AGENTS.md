# AGENTS.md: Paid ads operator skills

This repo is a pack of 20 Claude Skills for cross-channel paid ads work:
Google Ads, Meta Ads, landing pages, tracking and weekly performance
decisions. Each skill is a self-contained `SKILL.md` under its own folder,
following the Agent Skills standard, so the pack also runs in any other
Agent Skills tool.

## How these skills behave

- **Data-first.** Every skill reads what you provide: platform exports,
  screenshots, pasted reports, CRM numbers. If the input is missing, the
  skill says so and marks an assumption instead of guessing.
- **Human-in-the-loop.** Skills diagnose and recommend. They do not log into
  ad accounts and they do not change campaigns, budgets or bids.
- **Honest about limits.** Every threshold inside a skill is a labeled
  heuristic, not a platform-published rule. Confidence is stated.
- **Decision-shaped output.** Skills end in a decision the operator can act
  on: scale it, fix it, monitor it, or ask for more data.

## How the pack composes

- `paid-ads-account-triage` is the entry point. It establishes what is broken
  and routes to the right deep-dive skill. Start there on an unfamiliar
  account.
- Tracking skills (`tracking-signal-quality-audit`) come before efficiency
  and scaling skills. Optimising on top of broken measurement produces
  confident, wrong answers.
- `weekly-paid-ads-operator-readout` is the recurring summary skill; run it
  last, after the deep dives it summarizes.
- `references/` holds the shared output standard, paid ads principles and
  design principles every skill follows. `examples/copy-paste-prompts.md`
  holds ready prompts per skill. `scripts/validate-skills.mjs` validates the
  pack structure.

## Verticals

Ecommerce accounts lean on the product feed QA and creative fatigue skills;
lead gen accounts lean on lead quality feedback and search terms intent
hygiene. The budget reallocation and scale readiness skills apply to both,
but the numbers they rank on differ: ROAS for ecommerce, CRM-verified lead
value for lead gen.
