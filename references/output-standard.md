# Output standard

Use this standard across the Paid Ads Operator Claude Skills.

## Required sections

Every skill should return:

1. `Executive verdict`
2. `Evidence map`
3. `Findings`
4. `Missing data`
5. `Owner decision`
6. `Approval gates`

## Evidence labels

Use one of:

- `export`
- `screenshot`
- `url`
- `crm_note`
- `sales_note`
- `comment_sample`
- `tracking_diagnostic`
- `feed_diagnostic`
- `hypothesis`
- `needs_data`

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
