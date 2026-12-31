---
id: CCC-74
title: Evaluate whether templates may customize generated output types
status: To Do
created_date: 2026-12-31 23:34
priority: low
references:
- docs/project-types.md
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Generated output schemas currently fix the outcome types to subproject, subtemplate, and overlay. The maintainer leans strongly against letting templates define custom output types because that fragments validation.

Ship:

- A decision record evaluating fixed output types against template-customizable output types.
- If customization is ever allowed, a design for the extension mechanism and its validation boundaries.

Constraints:

- Safe default: fixed output types; templates cannot add or rename output types.
- No schema or template-type changes until this decision is recorded.
- Do not expand the output type vocabulary speculatively.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A decision record evaluates fixed versus template-customizable output types
- [ ] #2 If customization is allowed, the extension mechanism and validation boundaries are designed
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
