# Skill design principles

Use this when reviewing or extending this repo.

## Quality bar

Each skill should:

- have a clear `name` and `description` in YAML frontmatter
- put the core use case first in the description
- stay focused on one recurring job
- ask for available inputs without blocking on perfect data
- separate evidence, hypothesis, and missing data
- return a decision or next step
- name approval gates before any account, tracking, page, feed, or CRM change
- stay short enough to load without wasting context

## Trigger design

Good descriptions say:

- what the skill does
- what data it reads
- when to use it
- what user request should trigger it

Avoid descriptions that are only keyword lists.

## Body design

Prefer this structure:

1. Use this skill when
2. Required input
3. Analysis workflow
4. Output format
5. Guardrails

Keep examples short. Move shared details into references.

## Repo design

This repo is a public lead magnet and an installable skill pack.

The README is for humans. The `SKILL.md` files are for Claude. The reference files are shared context for deeper runs.

Do not add long strategy essays to individual skills. If a rule applies to many skills, put it in a reference file and link to it.
