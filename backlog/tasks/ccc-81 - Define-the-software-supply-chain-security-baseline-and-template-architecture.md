---
id: CCC-81
title: Define the software supply-chain security baseline and template architecture
status: To Do
created_date: 2027-01-01 18:33
assignee:
  - bdavis
milestone: Supply chain security hardening
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->

copier-cat packages and generated projects depend on a release path that can be hijacked by long-lived tokens, mutable actions, editable tags, or unprotected publishing, and its templates have no shared baseline for software supply-chain security controls.

Ship:

- A documented supply-chain security baseline and threat model mapping controls to industry standards: Trusted Publishing with short-lived OIDC tokens, PEP 740 digital attestations, SLSA build provenance, Sigstore keyless signing and transparency logs, protected release environments and tag rules, least-privilege workflow permissions, SHA-pinned third-party Actions, and dependency/build hygiene.
- A recorded architecture decision for how templates deliver the baseline: base-template requirements versus overlay versus specialization, with a Python profile and a generalization path for existing templates.
- A verification and onboarding guide covering release-workflow hardening, downloaded-file hash checks, and downstream verification commands such as `pypi-attestations verify`.

Constraints:

- Every template remains usable on its own; the baseline must not require mandatory extra services or user dependencies.
- Distinguish provenance and attestation (origin and build integrity) from code safety; never claim that signing proves safe code.
- Safe default until the architecture decision: document the baseline and requirements without restructuring templates or forcing an overlay or specialization.
- Owner: bdavis. Milestone: Supply chain security hardening (m-1).

<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria

<!-- AC:BEGIN -->

- [ ] #1 A supply-chain security baseline and threat model map controls to recognised industry standards and separate provenance from code safety.
- [ ] #2 An architecture decision chooses how templates deliver the baseline (base rules, overlay, or specialization) with a Python profile and generalization path.
- [ ] #3 A verification and onboarding guide covers release-workflow hardening, file-hash checks, and downstream verification commands.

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
