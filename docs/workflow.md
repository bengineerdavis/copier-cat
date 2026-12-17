# Workflow map

The documented lifecycle in one picture. `ccc workflow` prints this map
in any directory; this page is the repo copy, kept byte-identical to the
CLI rendering by [a sync test](../tests/test_cli.py).

```
     author templates + catalog.yml
                  |
                  v
     ccc stack list / ccc stack show                 (inspect)
                  |
        +----------+-----------+
        v                      v
  ccc copy DEST --stack S      ccc adopt TPL PROJECT
  new project from a stack     existing project under a template
        |                      |
        | catalog -> resolve   | render -> classify -> review
        | render each template | -> apply with per-file consent
        | (copier's own        | -> back up .ccc-backup/ first
        |  version selection)  | -> stamp once; a second stamp is
        | compose disjoint +   |    refused and points at copier
        | shared files         |
        | validate + native    |
        | update check         |
        | approve -> write     |
        v                      v
  new project                stamped project
  answers files +            answers file
  <stack>.stack.yml          (.copier-answers*.yml)
        |                      |
        +----------+-----------+
                   v
     THE ESCAPE HATCH - no lock-in
     rm <stack>.stack.yml          (copy projects only)
     copier update --defaults -a <answers>   per template
                   |
                   v
     updated project - cc never needed again
```

## The stages, and where each is specified

- **Author** — templates are ordinary Copier templates; a hand-authored
  `catalog.yml` names templates and stacks
  ([spec C8](../spec.md), [stack protocol](stack-protocol.md)).
  `ccc stack new` / `ccc stack edit` are designed, not built
  ([ROADMAP](../ROADMAP.md)).
- **Inspect** — `ccc stack list` / `ccc stack show` read the catalog and
  template metadata (spec C5).
- **Copy** — new project from a stack; Copier's own version selection is
  stamped ([decision-14](../backlog/decisions/decision-14%20-%20Composing-stamps-Copier-s-native-version-selection-and-refuses-unresolvable-stamps.md));
  an existing destination is refused with a pointer at adopt
  ([decision-11](../backlog/decisions/decision-11%20-%20Copy-names-new-project-creation-assemble-is-retired-as-a-CLI-verb.md)).
- **Adopt** — existing project under a template; per-file consent; backup
  before overwrite; stamps once, then refuses a second stamp
  ([spec C1](../spec.md), decision-13, CCC-39).
- **Escape hatch** — the stack artifact is disposable; plain
  `copier update -a <answers>` continues the project with no cc at all
  ([spec C8](../spec.md)). Proven on real templates in
  [the dogfood run](dogfood-real-templates-2026-12-16.md).

## Status

| Stage | State |
| --- | --- |
| copy, adopt, stack list/show, merge, mergers, workflow | Shipped |
| stack new / stack edit | Designed, not built |
| upgrade | Designed, not built |

[ROADMAP.md](../ROADMAP.md) is the authoritative shipped-versus-planned
surface.
