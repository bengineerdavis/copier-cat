---
id: CCC-44
title: 'Implement ccc upgrade: forward-update a stamped subproject and its stack'
status: To Do
created_date: 2026-12-03 01:23
updated_date: 2026-12-03 01:23
dependencies:
- CCC-34
- CCC-38
references:
- docs/stack-protocol.md
- docs/stack-specification.md
- docs/copier-cat-vs-copier.md
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A stamped subproject cannot yet be brought forward by `ccc` at all. `docs/stack-protocol.md` defines `upgrade` as an operation and `docs/copier-cat-vs-copier.md` lists it as "Designed, not built"; no code and no task owned the implementation — CCC-39 landed adopt convergence/backup and CCC-40..43 are repairs, so this is the unclaimed gap.

Ship:

- `ccc upgrade [PROJECT] [--stack STACK]` moving one already-stamped subproject to the versions its stack resolves, applying each member native `copier update -a ANSWERS_FILE` in declared order. Copier stays the update engine; cc orchestrates and never implements a competing merge or renderer.
- Superset-of-Copier flag parity: mirror `copier update` where behavior is the same act — `--dry-run` (the existing ccc spelling, and the `copier check-update` answer documented in docs/copier-cat-vs-copier.md; `--pretend` may alias it), `--vcs-ref`, `--defaults`, `--conflict rej|inline`, `--context-lines`, `--quiet`. Stack-only needs that Copier has no syntax for (member ordering, `partial` state, resume, whole-stack result) are extensions and carry their own documented grammar rather than being forced into Copier flag shapes.
- Honest failure: detect conflicts by the real signal (inline markers plus a dirty tree; Copier removes `.rej` under conflict=inline and exits 0), stop rather than claim success, record `partial` with which members applied, and resume on the next run instead of re-applying finished members. Cross-operation resumability coverage stays with CCC-35; this task ships the upgrade behavior and its own regression tests.
- No-op detection: unchanged resolved inputs perform zero writes, including no rewrite of native answers files; a changed ref is new work, not a no-op.
- Restorable backup before any destructive project write, reusing the adopt backup machinery CCC-39 landed. Reset/restore and quarantine requirements belong to CCC-34; follow them rather than defining new ones.
- One versioned `--json` result and stderr `--debug` diagnostics; `--json` without an approval flag is a read-only preview and never prompts.
- Dogfood: upgrade a python-plus-agentic-overlay subproject across a real template version bump, and prove independent native updates still work afterwards. The full no-lock-in matrix stays with CCC-38; this run is evidence CCC-38 can cite.

Constraints:

- Follow `docs/stack-protocol.md` (operations, consent scope, target discovery, two-stage conflict resolution) and `docs/stack-specification.md` (the `.stack.yml` definition/application sections). Do not invent parallel structures.
- One subproject per invocation; batch upgrades, if ever added, orchestrate this primitive with separate previews and approvals.
- No commits, pushes, or PRs from cc. Native answers files remain authoritative; no lock-in — removing cc leaves plain `copier update -a` working.
- Do not fold migration execution in here; adopt/update migration debt is tracked separately and the mechanism lives upstream.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 ccc upgrade runs each member native copier update -a ANSWERS_FILE in declared order through Copier, never a competing merge or renderer
- [ ] #2 Copier-equivalent flags mirror copier update where the act is the same (--dry-run, --vcs-ref, --defaults, --conflict, --context-lines, --quiet), and stack-only extensions are documented with their own grammar
- [ ] #3 Conflicts are detected by inline markers plus a dirty tree (never a .rej rescan) and stop the run instead of claiming success
- [ ] #4 A failed run records partial with the members applied and resumes on the next invocation without re-applying finished members
- [ ] #5 Unchanged resolved inputs perform zero writes, including no rewrite of native answers files
- [ ] #6 A restorable backup is taken before any destructive project write and restore works without cc
- [ ] #7 --json emits one versioned result and is a read-only preview without an approval flag; --debug writes diagnostics to stderr
- [ ] #8 Dogfood upgrade of a python-plus-agentic-overlay subproject across a real version bump leaves both templates natively updatable afterwards
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->
Verb settled by the maintainer 2026-11-25: prefer update-or-upgrade wherever behavior mimics or extends the same Copier act, and keep stack-only commands as-is. The project already fixed this in docs/stack-protocol.md — three verbs: copy (copier copy), adopt (copier#2486), upgrade (copier update -a ANSWERS_FILE), the native equivalents required by decision-6. So this task is `upgrade`, not `update`; no pushback needed.

Copier facts this design depends on (verified against the pinned Copier 9.19.1 source, not docs):

- With conflict=inline, `_apply_update` removes `.rej` files and `run_update` exits 0 even when it conflicted. A `.rej` rescan finds nothing; the real signal is inline markers plus a dirty tree.
- Copier refuses to update a dirty Git tree. After one member's real version bump, its changes must be committed or stashed before the next member updates. Upgrade must surface this boundary, never commit on the user's behalf.
- Read the answers path from `worker.answers_relpath`, not `worker.template.answers_relpath`.
- `run_update` accepts `vcs_ref` as `str | VcsRef | None`.

Starting points in the code (as of origin/main 06e9dfd):

- `src/copier_cat/adopt.py`: `detect_stamped` (second-stamp refusal that points at upgrade), `backup_before_overwrite` and `restore_backup` (the `.ccc-backup/` manifest from CCC-39).
- `src/copier_cat/assemble.py`: `_write_stack_artifact` (writes the `definition` and `application` sections), `_native_update_commands`, `_check_native_update` (verifies one native update in a preview), and `AssemblyError(stage, message)` (existing stages: catalog, answers, render, validation).
- `src/copier_cat/cli.py`: existing flag spellings (`--dry-run`, `--yes`, `--json`, `--defaults`, `--trust`, `--stack`, `--catalog`) to reuse rather than reinvent.
- Tests: `tests/test_assemble_composition.py` holds the public lifecycle scenario `test_extended_stack_native_updates_survive_stack_artifact_removal` (see backlog doc-13); extend in the same style.

Known gap to fix here: single-template `adopt` updates native answers files but never refreshes an existing `<stack>.stack.yml`, so the artifact can be stale. Upgrade must not assume the artifact matches the native answers files; reconcile from the answers files as the authority.

Migration execution is out of scope. spec.md C1 requires adopt to run or report owed `_migrations` (main commit 479e142); no task implements it yet.

Numbered 44 because CCC-39 was consumed by adopt convergence/backup and CCC-40..43 by the decision-10 repair set.
<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
