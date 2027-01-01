---
id: CCC-66
title: Design VCS-backed app-state sync and state indexing for save and revert
status: To Do
created_date: 2026-12-31 18:37
references:
- backlog/decisions/decision-16 - Taxonomy-for-projects-templates-and-receipts.md
updated_date: 2027-01-01 06:28
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
App state and receipt history have no versioned sync or revert story. A dedicated repository using git or jujutsu could sync settings and history natively, and indexing change states would make past renders nameable, saveable, and revertible.

Ship:

- A design for optional app-state storage in its own VCS repository with a user-selectable backend (git or jujutsu) and native sync.
- An index of app-state changes keyed to rendered templates, stacks, and projects, so any recorded state can be named and restored.
- A migration path between plain app-data files and VCS-backed storage in both directions.

Constraints:

- Backend choice is configuration; copier-cat never assumes which one.
- Sync is opt-in and requires no network by default.
- copier-cat still never commits a user's stamped project; app-state history follows its own consent rule.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A design covers VCS-backed app-state storage with a selectable git or jujutsu backend
- [ ] #2 A state index maps changes to rendered entities so past states can be saved and reverted
- [ ] #3 A migration path works in both directions between files and VCS-backed storage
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
