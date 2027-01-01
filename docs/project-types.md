# Project and template types

Status: draft, version 0.1. Owner: bdavis. Last reviewed 2026-12-31.

This document defines projects, generated outputs, template types, and the
minimal complete project skeleton. It is tool-neutral: Copier is an adapter,
not part of the definitions. The [Copier mapping](#copier-mapping) at the end
names the concrete files and settings that let copier-cat validate the
definitions today.

## Project

A **project** is a version-controlled directory tree with its own identity and
history. A git repository (working tree plus `.git`) is the canonical form.
The project is the unit copier-cat renders, updates, and validates; a
repository is its storage, and a working tree alone is not yet a project.

Rejected definitions: any directory (no identity or history), the VCS object
store alone (no files to work in), and "project = template" (the template is
the reusable source; the project is the generated instance).

## Output types

Every project produced by copier-cat is one of two output types:

- **Subproject** — a project produced by rendering a project template. An
  ordinary working project unless it is also a subtemplate.
- **Subtemplate** — a subproject that is itself a project template. Stamping a
  subtemplate produces a subproject. It is the product of a metatemplate.

A subtemplate is a subtype of subproject: every subtemplate is a project and
answers to the same minimal project attributes.

## Template types

A template type is named by what it makes. Roles describe the part a template
plays in a stack; product type is separate.

| Template type                         | Makes                                                       | Self-sufficient?                              | Foundation of a stack?       |
| ------------------------------------- | ----------------------------------------------------------- | --------------------------------------------- | ---------------------------- |
| **Base** (project template)           | **subproject**                                              | Yes: renders a complete project alone         | Yes, for a subproject stack  |
| **Metatemplate**                      | **subtemplate**                                             | Yes: renders a complete template alone        | Yes, for a subtemplate stack |
| **Overlay**                           | **files and tasks** scoped to one purpose or responsibility | No: needs a target project                    | No                           |
| **Specialization** (deferred, CCC-71) | transforms a given base                                     | No: expects one or more bases as a dependency | No                           |

A metatemplate is a template kind, not an output type. Its product is a
subtemplate; it is not a subtype of subtemplate.

A **stack** is a project template composed of at least one foundation member —
a base (making a subproject) or a metatemplate (making a subtemplate) — plus
zero or more overlays. All foundation members must have the same kind. A stack
produces the foundation's product; overlays never change the output type.

## Minimal complete project skeleton

Every generated (sub)project must validate as a single typed object. The
universal floor is language-agnostic; language-specific bases add their own
manifests and layout through structure rules.

| Attribute         | Requirement                                       | Tool-neutral meaning                                                                                     |
| ----------------- | ------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| `type`            | `subproject` or `subtemplate`                     | Declared by the producing template/stack and confirmed on the rendered output                            |
| `name`            | stable project identity                           | Matches the root directory identity                                                                      |
| `root`            | one project directory                             | The project boundary, also a VCS repository root                                                         |
| `vcs`             | version control present                           | Git is required; the repository is the project's history anchor                                          |
| `readme`          | `README.md` at the project root                   | Minimum documentation: explains what the project is, what was generated, and how to start                |
| `docs`            | `docs/` directory at the project root             | Documentation home separate from the README; may be overridden only by an explicit `docs` path attribute |
| `license`         | `LICENSE` file at the project root                | States the license terms or an explicit "All rights reserved" notice                                     |
| `manifests`       | `Manifest` list; may be empty                     | Language-specific declaration files by role; each manifest owns its `dependencies`                       |
| `structure_rules` | expected-structure contract, e.g. `.alint.yml`    | Every template ships rules for what its output must contain; validation runs them                        |
| `provenance`      | template identity, resolved versions, and answers | Makes the project updatable without copier-cat; one record per applied member                            |

A **manifest** is a project-root declaration file; its filename and syntax are
language-specific (`pyproject.toml`, `package.json`, `Cargo.toml`, or for a
subtemplate `copier.yml`). The typed object always carries `manifests`, even as
an empty list. Each base template's structure rules declare which files fill
those roles, so changing a language's manifest file or format changes the
mapping, not the object shape.

### Manifests and dependencies

```text
Manifest
  path:          path relative to project root
  format:        adapter name, e.g. toml, json, yaml, text
  purpose:       project | dependencies | template | lock
  dependencies:  [Dependency, ...]

Dependency
  name:       string
  constraint: string | null       # version range, or null when unconstrained
  scope:      runtime | development | build | system
  locator:    string              # optional pointer into the owning manifest
  options:    object              # optional flexible template-defined options
```

- **One source of truth:** the manifest path is recorded once; dependencies
  live inside the manifest that declares them, so a dependency has no second
  manifest-path field. `locator` may point inside that manifest (for example
  `project.requires-python`) when the exact declaration site is useful.
- `purpose: project` is the main project declaration; `purpose: template` is a
  subtemplate's template declaration; `dependencies` and `lock` are separate
  dependency and lock files when an ecosystem splits them.
- `manifests` may contain multiple entries. A language-agnostic plain project
  may have `manifests: []`; a language base's structure rules require its
  manifest and adapter.
- A manifest format with no registered adapter still validates by presence and
  path; its `dependencies` may be empty until an adapter exists. `options` is
  the flexibility valve until dependency structure is designed in more detail.

A minimal subproject example (base `python-project-template`): root directory,
`README.md`, `docs/`, `LICENSE`, `pyproject.toml` required by its structure
rules, `.alint.yml`, `.copier-answers.python-template.yml`, git repository,
source and tests as required by that template's alint rules.

A minimal subtemplate example (metatemplate output): root directory,
`README.md`, `docs/`, `LICENSE`, generated `copier.yml` template declaration,
template source tree (`template/` or `_subdirectory` root), generated
`.alint.yml` rules for the future subproject, and the metatemplate's
answers/provenance record.

`.gitignore` and language manifests are supplied by the base template's
structure rules. CONTRIBUTING, CODE_OF_CONDUCT, and CITATION are public-project
community files, not minimum requirements.

### What a consumer needs

A user consuming a generated project or template they did not create needs to
answer five questions from the output itself:

| Consumer question                                     | Where the output answers it                                                                                                              |
| ----------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| What is this, and how do I start?                     | `README.md` names the project, what generated it, what to review first, and the quick-start pointer                                      |
| Where are the deeper docs?                            | `docs/` directory; the template's expected-structure rules decide what must be inside                                                    |
| May I use, change, or share it?                       | `LICENSE` states the license or "All rights reserved"                                                                                    |
| What made it, and how do I update it?                 | `provenance` records the template identity, versions, and answers; native answers files give the update path                             |
| How do I check it is intact and what does it require? | `structure_rules` (alint) define and validate expected structure; a subtemplate also declares its template contract so it can be stamped |

For a subtemplate, the template contract and its README/docs must also tell the
next consumer how to stamp it and what output type it makes. For an overlay,
the contribution object states its purpose, targets, files/tasks, and structure
rules; it has no project identity of its own.

### Output schemas

The typed objects live in `schemas/`; their human-readable reference is
[`schema-reference.md`](schema-reference.md).

- `schemas/subproject.schema.json` — the universal project floor; excludes
  `template_root` and template-purpose manifests.
- `schemas/subtemplate.schema.json` — the universal project floor plus
  `template_root` and a manifest with `purpose: template`; excludes
  `type: subproject`.
- `schemas/overlay.schema.json` — `type: overlay`, `purpose`, `applies_to`, at
  least one of `files` or `tasks`, `structure_rules`, and `provenance`; excludes
  project identity, root, VCS, README, docs, and LICENSE.

```text
ProjectOutput (common floor)
  type:            subproject | subtemplate
  name:            string
  root:            path
  vcs:             { kind: git, root: path }
  readme:          path
  docs:            path
  license:         path
  manifests:       [Manifest, ...]   # each manifest owns its dependencies
  structure_rules: path
  provenance:      [path, ...]

Subtemplate adds:  template_root: path
```

**Extension rule:** the three output schemas are closed (`unevaluatedProperties: false`). Template-specific requirements extend through the template's
manifest fields and alint structure rules, not by adding arbitrary fields to the
output object. If a new common field is needed later, add it once to the shared
project definition in `defs.schema.json`. Optional schema extensions (CCC-78)
and path-pattern dispatch for optional valid extension schemas (CCC-79) are
deferred with closed schemas as the current default. Custom output types are
deferred separately (CCC-74, with fixed types as the safe default).

Validation compares the declared template/stack output type with this object
and runs the template's alint rules. A mismatch fails loudly; copier-cat never
reclassifies a result silently.

Research basis: GitHub's repository best-practices page recommends a README for
every repository and lists license and community files alongside it. The
OpenSSF OSPS Baseline requires documentation and a license at maturity.
Practitioner repository standards add `.gitignore`. LICENSE is required here
even for private projects: an explicit "All rights reserved" notice is the
minimum. Rejected as universal: manifest (language-specific), `.gitignore`
(ecosystem-specific; template rules), CONTRIBUTING/CODE_OF_CONDUCT/CITATION
(public-project extras).

## Present / not present by template type

|                          | Base                                                   | Overlay                                                                  | Metatemplate                                                                                  |
| ------------------------ | ------------------------------------------------------ | ------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------- |
| **Product**              | Complete subproject                                    | Scoped files and tasks                                                   | Complete subtemplate                                                                          |
| **Self-sufficient**      | Yes                                                    | No; needs a target                                                       | Yes                                                                                           |
| **Template declaration** | Own questions and settings                             | Own questions and settings for its concern                               | Own authoring questions; produces a template's declaration                                    |
| **Template tree**        | Full project skeleton                                  | Only the files it owns or contributes                                    | Template declaration, template tree, tests, and structure rules for the generated subtemplate |
| **Tasks**                | Project setup/update tasks                             | Tasks for its responsibility                                             | Tasks for the generated template repository                                                   |
| **Not present**          | No dependency on another template; no required overlay | No complete project skeleton, no project identity, no output-type change | No generated application code; no base/overlay required for validity                          |

## How metatemplates are generated

- **Authored directly** as a project template whose output is a template. The
  existing `copier-template-copier-template` uses a template subdirectory and
  suffix so the generated template's Jinja stays literal, then emits a
  `copier.yml`, template tree, docs, tests, and `.alint.yml` rules.
- **Composed as a stack**: a metatemplate foundation plus overlays (for
  example CI) produces a subtemplate. By product that stack is a composite
  metatemplate.
- **Generated by another metatemplate** (a metatemplate producing a
  metatemplate) is a later roadmap item, not part of this definition.

## Copier mapping

The definitions above are runner-neutral. Copier supplies these concrete
attributes for validation:

| Tool-neutral attribute       | Copier mechanism                                                                                |
| ---------------------------- | ----------------------------------------------------------------------------------------------- |
| Template declaration         | `copier.yml` at the template root; for a subtemplate, the generated template's own `copier.yml` |
| Template content root        | `_subdirectory` (defaults to the repository root)                                               |
| Template suffix and escaping | `_templates_suffix`, `_envops`                                                                  |
| Questions                    | Questions in `copier.yml`                                                                       |
| Provenance and native update | `.copier-answers.<name>.yml` per member; `copier update -a <answers_file>`                      |
| Tasks and migrations         | `_tasks`, `_migrations`                                                                         |
| Expected structure rules     | `.alint.yml` (extends alint bundles) run by `alint`                                             |
| Version control              | Git repository at the project root                                                              |

These are adapter fields, not the definitions. A different rendering runner
supplies its own equivalents at the same seam.
