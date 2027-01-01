---
id: CCC-65
title: Configure receipt retention with progressive archive intervals in app settings
status: To Do
created_date: 2026-12-31 18:37
references:
- backlog/decisions/decision-16 - Taxonomy-for-projects-templates-and-receipts.md
updated_date: 2027-01-01 06:28
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
One YAML file per copier-cat operation accumulates without bound, and app settings have no control over how far back receipts are kept.

Ship:

- App settings for a receipt retention horizon and progressive thinning: keep every receipt for today, the latest for each day of the previous week, the latest for each previous week of the month, the latest for each previous month beyond, in the spirit of borgbackup prune.
- A prune operation with dry-run and JSON output that applies the policy.
- Protection rules: never prune the latest applied receipt for a target, any receipt referenced by a stack artifact's last_receipt, or any receipt tied to a promoted release tag.

Constraints:

- Safe default: keep all receipts until retention is configured and enabled.
- One YAML file per receipt; pruning deletes files and never rewrites a receipt.
- Pruning is explicit, never a silent side effect of another command.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 App settings parameterize receipt retention horizon and progressive thinning intervals
- [ ] #2 A prune operation applies the policy with dry-run and JSON output
- [ ] #3 Pruning never removes the latest applied receipt, a referenced last_receipt, or a release-tied receipt
- [ ] #4 By default no receipt is ever deleted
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
