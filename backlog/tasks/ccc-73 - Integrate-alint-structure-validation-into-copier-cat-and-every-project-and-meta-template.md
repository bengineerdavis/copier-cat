---
id: CCC-73
title: Integrate alint structure validation into copier-cat and every project and
  meta template
status: To Do
created_date: 2026-12-31 23:34
priority: high
references:
- docs/project-types.md
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Every project and meta template needs clearly defined expected-structure rules, and alint is the structure contract. copier-cat sets boundaries and validates output without controlling user project content.

Ship:

- Every project template and metatemplate ships .alint.yml rules defining the expected structure of its product (subproject or subtemplate).
- ccc runs alint against rendered output as part of validation and reports failures loudly with structured failure detail.
- Template-authoring documentation defines alint profiles and how overlays contribute structure rules for the files they own.

Constraints:

- copier-cat sets boundaries and reports violations; it does not control user project content beyond template-declared rules.
- Missing alint is a loud preflight error, owned with the dependency checks in CCC-68.
- The output type schemas define the minimum; template-specific structure requirements live in alint rules and manifests.
- An overlay's structure rules apply only to the files and tasks it owns.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Every project template and metatemplate ships .alint.yml rules for its expected output structure
- [ ] #2 ccc validates rendered output with alint and reports failures loudly and structurally
- [ ] #3 Template-authoring docs define alint profiles and overlay rule contributions
- [ ] #4 A missing alint installation produces a loud preflight error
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
