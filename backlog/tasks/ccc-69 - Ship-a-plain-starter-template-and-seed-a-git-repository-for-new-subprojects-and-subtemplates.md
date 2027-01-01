---
id: CCC-69
title: Ship a plain starter template and seed a git repository for new subprojects
  and subtemplates
status: To Do
created_date: 2026-12-31 18:37
references:
- backlog/decisions/decision-16 - Taxonomy-for-projects-templates-and-receipts.md
updated_date: 2027-01-01 06:28
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A user with no existing template or project has nothing to stamp, and freshly copied projects have no git repository even though ccc requires git.

Ship:

- A minimal plain starter project template with no language opinion.
- A helper that initializes git in a freshly copied subproject or subtemplate.
- CLI/docs guidance on when to use the plain starter versus a specific template.

Constraints:

- copier-cat never commits (C1); initializing a repository and setting up its first branch is explicit user action.
- The plain starter is a normal standalone Copier template that works without copier-cat.
- Every generated subproject and subtemplate starts from a repository-ready state.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A minimal plain starter project template ships and renders with plain Copier
- [ ] #2 A helper seeds a git repository in a new subproject or subtemplate without committing
- [ ] #3 Documentation explains when to use the plain starter instead of a specific template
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
