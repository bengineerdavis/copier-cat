---
id: decision-16
title: Taxonomy for projects, templates, and receipts
date: 2027-01-01 06:28
status: accepted
---

## Context

Draft 6 proposed a taxonomy for stack templates, promoted stacks, output
types, and receipts. Review against the shipped schemas, `docs/project-types.md`,
`docs/schema-reference.md`, `GLOSSARY.md`, `spec.md`, and decisions 12 and 14
found contradictions: stack artifact v2 removed the `application` section while
decision-12 still required it, receipt `answers` was optional for applied
members despite the rebuild guarantee, the promoted-stack stamping boundary was
underspecified, and the cascade trigger for promoted releases was left open.

This decision records the reconciled taxonomy and the review rulings approved
by the maintainer on 2026-12-31.

## Decision

**Projects and template types.** A **project** is a version-controlled
directory tree with its own identity and history; git is the canonical VCS.
Every project produced by copier-cat is a **subproject** or a **subtemplate** (a
subproject that is itself a project template). **Overlays** contribute scoped
files and tasks to a project; they are not projects.

A **stack** is a project template composed of at least one foundation member —
a **base** (making a subproject) or a **metatemplate** (making a subtemplate) —
plus zero or more overlays. Template type is named by what it makes; there is
no separate `produces` field. Output type is the foundation's product; base and
metatemplate foundations cannot be mixed, and at most one metatemplate is
allowed per stack for now. Specialization is a deferred overlay type (CCC-71).
Roles describe a member's part in a stack; template type and output type are
separate.

**Output validation and project floor.** The universal project floor is
language-agnostic: type, name, root, git VCS, `README.md`, `docs/`, `LICENSE`
(terms or an explicit "All rights reserved" notice), manifests with nested
dependencies, expected-structure rules (`.alint.yml`), and provenance. Every
project template and metatemplate must ship expected-structure rules; alint
validation integration is CCC-73.

The three output schemas (`subproject`, `subtemplate`, `overlay`) validate
generated outcomes and are closed (`unevaluatedProperties: false`). A
subtemplate adds `template_root` and requires a manifest with
`purpose: template`; a subproject excludes both. Template-specific requirements
extend through manifest fields and alint rules, not arbitrary output fields.
Optional output schema extensions (CCC-78), path-pattern schema dispatch
(CCC-79), and custom output types (CCC-74) are deferred with fixed types and
closed schemas as the safe default. A declared template type and rendered
`ProjectOutput` are compared; a mismatch fails loudly and ccc never reclassifies
output silently.

**Receipts.** A **receipt** is an immutable record of one copier-cat operation
on a subproject, subtemplate, or template, stored as one YAML file per
operation. Every attempt — including failures and refusals — writes a new
receipt, and earlier receipts are never rewritten. A failed attempt links to
the most recent applied receipt for the same target through `previous`.
`status` is `preview`, `applied`, `partial`, `failed`, or `refused`.
Failed, partial, and refused receipts require a non-empty `failures` array,
with each failure carrying `stage`, `message`, and optional `member` and
`detail`; `rolled_back` marks restoration to the pre-operation target state.

Applied members carry their full applied `answers` (an empty object is allowed
when a template asks no questions), because receipts are the rebuild evidence
and there is no separate recipe artifact or options fingerprint. Each member
records `id`, `source`, `status`, optional `requested_ref`, `resolved` (a real
`commit` or `content_digest`, never a fabricated commit), `role`, `answers`,
and `native` bindings. A digest detects a moved ref and allows rebuild while
some source holds the object; it does not itself supply content.

Receipts record outcomes, not policy: `rules_applied` records the rules
actually applied (`file`, `identity`, `contributors`, outcome
`selected`/`merged`/`edited`, source `declared`/`review`). Editable policy lives
in the stack definition. The receipt stores full applied answers; there is no
separate recipe artifact and no options fingerprint.

