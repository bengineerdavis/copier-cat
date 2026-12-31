---
id: CCC-75
title: Scope Python runtime type enforcement and Copier typing overlay
status: To Do
created_date: 2026-12-31 23:36
references:
- https://github.com/connor-makowski/type_enforced
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Python projects generated from copier-cat's Python base have no optional runtime type-enforcement profile or bundled modern typing practices. Scope the template architecture, type_enforced policy, and typing practices before any runtime or template changes.

Ship:

- A short grilling/spec record deciding a dedicated overlay Copier template (default recommendation, keeping base projects zero-dependency) versus gated prompts in the base template, plus how copier update keeps shared pyproject.toml changes isolated in an optional dependency group or dependency-groups.
- A runtime enforcement profile for type_enforced: Enforcer for public/boundary functions and Constraint value checks, FastEnforcer for sampled hot-path checks, enabled/strict/clean_traceback defaults, and rules for pairing Pydantic or msgspec on untrusted input.
- A bundled typing-practice profile: frozen dataclasses, Enum, NewType, narrow consumer-owned Protocol interfaces, PEP 695 type aliases on Python 3.12+, and Ruff/static-checker alignment without colliding with existing linters.
- A merge-boundary decision recording Phase 1 spec, Phase 2 pilot on one existing Python repo, and Phase 3 Copier template extraction; create follow-up implementation tasks only after this scoping agreement.

Constraints:

- No runtime or template edits in this scoping task.
- Document the static/runtime boundary: NewType erases at runtime, Protocol is static, and type_enforced validates Python objects without coercion.
- Open decision: overlay template (default recommendation) vs base-template prompts; owner maintainer; safe default is a dedicated overlay so base repos stay zero-dependency.
- First step is doc-driven scoping with grilling, spec authoring, and backlog-py slicing; do not create implementation tasks before merge boundaries are agreed.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A short spec/grilling record locks the overlay-versus-base architecture and copier update behavior for shared pyproject.toml changes
- [ ] #2 The runtime enforcement profile specifies Enforcer/FastEnforcer usage, toggle defaults, and Pydantic/msgspec boundaries
- [ ] #3 The typing-practice profile is documented and aligned with existing static checkers and Ruff rules
- [ ] #4 Roadmap phases and merge boundaries are recorded, with follow-up implementation tasks created only after agreement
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
