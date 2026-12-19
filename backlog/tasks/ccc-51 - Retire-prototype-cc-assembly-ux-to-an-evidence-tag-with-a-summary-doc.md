---
id: CCC-51
title: Retire prototype/cc-assembly-ux to an evidence tag with a summary doc
status: To Do
created_date: 2026-12-18 03:41
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The assembly UX prototype finished on 2026-11-14 and stays on the
`prototype/cc-assembly-ux` branch at `bf924fd`. Nine backlog files point at
that branch, and none of them explains the prototype to someone new to the
project. decision-15 retires finished prototypes to `evidence/<name>` tags
with a summary doc on main.

Ship:

- Tag `evidence/cc-assembly-ux` at `bf924fd`, pushed to origin.
- `backlog/docs/prototype-cc-assembly-ux.md`: question and verdict,
  evidence boundary, the seven pinned behaviours as plain rules, the help
  model summary, where it fed in, and how to see the code.
- Every link on main to the branch rewritten to the tag or `bf924fd`.
- The `prototype/cc-assembly-ux` branch deleted locally and on origin after
  the link changes merge.

Constraints:

- Prose edits only in existing task files; no frontmatter changes.
- The summary doc summarises; it does not copy prototype code.
- Delete the branch only after confirming origin's tip is still `bf924fd`
  (another machine may have pushed).
- Tag push and branch deletion each need the maintainer's go.

Agreed with the maintainer 2026-12-17: option 2 (tag, then delete) with a
summary doc, recorded as decision-15.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Tag `evidence/cc-assembly-ux` resolves to `bf924fd` on origin (`git ls-remote origin refs/tags/evidence/cc-assembly-ux`)
- [ ] #2 `backlog/docs/prototype-cc-assembly-ux.md` exists on main with question, boundary, behaviours, help model, feed-in links, and how to see the code
- [ ] #3 `git grep -n 'prototype/cc-assembly-ux'` on main matches only the tag name, the summary doc, and decision-15
- [ ] #4 `mise run quality` passes on the committed branch
- [ ] #5 Branch `prototype/cc-assembly-ux` no longer exists locally or on origin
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
