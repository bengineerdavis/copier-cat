---
id: CCC-54
title: Diagnose adopt exiting 1 after a fully reported, rejected-only run
status: To Do
created_date: 2026-12-22 06:27
labels:
- adopt
- dogfood
references:
- src/copier_cat/adopt.py
- backlog/tasks/ccc-47 - Stabilize-adopt-s-stamp-for-dirty-templates-like-copy.md
- backlog/decisions/decision-13 - Reconcile-decision-10-remediation-with-decision-11-convergence-semantics.md
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Adopting agentic-project-template into copier-cat (already stamped from python-project-template) with --json --reject-all exits 1, yet the JSON result carries no error, lists all 18 files as rejected (applied: false), and the run still writes .agentic-answers.yml and .ccc-backup/. A script cannot tell whether adopt succeeded, and a failed run leaves a stamp behind.

Ship:

- The cause of the exit 1, recorded in this task with the evidence that proves it
- A failing regression test that reproduces the exit-status/result mismatch
- A follow-up task (or fix, if under an hour) so exit status, JSON result and written files agree

Constraints:

- Diagnose first; do not change adopt's behaviour until the cause is shown
- Decision-13's stamp-once guard and CCC-39's backup stay intact
- Check whether CCC-47 (dirty-template stamp) is the same root cause before opening a separate fix
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 This task's notes name the cause of the exit 1 with the command output that shows it
- [ ] #2 A regression test fails on the current code for the exit-status/result mismatch
- [ ] #3 A fix task exists, or the fix landed, so exit status, JSON result and written files agree
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->
Reproduction (2026-12-21, copier-cat main 54f4d95, agentic-project-template HEAD 831fa61 dirty; run on a scratch clone, never this checkout):
  git clone ~/code/personal/templates/copier-cat "$S/cc" && cd "$S/cc"
  uv run --project <copier-cat> copier-cat adopt ~/code/personal/templates/agentic-project-template . --json --reject-all -a project_name=copier-cat -a author_name='Ben Davis' -a author_email=x@y.z
Observed: exit 1; stderr only Copier's DirtyLocalWarning; JSON keys src, dst, answers_file=.agentic-answers.yml, commit=831fa61, files (18, all classification add/applied false); git status afterwards: ?? .agentic-answers.yml, ?? .ccc-backup/.
Not verified: why it exits 1; whether .agentic-answers.yml is a valid stamp; whether a clean template behaves the same.
Look first: src/copier_cat/adopt.py detect_stamped (~294), stamp (~411), the CLI exit path in src/copier_cat/cli.py.
Suggested skills: diagnosing-bugs, tdd.
Handoff: every claim above was true on 2026-12-21 and may have moved; re-run the reproduction before acting. Source: copier-cat session applying the template stack to copier-cat itself (dogfood); full context in this task and its references, not in chat.
<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
