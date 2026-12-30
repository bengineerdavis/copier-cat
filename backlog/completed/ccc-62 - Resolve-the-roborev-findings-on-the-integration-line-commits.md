---
id: CCC-62
title: Resolve the roborev findings on the integration-line commits
status: Done
created_date: 2026-12-30 05:48
updated_date: 2026-12-30 05:56
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->

Roborev reviewed every pushed integration-line commit (the pre-push flush
held), but four F-verdict jobs carried unresolved findings: jobs 1148 and
1149 (the workflow-maps commit and the renumber), the landing commit 6031222,
and the queue commits 1379/1380. This task owns the resolution pass: fix
what is real, disposition what was already fixed, and record the evidence
on each job.

Ship:

- DOC-15's decision-14 link resolves from backlog/docs/ (decisions/ path).
- The ccc-55 task text names `ccc stack --help`, matching the shipped CLI.
- stack list / stack show carry teaching epilogs with exit-code contracts
  (the gap the widened decision-6 gate exposed).
- The decision-6 gate test walks registered groups as well as top-level
  commands, so a sub-app command cannot silently escape the contract.
- The dead duplicate \_WORKFLOW_EPILOG assignment in cli.py is removed.
- The color test's trace cites the archived CCC-52 record, not the
  pre-renumber CCC-51 label.

Constraints:

- No behavior change beyond help text and the test's coverage; the audit's
  rename-chain semantics stay as landed in 6031222.
- Every touched review job gets a disposition comment and a close.

<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria

<!-- AC:BEGIN -->

- [x] #1 Every Low/Medium finding on jobs 1148, 1149, 1235, 1379, 1380 is fixed or dispositioned with a recorded comment on the job
- [x] #2 stack list and stack show --help output carries the Copier-equivalent teaching line and exit-code contract
- [x] #3 The decision-6 gate test fails if a sub-app command's help loses its epilog contract
- [x] #4 uv run pytest -q passes and mise run quality exits 0 on a committed tree

<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->

<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

Closed 2026-12-30: all five F-verdict jobs dispositioned (comments recorded,
1148/1149/1235/1379/1380 closed). Code fixes: DOC-15's decision-14 link path,
ccc-55's `ccc stack --help` wording, stack list/show teaching epilogs (found
missing by the widened gate itself), the dead \_WORKFLOW_EPILOG duplicate, and
the color test's trace now citing the archived CCC-52 record. The decision-6
gate walks registered groups; mypy finding was pre-resolved by fc0ca90.
163 tests, quality gate green, CI green on push.

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done

<!-- DOD:BEGIN -->

<!-- DOD:END -->
