# Draft 6 — Taxonomy for projects, templates, and receipts

**Status**: pre-decision review draft — **not** a decision record. Reconciled
2026-12-31 with `docs/project-types.md`, `docs/schema-reference.md`, and
`schemas/*.schema.json`. On approval this becomes a new decision record (next
free id) and the referenced docs become its supporting specification.

**How to review**: attack the conclusions, not the process. Terms marked
*(approved)* passed the maintainer. Apply the deletion test: if a term were
deleted, what complexity reappears across callers? A term that fails the test
should be cut or merged.

## System summary

A **project** is a version-controlled directory tree with its own identity and
history; git is the canonical VCS. Every project produced by copier-cat is a
**subproject** or a **subtemplate** (a subproject that is itself a project
template). **Overlays** contribute scoped files and tasks to a project; they are
not projects.

A **stack** is a project template composed of at least one foundation member —
a **base** (making a subproject) or a **metatemplate** (making a subtemplate) —
plus zero or more overlays. Template type is named by what it makes; there is
no separate `produces` field. Output type is the foundation's product; base and
metatemplate foundations cannot be mixed, and at most one metatemplate is
allowed per stack for now. Specialization is a deferred overlay type (CCC-71).

Every output validates as a typed object. Output schemas are closed for now;
template-specific requirements live in manifest fields and alint rules.
Optional schema extensions (CCC-78) and path-pattern schema dispatch (CCC-79)
are deferred. Every project template and metatemplate must ship expected-
structure rules (`.alint.yml`); alint validation integration is CCC-73.

A **receipt** is an immutable record of one copier-cat operation, stored as a
YAML file, one file per operation. Every attempt writes a new receipt —
including failures and refusals — and earlier receipts are never rewritten.
A failed attempt links to the last successful receipt through `previous`.
**Promote** *(approved)* saves a stack definition as its own stampable,
versioned template identity; a promoted stack is a composite project template.

## Current terms

| Term                     | Definition                                                                                        | Boundary test                                           |
| ------------------------ | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| **Project**              | Version-controlled directory tree with identity and history; git canonical                        | The unit ccc renders, updates, validates                |
| **Subproject**           | Project produced by a project template; includes ordinary projects and subtemplates               | —                                                       |
| **Subtemplate**          | Subproject that is itself a project template; stamping it produces a subproject                   | Product of a metatemplate                               |
| **Base**                 | Self-sufficient project template that produces a subproject                                       | Foundation of a subproject stack                        |
| **Metatemplate**         | Self-sufficient project template that produces a subtemplate; a template kind, not an output type | Foundation of a subtemplate stack                       |
| **Overlay**              | Project template that produces files and tasks scoped to a purpose or responsibility              | Not a project; never changes output type                |
| **Specialization**       | Deferred overlay type that transforms a given base and expects base dependencies                  | Not part of current model (CCC-71)                      |
| **Stack**                | Composition of at least one foundation member plus optional overlays                              | Output is foundation's product                          |
| **Membership**           | One ordered entry in a stack: template source and template type                                   | Member order is composition order                       |
| **Promote** *(approved)* | Save a stack definition as its own stampable, versioned template identity                         | Ends definitionhood                                     |
| **Promoted stack**       | A stack that has undergone promote; composite project template                                    | Stamps like a project template                          |
| **Stack definition**     | Reusable ordered input: what the next application should do                                       | Own repo? No → definition                               |
| **Receipt** *(approved)* | Immutable record of one copier-cat operation on a target                                          | One YAML file per operation                             |
| **Member**               | One ordered stack entry                                                                           | **Slot** stays gated until members are name-addressable |

Full field schemas and examples: `docs/schema-reference.md`,
`docs/project-types.md`, and `schemas/`.

## Rules

1. **One source of truth.** The native answers files own each member's current
   version, source, and answers. A stack artifact v2 holds only what the runner
   cannot express. A manifest path appears once; dependencies are nested under
   their manifest. Output schemas are closed (`unevaluatedProperties: false`).
