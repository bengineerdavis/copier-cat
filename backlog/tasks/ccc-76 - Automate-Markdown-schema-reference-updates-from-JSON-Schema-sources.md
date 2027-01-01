---
id: CCC-76
title: Automate Markdown schema reference updates from JSON Schema sources
status: To Do
created_date: 2027-01-01 00:11
references:
- docs/schema-reference.md
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
docs/schema-reference.md is currently hand-maintained, so schema changes can drift from the human-readable reference. Generate the reference from the JSON Schemas and fail the gate when it is stale, while allowing agentic editing for concise prose.

Ship:

- A script that renders docs/schema-reference.md from schemas/*.schema.json and the example index, preserving the concise human-readable format.
- An agent-assisted editorial step or template that keeps descriptions readable without changing schema-derived facts.
- A freshness check wired into lint or the quality gate that fails when docs/schema-reference.md differs from generated output.
- A short maintainer workflow documenting how to regenerate docs after schema edits.

Constraints:

- JSON Schema is the source of truth; generated tables and facts are never hand-edited.
- Agentic prose may improve clarity, but a deterministic check verifies schema-derived fields and descriptions match.
- Every schema maps to its example directory and validation command.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A script generates docs/schema-reference.md from schemas/*.schema.json and examples
- [ ] #2 An agent-assisted editorial step keeps the document concise without altering schema-derived facts
- [ ] #3 The quality gate fails when docs/schema-reference.md is stale relative to schema changes
- [ ] #4 Maintainer docs explain how to regenerate the schema reference
- [ ] #5 The freshness check exits 0 when docs are current and nonzero when stale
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
