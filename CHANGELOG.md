# Changelog

All notable changes to this pack are documented here. Format follows Keep a
Changelog, loosely.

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
