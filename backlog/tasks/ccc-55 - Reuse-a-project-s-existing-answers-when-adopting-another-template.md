---
id: CCC-55
title: Reuse a project's existing answers when adopting another template
status: To Do
created_date: 2026-12-22 06:27
labels:
- adopt
- dogfood
references:
- src/copier_cat/adopt.py
- backlog/decisions/decision-4 - Shared-data-builds-on-copier-s-sanctioned-primitives.md
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Adopting a second template into an already-stamped project refuses with 'Question "project_name" is required', although the project's existing answers file already holds project_name, author_name and author_email. Every adopt of an overlay makes the user retype answers the project already recorded.

Ship:

- Adopt offers answers from the project's existing answers files as defaults for matching questions of the template being adopted
- The source of every reused answer is shown in the review (human output) and the --json result
- A regression test: a project stamped by one template adopts a second template sharing a question without --answers

Constraints:

- Build on Copier's sanctioned data primitives (decision-4); no private answers format
- Explicit --answers always wins over a reused answer
- Reused answers are proposals under the existing per-file consent, never silent
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Adopting a second template reuses matching answers from the project's existing answers files
- [ ] #2 Human output and --json name the answers file each reused answer came from
- [ ] #3 A regression test adopts a second template sharing a question with no --answers and passes
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->
Reproduction (2026-12-21, copier-cat main 54f4d95, agentic-project-template HEAD 831fa61 dirty; run on a scratch clone, never this checkout):
  git clone ~/code/personal/templates/copier-cat "$S/cc" && cd "$S/cc"
  uv run --project <copier-cat> copier-cat adopt ~/code/personal/templates/agentic-project-template . --json --reject-all
Observed: error: rendering ... failed: ValueError: Question "project_name" is required; .copier-answers.copier-cat.yml in the same project records project_name: copier-cat.
Not verified: which agentic questions overlap the python base beyond project_name/author_*; whether question names collide with different meanings.
Suggested skills: tdd, codebase-design.
Handoff: every claim above was true on 2026-12-21 and may have moved; re-run the reproduction before acting. Source: copier-cat session applying the template stack to copier-cat itself (dogfood); full context in this task and its references, not in chat.
<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->

<!-- SECTION:FINAL_SUMMARY:END -->

## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
