---
id: CCC-48
title: Identify and stabilize the flaky suite test
status: To Do
created_date: 2026-12-17 16:12
updated_date: 2026-12-17 16:12
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
During CCC-37's verification (2026-12-16) the full suite reported one
failure; three consecutive reruns passed with no change, and the failing
test's name was never captured (the reruns used `--tb=no`). One
unexplained flake undermines gate trust: `mise run quality` now gates
merges on tests (retro 2026-12-17), so a flake can block or falsely
green-light merges.

Ship:

- The flaky test identified by name, with its failure mode documented in
  the task's final summary.
- The flake removed or made deterministic (pin timing, isolate state, or
  mock the nondeterminism) — or, if it is a real product bug, split into
  its own task.

Constraints:

- Do not slow the suite materially; the gate runs on every merge.
- If the flake cannot be reproduced in N repeated local runs, add a
  bounded repetition harness (e.g. `pytest --count` via a plugin or a
  loop task) rather than guessing.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The flaky test is identified by name and its failure mode recorded
- [ ] #2 The test passes deterministically across repeated runs or the nondeterminism is fixed at the source
- [ ] #3 uv run pytest -q passes and mise run quality passes on a committed tree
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
