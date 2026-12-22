---
id: CCC-56
title: Apply a stack to an existing project with adopt --stack
status: To Do
created_date: 2026-12-22 06:27
dependencies:
- CCC-54
- CCC-55
- CCC-47
labels:
- adopt
- stack
- dogfood
references:
- docs/stack-protocol.md
- backlog/tasks/ccc-7 - Build-edit-and-forward-update-a-stack-of-copier-templates.md
- backlog/decisions/decision-12 - Store-stack-definition-and-application-state-in-one-project-artifact.md
- backlog/tasks/ccc-38 - Prove-the-no-lock-in-boundary-on-dummy-projects.md
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
copier-cat cannot apply a template stack to an existing project: 'ccc adopt --stack agentic-python .' fails with 'No such option: --stack'. docs/stack-protocol.md lists 'ccc adopt [PROJECT] (--template SOURCE | --stack STACK)' as designed, but no task owns it; CCC-7 covers new projects only and CCC-38 records that extension uses single-template adopt.

Ship:

- adopt --stack STACK applies every member of a catalog stack to an existing project, through the two-stage conflict resolution in docs/stack-protocol.md (template compatibility, then project application)
- Members already stamped are refused per decision-13 and reported with an upgrade pointer, while unstamped members proceed
- The project's stack artifact records application state per decision-12
- A dogfood run applying agentic-python to a copy of copier-cat, with plain copier update -a passing for every member afterwards

Constraints:

- Same composition library as copy; no second engine
- One project per invocation; neither stage writes before consent
- No-lock-in: removing the stack artifact leaves every member updatable with plain Copier
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 adopt --stack applies every catalog stack member to an existing project through both review stages
- [ ] #2 Already-stamped members are refused with an upgrade pointer while unstamped members proceed
- [ ] #3 The stack artifact records per-member application state
- [ ] #4 A dogfood run applies agentic-python to a copier-cat copy and plain copier update -a passes for every member
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->
Reproduction (2026-12-21, copier-cat main 54f4d95, agentic-project-template HEAD 831fa61 dirty; run on a scratch clone, never this checkout):
  git clone ~/code/personal/templates/copier-cat "$S/cc" && cd "$S/cc"
  uv run --project <copier-cat> copier-cat adopt --stack agentic-python .
Observed: 'No such option: --stack'.
Blocked by: CCC-54 (adopt's exit status is untrustworthy), CCC-55 (overlay adopt needs answer reuse), CCC-47 (dirty-template stamps). CCC-44 (upgrade) follows this task.
Not verified: catalog location for a stack applied to an existing project; behaviour when the project has local edits to shared files.
Suggested skills: tdd, codebase-design, grilling (for the open catalog question before building).
Handoff: every claim above was true on 2026-12-21 and may have moved; re-run the reproduction before acting. Source: copier-cat session applying the template stack to copier-cat itself (dogfood); full context in this task and its references, not in chat.
<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
