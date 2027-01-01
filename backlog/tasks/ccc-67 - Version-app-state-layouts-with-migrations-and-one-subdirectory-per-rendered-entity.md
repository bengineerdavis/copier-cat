---
id: CCC-67
title: Version app-state layouts with migrations and one subdirectory per rendered
  entity
status: To Do
created_date: 2026-12-31 18:37
references:
- backlog/decisions/decision-16 - Taxonomy-for-projects-templates-and-receipts.md
updated_date: 2027-01-01 06:28
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
App state has no schema version or migration mechanism, and a flat layout makes manual navigation difficult. A versioned layout that works for files today and a formal database later is needed.

Ship:

- A versioned app-state schema header with forward migrations that work over a file layout and can later back a formal database.
- One subdirectory per rendered project template, meta-template, or stack, named for stable identity and human navigation.
- Migration tests that move an existing flat layout to the new layout without data loss.

Constraints:

- Migrations are idempotent; a backup is taken before a transform (CCC-34).
- The default layout stays plain, readable files.
- Safe default: existing layouts are read unchanged until a migration runs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 App-state documents carry a schema version and have forward migrations over a file layout
- [ ] #2 Every rendered project template, meta-template, or stack has its own subdirectory
- [ ] #3 Migration tests prove an existing layout moves without data loss
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->

<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
