---
id: CCC-47
title: Stabilize adopt's stamp for dirty templates like copy
status: To Do
created_date: 2026-12-17 15:40
updated_date: 2026-12-17 15:40
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
CCC-46 fixed the copy flow's stamp for dirty templates (decision-14: Copier's
native version selection, refuse unresolvable stamps). Adopt kept its
`vcs_ref="HEAD"` rendering and now carries the same defect the dogfood found
in copy, reproduced 2026-12-17: adopting a dirty untagged template stamps the
synthetic cache-clone commit (`_commit: 5bc2408` while real HEAD is
`360b8fd`), and a native `copier update` on the adopted project crashes
(exit 1) — the stamp advertises an update path that cannot run.

Ship:

- Adopt renders unpinned local-git templates with Copier's native selection
  (latest tag, else HEAD) and stamps exactly what Copier recorded, matching
  the copy flow's contract in decision-14.
- Adopt refuses (or warns, per the shared helper) when the recorded ref does
  not resolve in the source checkout, with the same remedy wording as copy.
- The existing adopt tests keep their semantics: a clean template still
  adopts at its current checkout state where that state is stable.

Constraints:

- Reuse CCC-46's helpers (`_require_resolvable_ref`, the selection warning)
  or promote them to a shared module — no divergent second implementation.
- Decision-13's stamp-once guard and CCC-39's backup remain intact; this
  changes only which ref gets stamped and when adopt refuses.
- The dogfood evidence (adopt-dirty.json in the 2026-12-16 scratch tree) is
  reproduced by a repo fixture test, not by the scratch tree.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A dirty untagged template adopted into a project stamps a ref that resolves in the source checkout, or adopt refuses with the same remedy wording as copy
- [ ] #2 The stamped answers file survives a native copier update byte-for-byte on the dirty-tagged fixture path
- [ ] #3 Decision-13's second-stamp guard and CCC-39's backup still pass their existing tests unchanged
- [ ] #4 uv run pytest -q passes including the new adopt dirty-template regression test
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
