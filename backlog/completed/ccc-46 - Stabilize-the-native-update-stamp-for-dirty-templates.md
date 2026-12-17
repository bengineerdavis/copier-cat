---
id: CCC-46
title: Stabilize the native-update stamp for dirty templates
status: Done
created_date: 2026-12-17 04:41
updated_date: 2026-12-17 05:56
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Dogfooding real templates (2026-12-16, DOGFOOD-LOG in
~/.cache/tmp/opencode/ccc-user-tests/dogfood-20261201-205613/) found that a
dirty local template checkout makes `ccc copy`'s native-update guarantee
impossible: Copier's dirty-local path commits the working tree as a synthetic
commit in its cache clone and stamps that unresolvable ref into the rendered
answers file's `_commit:`, so a native `copier update` either cannot resolve
the ref or rewrites the answers file, and cc's validation correctly refuses
(exit 1, "native update left changes"). Unpinned real templates are the
default user state, so the shipped workflow fails on first contact with a
dirty template; pinned refs work (proven in the same log).

Ship:

- The stamp cc lands in the composed project records a template ref that a
  fresh native `copier update` resolves to a byte-stable answers file —
  `git describe --tags --always` of the real checkout (the format Copier
  itself records), or an explicit refuse-and-advise path when no stable ref
  can be recorded.
- `_check_native_update`'s `_src_path`/`_commit` rewrite uses the same
  describe format, so the validation project's committed answers file is
  byte-identical to what a native update re-renders.
- A regression test renders a dirty template fixture (uncommitted change on
  top of a commit) through `ccc copy` and asserts the composed answers file
  survives a native update byte-for-byte.
- The dogfood papercut is fixed or recorded as its own follow-up: an
  unquoted leading-zero sha ref (`ref: 0703106`) parses as a YAML 1.1 octal
  int and the catalog error does not hint at quoting.

Constraints:

- Copier's own answers-file format is the contract: cc never invents a
  `_commit` format Copier would not write itself (decision-6 teaching
  surface; spec C8 native-update escape hatch).
- The user's template checkout is never modified to make validation pass.
- The dogfood finding and evidence live in the scratch DOGFOOD-LOG; this
  task's regression test must reproduce it from a repo fixture, not that
  scratch tree.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A dirty template fixture (uncommitted change over a commit) renders through ccc copy and the composed answers file is byte-identical after a native copier update
- [x] #2 _check_native_update records _commit in git describe --tags --always format matching what Copier itself writes
- [x] #3 An unquoted leading-zero ref value either parses correctly or the catalog error names the quoting fix
- [x] #4 uv run pytest -q passes including the new dirty-template regression test
- [x] #5 A dirty template checkout with no stable ref (untagged) is refused at stage stamp with the remedy named (commit/stash, tag, or pin a ref) and nothing is written
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->

<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Closed 2026-12-16 (commit 44b0a82): root cause refined — the instability came from cc forcing vcs_ref=HEAD, not from describe-format gaps; describe-with-suffix output is itself unresolvable by copier's _resolve_ref, so the ship bullet's describe mechanism was replaced by adopting Copier's native selection (latest tag, else HEAD), whose records are byte-stable by construction. Unpinned local-git renders now use that selection; a recorded ref that does not resolve in the source checkout is refused at stage stamp with the remedy; selection-skipped checkout work is surfaced as a warning (AssemblyPlan.warnings, human + JSON). _validation_source passes the recorded commit as update ref; the dirty short-sha override and dead _git_head helper are gone. Regression tests: dirty+tagged composes with _commit=v0.1.0 and survives a real native update byte-for-byte after artifact deletion; dirty+untagged refused with advise; unquoted leading-zero ref error names the quoting fix. Dogfood rerun unpinned: python-only stack now exit 0 with the warning; agentic stack honestly refused (plain copier fails identically there). 157 tests, Ruff, pyrefly, audit clean.
<!-- SECTION:FINAL_SUMMARY:END -->
## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
