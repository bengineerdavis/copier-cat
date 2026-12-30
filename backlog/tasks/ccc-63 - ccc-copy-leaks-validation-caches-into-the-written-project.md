---
id: CCC-63
title: ccc copy leaks validation caches into the written project
status: To Do
created_date: 2026-12-30 18:25
labels:
- copy
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Why: Live exercise 2026-12-30 (`ccc copy` of the python template into ~/code/try/ccc-python-demo/ccc-python-scratch): the written project contained .pytest_cache/ and src/**/__pycache__/*.pyc. The template source verified clean, so the residue came from ccc's validation run executing the test suite inside the preview that then became the destination.

Ship:

- A destination written by `ccc copy` contains no test-runner or interpreter caches (.pytest_cache, __pycache__, .mypy_cache, .ruff_cache) regardless of what validation ran in the preview.

Constraints:

- Validation may still run the suite in the isolated preview; the boundary is the write step (filter there, or clean the preview before promotion).
- A regression test proves a cache planted in the preview does not reach the destination.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A ccc copy destination tree is free of .pytest_cache and __pycache__ even when validation ran the suite in the preview.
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
