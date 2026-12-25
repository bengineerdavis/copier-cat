---
id: CCC-57
title: Meaning-aware merge for agent-instruction files under template updates
status: To Do
created_date: 2026-12-25 01:19
updated_date: 2026-12-25 04:53
dependencies:
- CCC-56
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Why: Under copier update, stamped projects diverge (project-specific adjustments); a wording-based merge conflicts or corrupts, and today's recorded reality is `copier update --conflict rej` plus a hard stop — "NEVER auto-resolve: a genuine semantic conflict" — resolved by a human re-applying hunks. The maintainer wants merges that resolve the meaning being merged into agent-instruction files where the outcome matters more than the wording, taking project-specific adjustments stamped from a common parent template or stack into account (see copier-cat, CCC-10's structural-vs-semantic vocabulary).

Ship:

- A design for meaning-aware merge of agent-instruction files under template updates — the merge primitives it needs, what counts as a semantic conflict it can resolve vs one it must surface, and how project-specific adjustments survive a parent-template update.
- The design consumes the SCS decision record (CCC-56) and the llocal-labs layers-of-knowing research outcome.
- A first implementation path scoped in this repo's own flow.

Constraints:

- Depends on CCC-56 (the SCS decision record) and the llocal-labs research outcome (dotfiles DOT-495 chain, linked from DOT-494).
- Outcome target: relatively more predictable merges of meaning, knowledge, principles.
- Implementation obeys this repo's flow (branch, gates); nothing is built in chezmoi (point-back rule).

Decision record: routed here by the maintainer from the DOT-494 grilling, 2026-12-24; the SCS concept itself is recorded in CCC-56.
<!-- SECTION:DESCRIPTION:END -->
## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The design exists, consumes the CCC-56 record and the llocal-labs research outcome, and names the merge primitives it needs
- [ ] #2 The design states the boundary between semantic conflicts the merge resolves itself and those it surfaces to a human, with the rationale for each side
- [ ] #3 The design states how project-specific adjustments stamped from a common parent survive a parent-template update
- [ ] #4 A first implementation path is scoped in this repo's flow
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
