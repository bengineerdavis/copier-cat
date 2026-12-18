---
id: CCC-52
title: Move the workflow maps under ccc help and render them with typer colors
status: Done
created_date: 2026-12-18 15:57
updated_date: 2026-12-18 16:07
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
CCC-49/50 shipped the workflow maps as top-level commands (`ccc workflow`,
`ccc stack workflow`), which puts orientation beside operational verbs and
renders plain monochrome text. The maintainer wants the maps under the help
menu and colored.

Ship:

- A `ccc help` sub-app owning both maps: `ccc help workflow` (project
  lifecycle) and `ccc help stack-workflow` (stack lifecycle); the
  standalone commands are removed.
- Typer-colored rendering: headers bold cyan, the stack-workflow boundary
  and interaction point bold yellow, escape hatch bold green, shipped
  stages green, designed-not-built stages magenta — structure lines plain.
  Click strips ANSI when output is not a terminal, so piped and doc
  renderings stay plain.
- Discoverability: the top-level `ccc --help` epilog and `ccc stack --help`
  epilog each gain one pointer line to the maps.
- One source of truth preserved: maps are structured style-tagged lines in
  the package; the plain `_WORKFLOW_MAP` / `_STACK_WORKFLOW_MAP` strings
  are derived from them, the docs embed the derived plain text, and the
  sync tests still pin identity.

Constraints:

- Map content is otherwise unchanged — this is a presentation and
  placement change; docs update only where command names appear.
- A test proves the colored path: invoking with color enabled yields ANSI
  escapes; the default (piped) path yields none.
- Both help commands carry the decision-6 teaching line and exit-code
  contract.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 ccc help workflow prints the project lifecycle map and the standalone ccc workflow command is removed
- [x] #2 ccc stack workflow prints the stack lifecycle map under the stack command's help
- [x] #3 Colored rendering proven: ANSI escapes on color-enabled invocation, plain when piped, one structured source with derived plain strings
- [x] #4 Top-level and stack --help epilogs point at the maps with decision-6 teaching lines intact
- [x] #5 uv run pytest and mise run quality gates pass
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:IMPLEMENTATION_NOTES:BEGIN -->

<!-- SECTION:IMPLEMENTATION_NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Closed 2026-12-18 (with the maintainer's placement correction mid-flight): the stack lifecycle map lives under ccc stack workflow (listed in ccc stack --help), not the generic help menu; the project lifecycle map lives under ccc help workflow. Maps restructured as style-tagged line data in src/copier_cat/cli.py with derived plain strings (single source; docs embeds pinned by sync tests). Colors via typer.secho: headers bold cyan, boundary bold yellow, escape bold green, shipped green, designed magenta; click strips ANSI when piped (proven by a color=True vs default invocation test). --help epilogs point at both maps. One E501 banner trimmed and the secho kwargs unpacking replaced with explicit args for pyrefly. 163 tests, all gates clean.
Task id renumbered CCC-51 to CCC-52 (2026-12-18): CCC-51 was already claimed on another branch (prototype/cc-assembly-ux retirement) and the post-create refs audit was skipped at creation — caught by the quality gate, exactly what the retro rule added it for.
<!-- SECTION:FINAL_SUMMARY:END -->
## Definition of Done
<!-- DOD:BEGIN -->
<!-- DOD:END -->
