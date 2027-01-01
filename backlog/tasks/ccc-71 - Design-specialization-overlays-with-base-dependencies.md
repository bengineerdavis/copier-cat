---
id: CCC-71
title: Design specialization overlays with base dependencies
status: To Do
created_date: 2026-12-31 20:21
priority: low
references:
- backlog/decisions/decision-16 - Taxonomy-for-projects-templates-and-receipts.md
updated_date: 2027-01-01 06:28
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A specialization is a type of overlay that always transforms a given base, so it expects one or more bases as a dependency. It is deferred while copier-cat needs only project templates and metatemplates.

Ship:

- A design for specialization overlays that declare which base or bases they transform and validate the dependency before rendering.
- Schema and composition rules for specialization membership, including collision and precedence behavior against the base.
- A decision on whether specializations can target subtemplates as well as subprojects.

Constraints:

- Deferred; do not expand current project-template or metatemplate work.
- Safe default: no specialization member kind is accepted until this design lands.
- A specialization never changes the output type of the base it transforms.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The design defines how a specialization declares and validates its base dependency
- [ ] #2 The design states composition rules for specialization membership
- [ ] #3 A recorded decision covers whether specializations can target subtemplates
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
