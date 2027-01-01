---
id: CCC-68
title: Preflight-check rendering engine and git with loud human- and agent-readable
  errors
status: To Do
created_date: 2026-12-31 18:37
references:
- backlog/decisions/decision-16 - Taxonomy-for-projects-templates-and-receipts.md
updated_date: 2027-01-01 06:28
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Operations fail late when Copier or git is missing, and every subproject and subtemplate is now expected to use git.

Ship:

- A preflight check before any render, copy, adopt, or upgrade that verifies the rendering runner (Copier) and git are installed and usable.
- Loud, human- and agent-readable errors naming the missing tool, the install hint, and a stable exit code.
- A ccc doctor command that checks every dependency plus any project-level requirement the artifact declares.

Constraints:

- git is a required dependency for all subprojects and subtemplates; missing git is an error, not a warning.
- Renderer version is checked against declared requirements.
- The rendering-runner seam stays neutral; checks report on the configured runner.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A preflight check verifies Copier and git before any render operation
- [ ] #2 Missing dependencies produce a loud, plain-language error with install hint and stable exit code
- [ ] #3 ccc doctor checks all dependencies plus declared project-level requirements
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