1. **Receipts are event records.** They record what ccc did, never current
   project state. Every attempt — including failures and refusals — creates a
   new receipt; a failed attempt points at the last applied receipt through
   `previous`. Earlier receipts are never rewritten.
1. **Failure is structured.** `status` is `preview`, `applied`, `partial`,
   `failed`, or `refused`. Failed, partial, and refused receipts carry at least
   one `failure` (`stage`, `message`, optional `member`/`detail`). `rolled_back`
   marks restoration to the pre-operation target state.
1. **Identity survives deletion; bytes need a source.** A receipt records a
   resolved `commit` or `content_digest` (never a fabricated commit). A digest
   detects a moved ref and allows rebuild while some source holds the object;
   it does not itself supply content.
1. **Outcomes and policy are separate.** A receipt records rules actually
   applied (`rules_applied`, outcome `selected`/`merged`/`edited`, source
   `declared`/`review`). Editable policy lives in the stack definition. The
   receipt stores full applied answers; there is no separate recipe artifact and
   no options fingerprint.
1. **Type is named by product.** Base → subproject, metatemplate → subtemplate,
   overlay → files/tasks. No redundant `produces` field; stack output derives
   from its foundation. A mismatch fails loudly; ccc never reclassifies output.
1. **Project floor is language-agnostic.** Type, name, root, git VCS, `README.md`,
   `docs/`, `LICENSE` (terms or "All rights reserved"), manifests with nested
   dependencies, structure rules, and provenance. Manifests and language layout
   are template-defined through alint rules.
1. **Every template ships structure rules.** Project templates and
   metatemplates define expected output structure with alint rules; ccc sets
   boundaries and reports violations without controlling user content.
1. **Alint and output schemas stay bounded.** Output schemas define the minimum
   and are closed; template-specific extensions live in manifests and alint
   rules. Optional output extensions and pattern dispatch are deferred
   (CCC-78, CCC-79); custom output types are deferred with fixed types as the
   safe default (CCC-74).
1. **Defect routing is typed.** Member-content defects route to the member
   template's repo; stack ordering/precedence/pin/receipt defects route to the
   stack definition or promoted stack; composition-engine defects route to
   copier-cat.

## Schema and stack-artifact decisions

- `schemas/subproject.schema.json`, `schemas/subtemplate.schema.json`, and
  `schemas/overlay.schema.json` validate generated outcomes; shared definitions
  live once in `schemas/defs.schema.json`.
- A subtemplate adds `template_root` and requires a manifest with
  `purpose: template`; a subproject excludes `template_root` and template-
  purpose manifests.
- Stack artifact v2 contains `definition`, a `native` member-to-answers-file
  binding, and optional `last_receipt`. Version 1 is read-only for shipped
  projects; v1 copies answers-file state and can go stale.
- A receipt's target kind is `subproject`, `subtemplate`, or `template`.
  `operation` is `copy`, `adopt`, `upgrade`, `merge`, `resolve`, or `export`.
- `Manifest.purpose`: `project`, `dependencies`, `template`, or `lock`.
  `Dependency.scope`: `runtime`, `development`, `build`, or `system`; optional
  `locator` points inside its owning manifest, and open `options` keeps
  dependency structure flexible until CCC-77.

## Rejected alternatives

- **"No repo, no receipt"** — retracted: existence of a receipt and whether it
  claims a release are independent. Receipts are event records at every level.
- **"ephemeral" as the defining term** — its lifecycle reading caused the
  "versioned ephemeral stack" contradiction; the umbrella is *stack definition*.
- **Independent recipe artifact and options fingerprint** — cut by YAGNI: the
  receipt stores full applied answers; an immutable record plus its digest does
  the evidence job.
- **"lift" / "graduate" conversion** — dropped: a metatemplate is a declared
  template kind or a stack composition, not a one-way conversion event.
