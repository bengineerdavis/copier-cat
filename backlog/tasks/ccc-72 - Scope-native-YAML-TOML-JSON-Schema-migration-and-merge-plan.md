---
id: CCC-72
title: Scope native YAML/TOML JSON Schema migration and merge plan
status: To Do
created_date: 2026-12-31 23:33
labels:
- schema
- spec
- scoping
priority: high
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Audit existing schemas, grill open contract questions with docs before runtime edits, invoke relevant scoping skills, and decide whether to split implementation into multiple ordered backlog-py tasks and merges.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Scoping doc records .schema.yaml vs .schema.toml choice, type normalization rules, and $ref handling across Python, Rust, and JS
- [ ] #2 Local test fixture layout is specified before any runtime loader changes begin
- [ ] #3 Explicit merge-boundary decision recorded; if multi-step, follow-up backlog-py tasks are created with clear file ownership and --dep links
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Audit existing .schema.json files, validators, hooks, and cross-file $ref links
2. Load relevant grilling/spec/backlog skills and lock down .schema.yaml vs .schema.toml rules (YAML 1.2 typing, TOML date normalization, $ref retrieval)
3. Define local fixture layout covering valid, invalid, cross-format $ref, and edge-case payloads
4. Decide single-merge vs multi-merge breakdown and create follow-up backlog-py tasks with dependencies only if multiple merges are warranted
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->

<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 Scoping doc committed and task breakdown (or single-PR decision) approved before implementation starts
<!-- DOD:END -->
