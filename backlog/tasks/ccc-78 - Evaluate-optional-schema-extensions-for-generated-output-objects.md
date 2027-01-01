---
id: CCC-78
title: Evaluate optional schema extensions for generated output objects
status: To Do
created_date: 2027-01-01 00:22
priority: low
references:
- docs/schema-reference.md
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Generated output schemas are closed for now: extra template-specific fields are disallowed and template needs live in manifests and alint rules. Revisit whether optional output-object extensions should be allowed later.

Ship:

- A decision record evaluating closed output schemas against an explicit optional extension mechanism.
- If extensions are allowed, a design for namespaced extras, validation boundaries, and backward compatibility.

Constraints:

- Safe default stays closed; no arbitrary additional properties on subproject, subtemplate, or overlay output objects until this decision lands.
- Do not conflate this with custom output types (CCC-74); this task is about extending fields inside the fixed types.
- A future extension must never weaken required-field validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A decision record evaluates closed output schemas against optional extension mechanisms
- [ ] #2 If allowed, the extension design defines namespacing, validation boundaries, and compatibility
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
