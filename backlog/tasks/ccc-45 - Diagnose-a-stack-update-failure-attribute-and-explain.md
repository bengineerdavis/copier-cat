---
id: CCC-45
title: 'Diagnose a stack update failure: attribute and explain'
status: To Do
created_date: 2026-12-03 01:23
updated_date: 2026-12-17 02:27
dependencies:
- CCC-44
- CCC-6
references:
- docs/stack-protocol.md
- docs/stack-specification.md
- docs/copier-cat-vs-copier.md
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Debugging a template stack is currently guesswork. When `ccc copy`, `ccc adopt`, or the forthcoming `ccc upgrade` fails, the operator sees a Copier exit status and a dirty tree with no way to answer three separate questions: which template and which answers produced this file or this merged key, why did composition collide here, and which stage actually broke. `inspect` is named as a read-only operation in `docs/stack-protocol.md` but nothing defines what it reports, and no task owns diagnosing stacks at all.

Ship:

- A read-only diagnostic surface (`ccc inspect` and/or a failure report emitted by failing commands) that answers attribution: for a given rendered path or merged key, which member produced it, from which source path and ref, under which answers. Derives this from the resolution report and native answers files rather than a new ownership database.
- Conflict explanation: for each reported collision, name the members and the exact shared identity (key, path, or region) that collided, which precedence rule applied, and what a reviewer must decide when no rule applies.
- Stage triage that separates four distinct failures instead of reporting one opaque error: template render failure, composition/merge failure, native update conflict, and the subproject own tests or validation failing. Each names the stage, the member, and the next safe step.
- Evidence retention: on failure, keep the inputs needed to reproduce (stack definition and application sections, resolved plan, answers actually used, the preview or refusal evidence) plus a single documented command that replays the diagnosis.
- `--json` output with the same versioned result, and `--debug` stderr diagnostics that never replace the human explanation.

Constraints:

- Read-only: diagnosis never writes to the subproject, the stack artifact, or the source templates. No commits, no publication.
- Reuse the existing resolution report and stack artifact; do not add a second bookkeeping format.
- Do not implement a second merge engine or re-run a failing operation as a side effect of inspecting it; replay must be explicit and dry.
- Scope is stacks and stamped subprojects. Diagnosing arbitrary Copier templates with no stack involvement is out of scope.
- Depends on CCC-44 for the failure states it explains; it may ship the attribution half earlier and the update-conflict half once upgrade lands.
- CCC-18 owns the user-facing error explanation and the opt-in bug-report flow. This task supplies the stack-specific diagnosis those explanations draw on and must not build a second error or reporting format.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Attribution answers which member, source path, ref, and answers produced a given rendered path or merged key
- [ ] #2 Every reported collision names the members, the exact shared identity that collided, the precedence rule applied, and the reviewer decision when no rule applies
- [ ] #3 Failures are classified into render, composition, native-update-conflict, and subproject-validation stages, each naming the member and next safe step
- [ ] #4 Failure evidence (stack definition/application, resolved plan, answers used, preview or refusal) is retained with one documented replay command
- [ ] #5 Diagnosis is read-only: no writes to subproject, stack artifact, or source templates; replay is explicit and dry
- [ ] #6 --json emits the same versioned result and --debug writes stderr diagnostics without replacing the human explanation
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->
Split from the update task deliberately: CCC-44 ships orchestration (one logical change, its own tests), CCC-45 ships evidence and reporting. Keeps each PR right-sized to one logical change.

Numbered 45; CCC-40..43 belong to the decision-10 repair set and CCC-44 is the upgrade implementation.

The resolution report does not exist yet. CCC-6 owns recording it; today composition reports a same-key conflict only as an error string in `_compose_members` (`src/copier_cat/assemble.py`). Attribution and collision explanation build on CCC-6's report, so that half waits for it.

Stage triage can start from what exists: `AssemblyError(stage, message)` in `src/copier_cat/assemble.py` already carries stable stages (catalog, answers, render, validation). Extend those stages rather than adding a parallel classification. Native update conflicts come from CCC-44.

Starting points (as of origin/main 06e9dfd): `_write_stack_artifact` for the `definition` and `application` sections, native answers files for source, ref and answers, and `docs/stack-protocol.md` for the read-only `inspect` operation.
<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
