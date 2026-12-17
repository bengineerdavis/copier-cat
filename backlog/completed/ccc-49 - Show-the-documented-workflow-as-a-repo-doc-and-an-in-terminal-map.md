---
id: CCC-49
title: Show the documented workflow as a repo doc and an in-terminal map
status: Done
created_date: 2026-12-17 16:24
updated_date: 2026-12-17 16:25
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The designed workflow (three verbs, three acts, the escape hatch) lives
across spec.md, ROADMAP.md, docs/stack-protocol.md, and decision records —
readable but never shown as one picture, and invisible from the tool itself.
The maintainer asked for a visualization that (1) exists in the repo and
(2) renders in-terminal from ccc.

Ship:

- `ccc workflow` — a read-only command printing one ASCII map of the
  documented lifecycle: author → inspect → copy (new project) / adopt
  (existing project) → the escape hatch (delete the artifact, plain
  `copier update`).
- `docs/workflow.md` — the same map in the repo with per-stage pointers to
  the governing spec sections and decisions.
- A sync test asserting the doc embeds the CLI's map verbatim, so the two
  renderings cannot drift (the decision-6 pattern).

Constraints:

- The map lives in the package (the installed `ccc` has no repo docs to
  read at runtime), the doc embeds it — one source of truth in code, one
  embed in docs, one test keeping them identical.
- The command satisfies the decision-6 gate honestly: its help names its
  (nonexistent) copier equivalent and its exit-code contract.
- Read-only: no catalog, no arguments, no writes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 ccc workflow prints the documented lifecycle map (copy, adopt, escape hatch) read-only with exit 0
- [x] #2 docs/workflow.md embeds the CLI map verbatim and a sync test fails on drift
- [x] #3 ccc workflow --help carries the decision-6 teaching line and exit-code contract
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->

<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Closed 2026-12-17: ccc workflow ships (read-only map, decision-6 epilog), docs/workflow.md embeds the map with per-stage pointers, sync test pins doc-to-CLI identity (resolved relative to the test file because _isolate_cwd chdirs). Map text lives in cli.py as _WORKFLOW_MAP — the installed ccc renders it with no repo docs present.
<!-- SECTION:FINAL_SUMMARY:END -->
## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
