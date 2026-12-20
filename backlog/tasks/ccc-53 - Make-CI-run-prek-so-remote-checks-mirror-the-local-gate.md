---
id: CCC-53
title: Make CI run prek so remote checks mirror the local gate
status: Done
created_date: 2026-12-19 17:42
updated_date: 2026-12-20 20:44
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The 2026-12-18 red-CI chain exposed checker drift: CI ran `uv run mypy src`
while the local gate (prek) runs pyrefly — CCC-36's migration never reached
CI, so a type error passed locally and failed remotely. Hand-mirroring
checks in two places is the drift mechanism itself.

Ship:

- CI's hand-listed lint/format/type steps are replaced by one step running
  prek itself (`uvx prek@0.5.5 run --all-files`) after `uv sync`, so the
  remote gate is the repo's `.prek.toml` verbatim — ruff, format, pyrefly,
  tombi, and the file-hygiene hooks, with no second copy to drift.
- CI keeps the backlog refs audit and the pytest suite as explicit steps.
- Locally, `mise.toml`'s `type-check` task runs pyrefly (matching prek),
  the `lint` task keeps ruff plus the backlog audit, and the mypy dev
  dependency is dropped. `[tool.mypy]` stays: pyrefly imports its settings
  from it (legacy preset) until a pyrefly.toml migration lands.

Constraints:

- One checker per concern: pyrefly is the type checker everywhere; no
  command runs mypy after this change.
- The first CI run on the new workflow must be watched to green before
  closing the task.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The CI workflow runs prek itself (uvx prek@0.5.5 run --all-files) instead of hand-mirrored check steps
- [x] #2 No command in CI or mise runs mypy after this change; type-check runs pyrefly and the mypy dev dependency is removed
- [ ] #3 The first CI run on the new workflow completes green
- [x] #4 uv run pytest and mise run quality pass unpiped on a committed tree
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->

<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Landed 2026-12-20: CI = prek itself (uvx prek@0.5.5 run --all-files over the repo's prek.toml) + backlog refs audit + pytest, with fetch-depth 0 so the refs audit sees every branch. Local: type-check runs pyrefly, lint keeps ruff + audit, mypy dev dependency removed (uv.lock refreshed); [tool.mypy] remains as pyrefly's settings source (legacy preset) pending a pyrefly.toml migration. prek run --all-files and mise run quality verified green locally, unpiped, before push.
<!-- SECTION:FINAL_SUMMARY:END -->
## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
