---
id: CCC-55
title: Cross-check the docs' shipped command lists against the CLI surface
status: To Do
created_date: 2026-12-21 03:01
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->

The `ccc` built-in alias was documented in docs/copier-cat-vs-copier.md long
before it existed as an executable; the gap surfaced only when the global
install test ran the documented command (2026-12-17). The docs' "Shipped
today" lists and the CLI's actual commands are maintained by hand and can
drift silently in either direction.

Ship:

- A test that parses the shipped-command lists from the docs that declare
  them (docs/copier-cat-vs-copier.md, docs/workflow.md status table,
  docs/stack-workflow.md) and asserts each named command exists in the CLI
  surface (`ccc --help` / `ccc stack --help` output) — and that the CLI's
  commands are not claimed as designed-not-built anywhere.

Constraints:

- The docs remain the source of truth for intent; the test only catches
  contradiction, not omission of undocumented commands.
- Failure messages name the doc file and the drifting command.

<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria

<!-- AC:BEGIN -->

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
