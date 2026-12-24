# Changelog

All notable changes to this pack are documented here. Format follows Keep a
Changelog, loosely.

## [1.3.4] - 2026-12-24

### Fixed
- `wasted_spend_rank.py`, `ngram_terms.py` and `anomaly_baseline.py` now stop instead of guessing when clicks have a dot between thousands, such as `1.234`, or a number has an Arabic decimal mark. Before, they read 1.234 clicks instead of 1234.
- `anomaly_baseline.py` also stops on a decimal comma, such as `12,50`. Before, it was read as 1250. Export your file with a decimal point.

## [1.3.3] - 2026-12-24

### Fixed
- `wasted_spend_rank.py`, `ngram_terms.py` and `anomaly_baseline.py` leave out the totals row that Google Ads adds to a download, such as `Total: Search terms`, and say so. Before, it was counted as one more search term or campaign, so the money to reclaim could come out more than twice too high.

## [1.3.2] - 2026-12-23

### Fixed
- `bidding-learning-sanity-check-paid-ads` and `campaign-structure-debt-audit-paid-ads` treated Google Ads and Meta the same on learning. They now say what each platform says. On Google Ads, budget and target changes do not trigger the Learning status, and it never lasts more than 7 days ([Google](https://support.google.com/google-ads/answer/13020501)). On Meta, a significant edit restarts the learning phase ([Meta](https://www.facebook.com/business/help/316478108955072)).

## [1.3.1] - 2026-10-29

### Changed
- `creative-fatigue-angle-review-paid-ads`: a tired winner now gets a replacement hook or angle brief right away. The 14-day persistence threshold decides only the `Replace` label and is marked as a heuristic. The practical example says the same.

## [1.3.0] - 2026-10-12

Refresh.

### Changed
- 15 skills that had a one-line example now have a labelled illustrative example (made-up account). The `experiment-readout` numbers were checked with `scripts/experiment_significance.py`.
- Install block copies only what skills cite: `references/paid-ads-output-standard.md` and `references/paid-ads-principles.md`. `skill-design-principles.md` is contributor guidance and stays in the cloned repo.
- Paste note added for skills that cite `references/` or `scripts/`.
- No `AGENTS.md` or helper test files are copied into `~/.claude/skills`.
- Helper readers now stop on missing or malformed export metrics, preserve locale-aware numeric inputs, distinguish constant-baseline changes from normal variance, and state limits on experiment and waste classifications.
- Experiment helper now shows zero-control relative lift as undefined with an absolute percentage-point difference, prints tiny p-values as bounds, and labels its conversion floors as operating gates rather than power evidence.
- Renamed: `references/output-standard.md` is now `references/paid-ads-output-standard.md`, because other packs ship a file with the old name and a shared install overwrote one with another. Skills, the validator and README cite the new name; the wording is unchanged. Upgrading: before deleting an `output-standard.md` already in `~/.claude/skills/references/`, check which pack it came from (compare with each cloned pack, for example with `shasum`). Nothing here deletes it for you.

## [1.2.0] - 2026-08-03

### Added
- `Decision rules` section in all 20 skills: unit-carrying thresholds for every
  verdict (waste definitions, negation floors, anomaly bands, bidding volume
  reference table, scale gates, experiment sample floors, structure debt rules,
  auction-pressure sequences), each labeled as a starting heuristic.
- Output-standard compliance across the pack: `Missing data` and
  `Approval gates` sections and the shared owner-decision enum in every skill.
- Worked examples (input -> filled output tables) in the five anchor skills:
  account triage, tracking signal audit, scale readiness, anomaly explainer,
  lead quality feedback loop.
- Deterministic helpers in `scripts/`: `anomaly_baseline.py`,
  `experiment_significance.py`, `wasted_spend_rank.py`, `ngram_terms.py`.
  Each distinguishes "read fine but empty" from "could not read".
- `examples/copy-paste-prompts.md` extended from 3 to all 20 skills.
- Validator hardened: asserts Decision rules, Missing data, Approval gates,
  the output-standard enum line, and that every `../` path a skill cites
  resolves on disk. Mutation-tested red before shipping.

### Fixed
- Install command copies `scripts/` so the helper paths skills cite resolve.

## [1.1.0] - 2026-08-03

### Fixed
- Install command now creates `~/.claude/skills` before copying, so it works on
  a machine where Claude Code has not created the folder yet. The previous
  `cp -r repo/* ~/.claude/skills/` failed with "Not a directory" on a fresh
  setup.
- Install command copies only skill folders plus `references/` (which the
  skills read via relative paths), instead of dumping the repo's README and
  internal folders into the skills root.

### Added
- MIT `LICENSE` (the pack was described as open source; now it formally is).
- `AGENTS.md` with durable guidance on how the pack behaves and composes.
- This changelog.

## [1.0.0] - 2026-06-16

### Added
- Initial public release: 20 skills for cross-channel paid ads diagnosis with
  shared `references/`, `examples/copy-paste-prompts.md` and a validator
  script.
