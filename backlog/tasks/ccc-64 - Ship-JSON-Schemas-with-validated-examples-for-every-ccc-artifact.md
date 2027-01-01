---
id: CCC-64
title: Ship JSON Schemas with validated examples for every ccc artifact
status: To Do
created_date: 2026-12-31 18:02
references:
- backlog/drafts/draft-6 - Taxonomy-for-stack-templates-and-receipts.md
updated_date: 2027-01-01 00:26
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
ccc reads and writes YAML and JSON artifacts (catalog, stack artifact, receipts) with no machine-checkable contract, so drift between them is found only by hand. Draft schemas, examples, and a validator script now exist under schemas/ and scripts/validate_schemas.py, but they are not part of the quality gate or the CLI.

Ship:

- Schemas for the catalog, template entry, stack definition, stack artifact (version 1 read, version 2 written), and receipt, plus shared definitions, with a description on every key.
- valid-* and invalid-* examples for every schema, checked by the quality gate.
- A ccc command that prints a schema, prints an example, and validates a file.
- ccc validates every artifact it reads and writes against these schemas, and prints its own readable message for output-type rule failures.

Constraints:

- The schemas follow the draft-6 taxonomy; when draft-6 becomes a decision record, the schemas cite it.
- Shared concepts are defined once, in defs.schema.json, and referenced everywhere else.
- Copier-owned files (native answers files) are never given a copier-cat schema.
- The schema is the backstop for output-type rules; ccc reports them in plain language first.
- Adding jsonschema as a runtime dependency is part of this task; the validator script uses inline script dependencies until then.

Requested by the maintainer 2026-12-31: schemas and their examples are a copier-cat feature, used for testing, mocking, and validation by default.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 schemas/ holds the catalog, template-entry, stack-definition, stack-artifact, receipt, and defs schemas, each valid Draft 2020-12 with every key described
- [ ] #2 Every schema has valid and invalid examples, and the quality gate fails when an example stops behaving as its name says
- [ ] #3 A ccc command prints any schema, prints its examples, and validates a given file, with exit code 0 on success and 1 on failure
- [ ] #4 ccc validates the catalog, stack artifact, and receipts it reads and writes, and reports output-type rule failures in plain language
- [x] #5 scripts/validate_schemas.py run with no arguments exits 0
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->
2026-12-31 sync: schemas/ now includes defs, catalog, template-entry, stack-definition, stack-artifact, receipt, subproject, subtemplate, and overlay; examples exist for every schema; scripts/validate_schemas.py exits 0; docs/schema-reference.md shipped. Remaining: quality-gate wiring, ccc schema command, ccc read/write validation, and jsonschema runtime dependency.
<!-- SECTION:IMPLEMENTATION_NOTES:END -->
## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
