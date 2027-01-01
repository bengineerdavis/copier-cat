---
id: CCC-77
title: Expand dependency metadata structure and manifest references
status: To Do
created_date: 2027-01-01 00:17
references:
- docs/schema-reference.md
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Dependency metadata is intentionally flexible now: dependencies are nested under their owning manifest with open options and an optional locator. More structure is needed for multi-manifest projects, system dependencies, and referencing the exact declaration in a manifest without duplicating the manifest path.

Ship:

- A reviewed dependency metadata design covering scopes, constraints, locators into owning manifests, lock files, and multi-manifest projects.
- A schema update for the agreed dependency fields and examples for Python and at least one other ecosystem.
- Tests that reject duplicated manifest references while allowing the agreed flexible options.

Constraints:

- One source of truth: a manifest path appears once and its dependencies are nested under it or referenced by a stable manifest id, never by a second path copy.
- Keep open options flexible until the design is reviewed; do not lock fields prematurely.
- Preserve the current shape's ability to represent a language requirement declared in a manifest, for example Python's requires-python.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A dependency metadata design covers scopes, constraints, locators, lock files, and multi-manifest projects
- [ ] #2 Schemas and examples reflect the agreed dependency fields across Python and one other ecosystem
- [ ] #3 Tests reject duplicated manifest references and accept the agreed flexible options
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
