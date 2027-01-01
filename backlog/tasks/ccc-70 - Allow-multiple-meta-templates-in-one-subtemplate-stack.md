---
id: CCC-70
title: Allow multiple meta-templates in one subtemplate stack
status: To Do
created_date: 2026-12-31 18:37
priority: low
references:
- backlog/decisions/decision-16 - Taxonomy-for-projects-templates-and-receipts.md
updated_date: 2027-01-01 06:28
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The current schema caps a subtemplate stack at one meta-template member because two generators can both supply copier.yml and collide on settings such as _subdirectory and _answers_file. Revisit whether multiple meta-templates can compose predictably.

Ship:

- A review of whether multiple meta-templates can share one subtemplate stack, including how their copier.yml contributions compose.
- If workable, a schema and validation change lifting the one-meta-template limit.

Constraints:

- Low priority; revisit after single meta-template rendering is in use.
- Safe default stays the current cap of one meta-template per stack.
- Never silently pick a winning copier.yml when two generators collide.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A review assesses whether multiple meta-templates can compose in one stack
- [ ] #2 A recorded decision either lifts the schema cap or keeps it with reasons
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
