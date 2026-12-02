---
id: CCC-39
title: Remediate adopt convergence and backup for principles 6 and 7
status: Done
created_date: 2026-11-23 06:53
updated_date: 2026-12-02 04:53
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Decision-10 (principles 6 and 7) makes two measured adopt behaviors spec gaps, recorded in review 746: (1) repeating an identical adopt run re-renders, re-merges, and re-stamps — two identical runs against a conflicted project produced nested conflict markers instead of converging; (2) adopt overwrites project content — accepted conflicts, binary replacements, and answers-file stamping — without a restorable backup taken before the write. This task owns the implementation remediation and its own regression tests (review 753 scope), RECONCILED with accepted decision-11: adopt stamps once, then REFUSES a second stamp and points at upgrade. Refusal-with-pointer IS the convergence principle 6 requires — same inputs, same refusal, zero state change — so the remediation is a second-stamp guard, not reconciliation. Backup-before-overwrite remains: the first stamp must still take a restorable backup before overwriting project content. Self-contained by design: this task never depends on unfinished CCC-35 to verify its own work. CCC-35 owns the remaining cross-operation coverage (partial-failure resumability, repeated-run final verification) and depends on this task and CCC-40.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A second identical adopt run against an unchanged stamped project converges per decision-13 (refusal-with-pointer; implements decision-11's stamp-once rule): it refuses the second stamp, changes nothing, and points at upgrade — never nested conflict markers or duplicated effects
- [x] #2 Adopt takes a restorable backup before overwriting project content (accepted conflicts, binary replacements, answers-file stamping) and can restore it
- [x] #3 uv run pytest -q passes with this task's own regression tests asserting remediated behavior
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->

<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Closed 2026-11-24 (commit de6aa6c): AC1 — detect_stamped refuses a second stamp before classify (stage stamp, exit 2, pointer = copier update -a ANSWERS_FILE); regression test asserts zero state change (tree, content, answers byte-identical). AC2 — backup_before_overwrite records threatened paths' bytes under .ccc-backup/ with a self-describing manifest (threatened = non-identical existing plans; existing answers file included; fresh answers stamp has nothing to lose), restore_backup copies bytes back with no cc; regression test verifies manifest, recorded pre-write content, and an actual restore round-trip. AC3 — 154 tests pass; Ruff, pyrefly, backlog audit clean.
<!-- SECTION:FINAL_SUMMARY:END -->
## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
