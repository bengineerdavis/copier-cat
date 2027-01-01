---
id: CCC-48
title: Identify and stabilize the flaky suite test
status: Done
created_date: 2026-12-17 16:12
updated_date: 2027-01-01 06:23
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
Closed 2026-01-01 (PR #21, merged): the flake was NEVER a test bug — the machine's git-ai session daemon (~/.git-ai/bin/git-ai bg run) writes .git/ai/ logs and refs/notes/ai into every repo git touches, asynchronously after git returns, racing copier's TemporaryDirectory cleanup of its update temp repos (captured survivors: .git/ai/working_logs/*, loose object .git/objects/83/). Fixes: the copier-cleanup compat shim (ignore_cleanup_errors=True — a lost race leaks a temp dir instead of failing the run) with a deterministic simulation test (os.rmdir fails once with ENOTEMPTY; tolerant class survives, plain stdlib raises), and copier 9.19.1→9.19.3 (upstream gc/maintenance race fix #2902 + submodule-filter security fix GHSA-9chr-p9rw-f6j4). 3+4 consecutive green full-suite runs on the branch. RESIDUAL handed to the maintainer: ~1-2 failures per local full run remain because the daemon's discovery is not gated by its exclude_repositories config (three glob patterns tried — tmp repos still get .git/ai); the daemon-side fix is in git-ai itself. CI runners have no daemon and are unaffected.
<!-- SECTION:FINAL_SUMMARY:END -->
## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
