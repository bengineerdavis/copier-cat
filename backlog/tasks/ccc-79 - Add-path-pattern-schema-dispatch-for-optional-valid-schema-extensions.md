---
id: CCC-79
title: Add path-pattern schema dispatch for optional valid schema extensions
status: To Do
created_date: 2027-01-01 00:22
references:
- docs/schema-reference.md
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Schema validation selects a schema by explicit name today. Alint-style structural matching should allow files matching a path or glob pattern to validate against a schema, including optional extension schemas, while core output schemas stay closed.

Ship:

- A pattern registry mapping path globs to schema names so a validator can select the right schema from a file path alone.
- CLI support in scripts/validate_schemas.py to resolve a schema by matched path pattern, with a clear error when zero or multiple patterns match.
- Support for optional, pattern-selected extension schemas layered on core schemas without adding arbitrary fields to core output schemas.
- Documentation of the pattern format and how to add an optional extension schema.

Constraints:

- Pattern matching is deterministic; ambiguous matches are reported, never silently choosing one.
- Core output schemas remain closed; extensions are explicit optional schemas selected by declared patterns.
- The pattern registry and docs stay aligned with CCC-76 documentation generation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A pattern registry maps path globs to schema names and resolves a file path to a schema
- [ ] #2 validate_schemas.py resolves schemas by path pattern and reports zero or multiple matches clearly
- [ ] #3 Optional extension schemas can be selected by pattern without opening core output schemas
- [ ] #4 Documentation describes the pattern format and adding an optional extension schema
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
