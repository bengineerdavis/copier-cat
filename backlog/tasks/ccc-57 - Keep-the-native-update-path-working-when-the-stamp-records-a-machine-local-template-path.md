---
id: CCC-57
title: Keep the native update path working when the stamp records a machine-local
  template path
status: To Do
created_date: 2026-12-22 06:27
labels:
- stamp
- dogfood
references:
- backlog/decisions/decision-14 - Composing-stamps-Copier-s-native-version-selection-and-refuses-unresolvable-stamps.md
- backlog/tasks/ccc-38 - Prove-the-no-lock-in-boundary-on-dummy-projects.md
- .copier-answers.copier-cat.yml
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
copier-cat's own answers file records _src_path: /home/bdavis/code/projects/personal/templates/python-project-template, a path on one machine. On any other machine, plain 'copier update -a .copier-answers.copier-cat.yml' fails with 'Local template must be a directory.', so the no-lock-in update path only works where the project was stamped. copy and adopt stamp local catalog paths the same way.

Ship:

- A recorded decision on what copy and adopt stamp as _src_path for local templates (for example the template's git remote URL when one exists), or why a local path stays
- The stamping change that implements the decision, with a test that runs a native update from a different checkout location
- copier-cat's own answers file corrected so copier update works on this machine

Constraints:

- Copier stays the update engine; the stamp must be something plain copier update -a resolves
- Consistent with decision-14's refuse-unresolvable-stamps rule
- The user works on several machines with different home paths; the fix must not depend on one layout
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A decision record states what _src_path copy and adopt stamp for local templates
- [ ] #2 A test runs a native copier update from a checkout location other than the stamping one and passes
- [ ] #3 copier update -a .copier-answers.copier-cat.yml succeeds in copier-cat on this machine
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->
Reproduction (2026-12-21, copier-cat main 54f4d95, agentic-project-template HEAD 831fa61 dirty; run on a scratch clone, never this checkout):
  git clone ~/code/personal/templates/copier-cat "$S/cc" && cd "$S/cc"
  uvx copier update --defaults -a .copier-answers.copier-cat.yml
Observed: ValueError: Local template must be a directory. (_src_path points under /home/bdavis/, this machine is /Users/ben.davis/).
Not verified: whether copy/adopt today stamp an absolute local path for catalog members (likely, given catalog paths); whether Copier accepts a remote URL with a local checkout override.
Suggested skills: review-best-practices (how Copier users handle local template paths), tdd.
Handoff: every claim above was true on 2026-12-21 and may have moved; re-run the reproduction before acting. Source: copier-cat session applying the template stack to copier-cat itself (dogfood); full context in this task and its references, not in chat.
<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
