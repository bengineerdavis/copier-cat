---
id: CCC-80
title: Implement promoted stacks and explicit release cascades
status: To Do
created_date: 2027-01-01 06:28
assignee:
- bdavis
references:
- backlog/decisions/decision-16 - Taxonomy-for-projects-templates-and-receipts.md
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Promotion is defined as a versioned stack identity composed by ccc (decision-16), but no command or release flow implements it, and member releases cannot yet cascade through a reviewed pin edit into an explicit promoted-stack release.

Ship:

- A promote operation that saves a stack definition as its own versioned, stampable stack identity, preserving independent member answers files and native update paths.
- An explicit promoted-stack release flow whose version advances only after a reviewed member pin edit adopts new resolutions, with a receipt recording the release.
- Reports for available upstream member releases that never auto-apply pins or write tags to member repositories.

Constraints:

- Standalone Copier template exports stay separate; promoted stacks are composed by ccc.
- Receipts record operations and resolutions; no tag writes to member repositories.
- Decision record: Agreed with the maintainer 2026-12-31: decision-16 defines the promoted-stack contract and cascade rule.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Promotion creates a versioned stack identity and preserves each member's native answers file and updates.
- [ ] #2 Promoted-stack release advances only after a reviewed pin edit adopts member resolutions and records a receipt.
- [ ] #3 Upstream member releases are reported without auto-applying pins or writing tags to member repositories.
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
