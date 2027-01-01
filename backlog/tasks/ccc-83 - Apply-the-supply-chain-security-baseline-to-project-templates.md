---
id: CCC-83
title: Apply the supply-chain security baseline to project templates
status: To Do
created_date: 2027-01-01 18:33
dependencies:
  - CCC-81
assignee:
  - bdavis
milestone: Supply chain security hardening
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->

Existing project templates and future generated projects have no shared way to get secure release workflows, Trusted Publishing, and attestation verification, and the mechanism may be a base rule, overlay, or specialization.

Ship:

- Template-side security requirements and files implementing the CCC-81 architecture decision for Python releases: protected release workflow, Trusted Publishing configuration guidance, PEP 740 attestation generation, SHA-pinned Actions, and provenance verification.
- Generalization guidance and migration updates for the maintainer's existing templates, keeping non-publishing templates free of mandatory release dependencies.
- Validation tests and documentation showing a generated project can publish through Trusted Publishing, verify a downloaded artifact's attestation, and keep the boundaries between provenance and code safety explicit.

Constraints:

- Every template remains usable on its own without ccc or mandatory extra services.
- The delivery mechanism follows the CCC-81 architecture decision; do not fork a second implementation.
- Owner: bdavis. Milestone: Supply chain security hardening (m-1).

<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria

<!-- AC:BEGIN -->

- [ ] #1 Template implementation adds the Python release security requirements and files chosen by CCC-81.
- [ ] #2 Migration guidance covers existing templates without forcing release dependencies on non-publishing templates.
- [ ] #3 Validation tests and docs prove Trusted Publishing publication and downloaded-artifact attestation verification.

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
