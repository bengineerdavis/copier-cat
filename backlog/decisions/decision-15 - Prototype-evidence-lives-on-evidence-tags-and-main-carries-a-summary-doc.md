---
id: decision-15
title: Prototype evidence lives on evidence tags and main carries a summary doc
date: 2026-12-18 03:41
status: accepted
---

## Context

The `/prototype` skill keeps a finished prototype as a primary source on a
`prototype/<name>` branch out of main, with main keeping only the validated
decision. copier-cat followed that for three prototypes
(`prototype/cc-assembly-ux`, `prototype/cc-composition-cli`,
`prototype/cc-composition-evidence`).

Two problems surfaced on 2026-12-17:

- A finished prototype branch reads as open work. Every branch sweep has
  to re-establish that it is evidence, not an unmerged feature.
- Main points at the branch, but explains the prototype only in scattered
  task notes. Someone new to the project has to check out throwaway code
  to learn what it showed.

## Decision

A prototype moves through three states:

1. **Active.** The prototype lives on a `prototype/<name>` branch out of
   main, as the `/prototype` skill describes. A backlog task owns the
   question it answers.
1. **Captured.** When the prototype has answered its question, main gets
   a summary doc at `backlog/docs/prototype-<name>.md`. The doc states the
   question and verdict, the evidence boundary (what the prototype did not
   do), the behaviours it pinned as plain rules, where those findings fed
   into tasks and docs, and how to see the code. It summarises; it does
   not copy prototype code. Validated decisions still fold into the real
   code, specs, or tasks that own them.
1. **Retired.** The branch tip is tagged `evidence/<name>`, links on main
   are rewritten to the tag or a commit SHA (never the branch name), and
   the branch is deleted locally and on origin once those links have
   merged.

Recorded with the maintainer 2026-12-17: tags over branches for finished
prototype evidence, with a summary doc on main.

## Consequences

- The branch list shows only open work. Finished evidence is a tag.
- Main stays free of prototype code. The summary doc is the reading path
  for newcomers; the tag is the primary source for anyone who needs the
  code.
- Tags are permanent and keep the commit reachable, so SHA links keep
  working. A `git clone` still fetches tags by default; prototype code
  stays in clone size, but never in the main checkout.
- This departs from the `/prototype` skill's "keep it on a branch" rule
  for finished prototypes only. Active prototypes still use branches.
- `prototype/cc-assembly-ux` is retired under CCC-51.
  `prototype/cc-composition-cli` and `prototype/cc-composition-evidence`
  follow the same path in their own tasks.
