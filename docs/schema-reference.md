# Schema reference

Status: draft, version 0.1. Owner: bdavis. Last reviewed 2026-12-31.

The JSON Schemas in `schemas/` are the source of truth for copier-cat
artifacts and implement the decision-16 taxonomy. This document is the
human-readable companion. Validate schemas and examples with:

```sh
uv run --script scripts/validate_schemas.py
uv run --script scripts/validate_schemas.py stack-definition path/to/stack.yml
```

`valid-*` examples must pass their schema; `invalid-*` examples must fail it.
Examples live under `schemas/examples/<schema-name>/`.

## Shared concepts

### Template type and output type

| Template type (`role`) | Makes                           | Output schema             |
| ---------------------- | ------------------------------- | ------------------------- |
| `base`                 | subproject                      | `subproject.schema.json`  |
| `metatemplate`         | subtemplate                     | `subtemplate.schema.json` |
| `overlay`              | files and tasks (not a project) | `overlay.schema.json`     |

`projectType` is `subproject` or `subtemplate`. Template type is named by what
it makes; no separate `produces` field exists.

### Project floor

Shared by `subproject` and `subtemplate` (`defs.schema.json#/$defs/project`):

| Field             | Meaning                                                           |
| ----------------- | ----------------------------------------------------------------- |
| `type`            | `subproject` or `subtemplate`                                     |
| `name`            | Stable project identity                                           |
| `root`            | Project directory and VCS repository root                         |
| `vcs`             | `{kind: git, root: path}`                                         |
| `readme`          | Path to `README.md` at project root                               |
| `docs`            | Path to documentation directory, separate from README             |
| `license`         | Path to `LICENSE`; terms or "All rights reserved"                 |
| `manifests`       | List of `Manifest` entries; each manifest owns its `dependencies` |
| `structure_rules` | Path to expected-structure rules, e.g. `.alint.yml`               |
| `provenance`      | Non-empty list of answers/update records, one per applied member  |

A `Manifest` has `path`, `format`, `purpose` (`project`, `dependencies`,
`template`, or `lock`), and an optional `dependencies` list. Nested dependencies
carry `name`, `scope` (`runtime`, `development`, `build`, or `system`), optional
`constraint` (string or `null`), optional `locator` inside the owning manifest,
and an open `options` object. The manifest path is stored once, never repeated
on its dependencies.

### Failure vocabulary

`stage`: `precondition`, `catalog`, `answers`, `render`, `compose`,
`validation`, `write`. A failure carries `stage`, `message`, optional `member`,
and optional diagnostic `detail`.

## Output schemas

### `subproject.schema.json`

Validates a generated subproject against the project floor. Use `type: subproject`. Excludes `template_root` and manifests with `purpose: template`.

Example: `schemas/examples/subproject/valid-subproject.yaml`.

### `subtemplate.schema.json`

Validates a generated subtemplate: a project that is itself a project template.
Adds to the project floor:

| Field           | Requirement                                                        |
| --------------- | ------------------------------------------------------------------ |
| `template_root` | Required path to the template content root                         |
| `manifests`     | Must contain an entry with `purpose: template` (e.g. `copier.yml`) |

Excludes `type: subproject`. Example:
`schemas/examples/subtemplate/valid-subtemplate.yaml`.

### `overlay.schema.json`

Validates what an overlay contributes to a target project. An overlay is not a
project; it has no root, VCS, README, docs, or license of its own.

| Field             | Meaning                                         |
| ----------------- | ----------------------------------------------- |
| `type`            | Must be `overlay`                               |
| `purpose`         | The responsibility it owns, e.g. `docs`, `ci`   |
| `applies_to`      | `subproject`, `subtemplate`, or `any`           |
| `files`           | Optional list of contributed/owned paths        |
| `tasks`           | Optional list of contributed tasks              |
| `structure_rules` | Path to rules for the files it contributes      |
| `provenance`      | Non-empty list of overlay answer/update records |

At least one of `files` or `tasks` is required. Example:
`schemas/examples/overlay/valid-docs-overlay.yaml`.

All three output schemas are closed (`unevaluatedProperties: false`).
Template-specific requirements extend through manifests and alint rules.
Optional schema extensions are tracked in CCC-78 (closed is the current
default), and path-pattern schema dispatch for optional valid extension
schemas is tracked in CCC-79.

