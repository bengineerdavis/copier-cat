---
id: CCC-56
title: Record the SCS concept as a copier-cat decision
status: To Do
created_date: 2026-12-25 01:19
updated_date: 2026-12-25 01:19
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Why: The DOT-494 grilling session (2026-12-24, bengineerdavis/dotfiles) surfaced a requirement bigger than one tool: before resolving merges in git, resolve the meaning being merged into a file — policies, ideas, higher-level instructions — rather than literal words, bytes, numbers, or string characters. Copier-cat owns the lineage (CCC-10 already distinguishes structural compatibility from semantic fitness; CCC-23 owns hoisting); this task records the concept as a decision so it survives beyond sessions and can be cited by dependent tasks.

Ship:

- A decision record in backlog/decisions/ stating the SCS concept: meaning-resolved-before-bytes; layers of knowing/meaning factored in; eventual tool-agnosticism (the maintainer's origin statement: "a more general concept behind project management, where both byte and semantic level meanings — or higher level — are worth capturing for merges"; the outcome is relatively more predictable merges of meaning, knowledge, principles).
- The record marks the concept as outgrowing copier-cat — its eventual home is decided by CCC-23's hoisting flow when a second tool needs it.
- The origin chain recorded: chezmoi DOT-494 (the grilling), the linked concrete-need task, and the llocal-labs research tasking (dotfiles DOT-495 chain) that feeds its implementation.

Constraints:

- Record-only: no implementation here; the concrete need is a separate linked task that depends on this record and on the llocal-labs research outcome.
- The new SCS decision record gets a fresh decision ID via `backlog-py decision create` with status `proposed`; the existing accepted decision-5 ("marked-region preservation is a merger provider") is a different, unrelated record — it is not reopened, overwritten, or superseded by this task.

Decision record: maintainer routed SCS recording to copier-cat with the decision record as a separate task and a ROADMAP ref-link in chezmoi, 2026-12-24.
<!-- SECTION:DESCRIPTION:END -->
## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The decision record exists in backlog/decisions/ with the origin statement and the outgrowing note
- [ ] #2 The concrete CCC task references it as a dependency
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
