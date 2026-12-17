---
id: CCC-50
title: Separate the stack workflow visualization from the project lifecycle map
status: Done
created_date: 2026-12-17 16:29
updated_date: 2026-12-17 16:31
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
CCC-49's project lifecycle map presents stack authoring as part of the
project flow, but stack authoring is its own workflow — and only its
inspect stage is built (`stack new` / `stack edit` are designed, not
built). The maintainer separated the two: the project map must indicate
that authoring lives elsewhere, and the stack workflow needs its own
documented visualization, with the interaction between the two made
explicit.

Ship:

- `ccc workflow` (project lifecycle) marks catalog.yml as produced by the
  separate stack workflow and points at it.
- `ccc stack workflow` — a read-only command printing the stack lifecycle
  map: today's hand-authored path, the designed `stack new` / `stack edit`
  stages marked as not built, and the interaction point where the project
  workflow consumes a definition.
- `docs/stack-workflow.md` embedding the stack map; `docs/workflow.md`
  updated to the revised project map; a sync test per map so neither doc
  can drift from its CLI rendering.

Constraints:

- Same architecture as CCC-49: maps live in the package (`src`), docs
  embed them, tests pin identity.
- Both commands satisfy the decision-6 teaching line and exit-code
  contract honestly.
- Read-only: no arguments, no writes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 ccc workflow marks catalog.yml as produced by the separate stack workflow and points at ccc stack workflow
- [x] #2 ccc stack workflow prints the stack lifecycle map with shipped stages, designed-not-built stages, and the interaction point
- [x] #3 docs/stack-workflow.md embeds the stack map and docs/workflow.md the revised project map, each pinned by a sync test
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->

<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Closed 2026-12-17: ccc workflow's map now marks catalog.yml as produced by the separate stack workflow (pointer: ccc stack workflow); ccc stack workflow prints the stack definition lifecycle — shipped stages (hand-authored catalog, stack list/show, copy consumption), designed-not-built stages (stack new/edit), and the single interaction point (catalog.yml) where the project workflow consumes definitions. docs/stack-workflow.md embeds the stack map and documents today's authoring interface (the catalog YAML format); docs/workflow.md carries the revised project map. Both maps live in src (installed-tool renderable), each pinned by a sync test. 161 tests, all gates clean.
<!-- SECTION:FINAL_SUMMARY:END -->
## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