## Template and stack schemas

### `template-entry.schema.json`

One catalog template entry.

| Field          | Meaning                                         |
| -------------- | ----------------------------------------------- |
| `source`       | Runner-compatible template source (required)    |
| `ref`          | Requested tag, commit, or mutable reference     |
| `role`         | `base` (default), `metatemplate`, or `overlay`  |
| `answers`      | Default answers for the template's questions    |
| `capabilities` | Declared capability names                       |
| `trust`        | Allow runner tasks/extensions (default `false`) |

### `catalog.schema.json`

Catalog document: `templates` map of id → template entry, and `stacks` map of
name → stack.

| Stack field    | Meaning                                                          |
| -------------- | ---------------------------------------------------------------- |
| `templates`    | Ordered template ids (required); copier-cat resolves their roles |
| `composition`  | Optional composition rules shared with stack definitions         |
| `requirements` | Optional constraints, e.g. at least one foundation member        |

The stack output type is derived from its foundation template's role.

### `stack-definition.schema.json`

Expanded ordered stack input, stored in a project's stack artifact.

| Field          | Meaning                                                    |
| -------------- | ---------------------------------------------------------- |
| `name`         | Stable stack name; omitted for anonymous stacks            |
| `members`      | Ordered non-empty list; list order is composition order    |
| `composition`  | Rules for collisions that must always resolve the same way |
| `requirements` | Optional constraints (`at_least_one_foundation`)           |

Each member: `id`, `source`, required `role` (`base`/`metatemplate`/`overlay`),
optional `ref`, `capabilities`, `trust`.

Membership rules: at least one foundation (`base` or `metatemplate`); base and
metatemplate cannot be mixed; at most one metatemplate. Overlays may accompany
either foundation. Composition rule fields: `file`, `identity`, `precedence`
(winner first), optional `adapter`.

### `stack-artifact.schema.json`

Project-local `<stack name>.stack.yml`. Validates two versions:

- **v2 (current):** `schema_version: 2`, `definition` (a stack definition),
  `native` map of member id → Copier answers file, optional `last_receipt`.
  Native answers files own current versions and answers; v2 has no `application`
  section and supersedes decision-12's definition-plus-application shape.
- **v1 (shipped, read-only):** `schema_version: 1`, `definition`, and
  `application` with `status`, per-member resolved source/ref/answers/native.
  v1 duplicates answers-file state and can go stale; new writes use v2.

### `receipt.schema.json`

Immutable record of one ccc operation, stored as YAML, one file per operation.

Top level: `schema_version`, `id`, `operation` (`copy`, `adopt`, `upgrade`,
`merge`, `resolve`, `export`), `created_at` (quoted string), `status`
(`preview`, `applied`, `partial`, `failed`, `refused`), `target` (`kind: subproject|subtemplate|template`), `members`, plus optional `previous`,
`copier_cat_version`, `runner_versions`, `failures`, `rolled_back`,
`composition`, `stack`, `report`.

Rules: failed/partial/refused require non-empty `failures`; preview/applied
require at least one member. An `applied` member must carry full `answers` (an
empty object is allowed for templates with no questions), because receipts are
the rebuild evidence; `answers` stays optional for previewed/failed/pending
members. `previous` points at the most recent `applied` receipt for the same
target. A failed/partial receipt is a new receipt; earlier receipts are never
rewritten. Each member records `id`, `source`, `status`, optional
`requested_ref`, `resolved` (`commit` or `content_digest`), `role`, `answers`,
and `native`.

`composition.rules_applied[]`: `file`, `identity`, `contributors`, `outcome`
(`selected`, `merged`, `edited`), `source` (`declared`, `review`); `winner`
required for `selected`, `value` required for `edited`.

## Example index

| Schema           | Examples                             |
| ---------------- | ------------------------------------ |
| catalog          | `schemas/examples/catalog/`          |
| template-entry   | `schemas/examples/template-entry/`   |
| stack-definition | `schemas/examples/stack-definition/` |
| stack-artifact   | `schemas/examples/stack-artifact/`   |
| receipt          | `schemas/examples/receipt/`          |
| subproject       | `schemas/examples/subproject/`       |
| subtemplate      | `schemas/examples/subtemplate/`      |
| overlay          | `schemas/examples/overlay/`          |
