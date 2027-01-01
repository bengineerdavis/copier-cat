---
id: CCC-82
title: Harden copier-cat's release pipeline with Trusted Publishing, attestations,
  and provenance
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
copier-cat's own PyPI release path needs industry-standard controls so a leaked token, compromised workflow, or mutable dependency cannot publish arbitrary versions.

Ship:

- A dedicated release workflow separated from build and validation jobs, guarded by a protected deployment environment and tag protection rules, with third-party Actions pinned to full commit SHAs and least-privilege permissions.
- PyPI Trusted Publishing configured for the repository using short-lived OIDC tokens with no long-lived upload tokens; publishing generates and uploads PEP 740 attestations (PyPI Publish and SLSA provenance) through the chosen publisher.
- Published-release verification instructions and a downstream command such as `pypi-attestations verify pypi --repository https://github.com/bengineerdavis/copier-cat pypi:<file>`, plus a check that release artifacts match the tagged commit.

Constraints:

- No long-lived PyPI API tokens; publishing happens only through the protected release workflow.
- CI validation and release publishing stay separate jobs/workflows; a compromised ordinary PR cannot publish.
- Owner: bdavis. Milestone: Supply chain security hardening (m-1).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A protected release workflow uses short-lived OIDC Trusted Publishing, separated build/publish jobs, protected environment/tag rules, and SHA-pinned Actions.
- [ ] #2 PyPI publication generates and uploads PEP 740 attestations including SLSA provenance, with no long-lived upload tokens.
- [ ] #3 Release documentation gives a working downstream verification command and checks artifact provenance against the tagged commit.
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
