# Output standard

Use this standard across the Paid Ads Operator Claude Skills.

## Required sections

Every skill returns:

1. Findings table (the skill's own format)
2. `Missing data`
3. `Approval gates`

Skills whose job is a single call (triage, tracking audit, scale readiness,
weekly readout) additionally open with an executive verdict section. Do not
add verdict theater to skills that produce a ranked table.

## Evidence labels

Core enum, used in every output table:

- `export`
- `screenshot`
- `url`
- `notes`
- `hypothesis`
- `needs_data`

When precision helps, refine `notes` with a source suffix in the same cell,
for example `notes (CRM)`, `notes (sales)`, `notes (comment sample)`. The
core six are the enum; the refinements are optional and never replace it.

## Decision labels

Use one of:

- `do_now`
- `test`
- `investigate`
- `monitor`
- `ignore`
- `approval_needed`

## Hard rules

- Separate facts from hypotheses.
- Do not change ads, budgets, tracking, feeds, pages, or CRM data.
- Do not claim a performance cause from one metric.
- Do not recommend scaling until tracking and business signal quality are understood.
- Do not hide missing data. Name it.
