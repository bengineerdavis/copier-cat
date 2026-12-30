---
id: DOC-15
title: Composition and phone-home CLI prototype evidence
---

# Composition and phone-home CLI prototype evidence

A throwaway in-memory browser prototype from the November 2026 design
sessions. This page is the reading path; the code is kept only as evidence
on the tag `evidence/cc-composition-cli` (`ac9540e`), per
[decision-15](../decisions/decision-15%20-%20Prototype-evidence-lives-on-evidence-tags-and-main-carries-a-summary-doc.md).
The prototype's open questions live on in
[draft-4](../drafts/draft-4%20-%20Composition-and-phone-home-CLI-prototype.md).

## Question and verdict

**Question:** how should copier-cat compose a base with multiple domain
overlays, and prepare reviewable template feedback, while preserving
project-owned state — before any real composition exists?

**Verdict:** compose from ordinary Copier primitives, keep provenance
native, and route feedback through review rather than automation. The
conclusions that shaped production code:

- The composition record *is* the per-template `.copier-answers.<template>.yml`
  files — copier-native provenance, now spec C8's stamp contract. Stack
  membership lives in cc-local state (the catalog and the disposable
  `<stack>.stack.yml` artifact), never in a second in-project composition
  file.
- Extension is repeated `adopt`, not a separate `extend`/`add` verb — with
  the maintainer's open qualification that repeated adopt may dilute the
  verb once it spans base install, overlay add, and stack expansion
  (draft-4 Q1a: research copier's feature request before settling).
- `adopt --stack` expands to per-template adopt operations requiring file
  review — not a fourth composition mechanism. The shipped `ccc copy`
  realizes the stack side of this; the adopt-expansion reading remains
  draft material.
- Migrate and reset keep generic shapes (quarantine → review → apply;
  scope → backup → quarantine → apply), with store-specific mappings
  supplied by adapters, not hardcoded.

## Evidence boundary

The prototype never invoked Copier, modified a project, accessed Git, or
implemented a production CLI. It is an in-memory browser demonstration; its
41/41 behavior checks run under a DOM shim and verify the model, not the
visual design. The simulated output is not an accepted CLI contract.

## Behaviours pinned as plain rules

Accepted in grill round 1 (2026-11-08) and carried into the design:

- Overlay adoption requires a base first — a hard refusal, not a warning.
  Overlays are adjectives over the base's noun.
- Migrate is rerun-safe: backup precedes apply, the quarantine report
  survives unresolved conflicts, rerun imports nothing twice.
- Reset requires a restorable backup before apply; restore is a separate
  operation.
- Phone-home refuses without provenance: no adopted base, no proposal;
  project-specific files are excluded, never proposed.
- Publish is per-proposal — no batch publish. Trust policy: automatic PR
  creation only for change classes the destination template's operation
  contract declares safe, opted into per project; automatic merging is
  permanently out.

## Where the findings fed

- The answers-file stamp contract and the disposable stack artifact:
  [spec C8](../../spec.md), [decision-14](../decisions/decision-14%20-%20Composing-stamps-Copier-s-native-version-selection-and-refuses-unresolvable-stamps.md),
  CCC-25.
- The adopt-centered extension model and its open verb-dilution question:
  [draft-4](../drafts/draft-4%20-%20Composition-and-phone-home-CLI-prototype.md)
  (Q1a–Q1e).
- Quarantine/backup/review shapes: CCC-39's adopt backup, the merge
  registry's review flow.
- Contribute and phone-home (C2) remain designed, not built; the prototype's
  `prepare`/`publish` split is design input there.