- **Role-only metatemplate** — rejected: the kind cannot flip when an artifact
  stamps and generates; template type is the kind.
- **Capability reading ("can be used to generate")** — rejected: generation is a
  property of template type, not mere capability.
- **Named slot vocabulary now** — "slot" enters prose only when members become
  name-addressable (CCC-9 stays roadmap).
- **Custom output types / open output schemas now** — deferred (CCC-74,
  CCC-78); fixed types and closed schemas are the safe defaults.
- **Duplicated manifest references** — rejected: dependencies nest under their
  manifest, with optional `locator`; no second manifest-path copy.

## Stress cases (resolved; re-attack them)

1. **Duality** — a metatemplate can be composed in a stack or authored directly;
   its product is a subtemplate. Type does not flip per use.
1. **Subtemplate nesting** — a subtemplate is a project and a template; its
   output is a subproject. Generating a metatemplate from another metatemplate
   is later roadmap.
1. **"Isn't a versioned unsaved stack a receipt?"** — a stack definition never
   versions; a receipt records an operation, while a version belongs to a
   promoted template identity.
1. **Duplicate state drift** — native answers files own current state; receipts
   record events; stack artifact v2 references by binding/digest rather than
   copying. Plain `copier update` cannot make a receipt stale.
1. **Output shape vs declared type** — declared template type and rendered
   `ProjectOutput` are compared; schema/alint mismatch fails loudly.

## Relationship to existing decisions

- **CCC-13** (standalone templates from stacks) — older *export/snapshot*
  vocabulary is not carried into the current output schemas; reconcile CCC-13
  with the subtemplate/metatemplate model when scoped.
- **decision-12** (one artifact: definition + application state) — the stack
  artifact remains project-local and disposable; v2 removes duplicated
  answers-file state.
- **decision-14** (Copier native version selection) and **draft-5**
  (predictable incrementation) — receipts consume their resolved outputs.

## Open items and deferred follow-through

- **Draft-6 to decision record**: on approval, create the next decision record
  and link `docs/project-types.md`, `docs/schema-reference.md`, and schemas.
- **CCC-64** residual: quality-gate wiring, ccc schema/validate command,
  ccc read/write validation, `jsonschema` runtime dependency.
- **CCC-73** (high): alint integration into ccc and all project/meta templates.
- **CCC-76** schema-reference docs automation; **CCC-79** path-pattern schema
  dispatch; **CCC-77** dependency metadata expansion; **CCC-72** YAML/TOML
  schema migration scoping; **CCC-75** Python typing overlay scope.
- **CCC-65–71** deferred app-state/template/overlay work; **CCC-74/78**
  custom output types and optional output schema extensions.
- **Collection** definition (monorepo storage/incrementing format) still needs
  glossary alignment; **unpromotion** remains deliberately unnamed; **attestation
  export** and **subproject-level receipts** remain reserved.
- **Cascade trigger** for promoted stack releases needs a written rule:
  upstream releases are reported, not auto-applied; cascade should fire on a
  reviewed pin edit plus explicit promoted-stack release (decide in the next
  review round).

## Review charter

Attack before this becomes a decision:

1. **Term depth** — deletion test per term: if you deleted *receipt*, *promote*,
   *promoted stack*, *metatemplate*, or *subtemplate*, what complexity
   reappears across callers? Merge or cut terms that fail.
1. **One source of truth** — find any surviving duplicate state or manifest
   reference across stack artifact, output object, receipt, and native answers.
1. **Output type boundary** — find the case where base/metatemplate/overlay
   output rules fail, especially nested or composed templates.
1. **Receipt sufficiency** — do members, resolved commit/content digest,
   answers, rules_applied, and failures cover rebuild/audit/fan-out, or what is
   missing?
1. **Defect routing** — name a defect class the routing rule misclassifies.
1. **Schema closure and extension** — does closed-schema + alint approach hold
   for a real template need without arbitrary fields?