**Stack artifact v2 supersedes decision-12's application shape.** Stack
artifact v2 contains `schema_version: 2`, `definition` (a stack definition),
`native` (a map of member id to the member's native answers file), and
optional `last_receipt`. It has no `application` section. This explicitly
supersedes decision-12's definition-plus-application artifact shape; the
filename `<stack name>.stack.yml`, artifact disposability, plain-directory
support, and no-ref dirty-template handling from decision-12 stand.

Native answers files own each member's current version, source, and answers.
The stack artifact holds only what the runner cannot express, so plain runner
updates cannot make it stale. The definition is stored inline; a receipt's
`stack.definition_digest` records the resolved definition digest rather than
the artifact duplicating one. Version 1 stack artifacts are read-only for
shipped projects; v1 copies answers-file state and can go stale. Current
implementation still writes v1; CCC-64 tracks read-v1/write-v2 migration.

**Promoted stacks and cascade.** **Promote** saves a stack definition as its
own stampable, versioned template identity; a **promoted stack** is a
composite, versioned stack identity composed by ccc. It preserves independent
member identities, answers files, and native update paths. A promoted stack is
not a standalone Copier template; standalone Copier templates remain an export
concern (CCC-13 reconciliation is scoped separately). The boundary between a
stack definition and a promoted stack is promoted identity and its version
line, not repository ownership; collection monorepo hosting is orthogonal.

Upstream member releases are reported, never auto-applied. A promoted-stack
release or cascade fires only after a reviewed member-pin edit adopts the new
resolutions and an explicit promoted-stack release is performed. Receipts
record the operations and resolutions; release tags live on the promoted
template identity, and copier-cat never writes tags into member repositories.

**Schema details.** A receipt's target kind is `subproject`, `subtemplate`, or
`template`; `operation` is `copy`, `adopt`, `upgrade`, `merge`, `resolve`, or
`export`. `Manifest.purpose` is `project`, `dependencies`, `template`, or
`lock`. `Dependency.scope` is `runtime`, `development`, `build`, or `system`;
optional `locator` points inside its owning manifest, and open `options` keeps
dependency structure flexible until CCC-77. A manifest path appears once;
dependencies nest under their manifest.

**Defect routing is typed.** Member-content defects route to the member
template's repository; stack ordering, precedence, pin, and receipt defects
route to the stack definition or promoted stack; composition-engine defects
route to copier-cat.

## Rejected alternatives

- **"No repo, no receipt"** — retracted: existence of a receipt and whether it
  claims a release are independent. Receipts are event records at every level.
- **"ephemeral" as the defining term** — its lifecycle reading caused the
  "versioned ephemeral stack" contradiction; the umbrella is *stack
  definition*.
- **Independent recipe artifact and options fingerprint** — cut by YAGNI: the
  receipt stores full applied answers; an immutable record plus its digest does
  the evidence job.
- **"lift" / "graduate" conversion** — dropped: a metatemplate is a declared
  template kind or a stack composition, not a one-way conversion event.
- **Role-only metatemplate** — rejected: the kind cannot flip when an artifact
  stamps and generates; template type is the kind.
- **Capability reading ("can be used to generate")** — rejected: generation is
  a property of template type, not mere capability.
- **Named slot vocabulary now** — "slot" enters prose only when members become
  name-addressable (CCC-9 stays roadmap).
- **Custom output types / open output schemas now** — deferred (CCC-74,
  CCC-78); fixed types and closed schemas are the safe defaults.
- **Duplicated manifest references** — rejected: dependencies nest under their
  manifest, with optional `locator`; no second manifest-path copy.
- **Standalone Copier template as the promoted stack** — rejected: promotion
  versions a stack identity composed by ccc; per-member native updates stay
  independent.

## Consequences

- `docs/project-types.md`, `docs/schema-reference.md`,
  `docs/stack-specification.md`, `docs/stack-protocol.md`,
  `docs/stack-workflow.md`, `GLOSSARY.md`, and `spec.md` C8 describe stack
  artifact v2 and native answers-file authority; the old definition+application
  contract is superseded.
- `schemas/receipt.schema.json` requires full `answers` for applied members,
  and the schema examples enforce the rule. Output schemas cite this decision.
- Native answers files remain the no-lock-in update path; deleting the stack
  artifact still loses orchestration history, never native updates.
- Promotion and explicit release cascades remain unimplemented; CCC-80 owns
  them. CCC-64's residual work owns quality-gate wiring, the ccc schema
  command, runtime validation, and v2 artifact writing.
- Follow-through remains in CCC-64 through CCC-80. Residual open questions live
  in owned drafts with safe defaults: collection definition alignment
  (draft-7), unpromotion (draft-8), and attestation export (draft-9). Existing
  schema-reference automation and deferred design items stay in their
  referenced tasks.
