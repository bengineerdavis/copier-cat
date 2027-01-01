# Stack workflow map

The stack definition lifecycle in one picture — definitions, not
projects. `ccc stack workflow` prints this map in any directory; this
page is the repo copy, kept byte-identical to the CLI rendering by
[a sync test](../tests/test_cli.py).

```
  STACK WORKFLOW LIFECYCLE - definitions, not projects
  (the project lifecycle that consumes stacks: ccc help workflow)

  SHIPPED today:
    hand-author catalog.yml
        -> ccc stack list / ccc stack show   (inspect, verify)
        -> ccc copy DEST --stack NAME        (project workflow consumes it)

  DESIGNED, NOT BUILT:
    ccc stack new NAME    scaffold a stack definition into the catalog
    ccc stack edit NAME   modify an existing definition

  lifecycle once stack new / stack edit land:

      ccc stack new NAME
            |  define members: template ids, roles, sources,
            |  refs, capabilities
            v
      ccc stack edit NAME <--------- iterate as templates evolve
            |                       |
            v                       |
      ccc stack list / show --------+  (verify resolution, metadata)
            |
            v
      INTERACTION POINT: catalog.yml is the contract between
      the two workflows - the stack workflow produces and
      maintains it, the project workflow consumes it
            |
            v
      ccc copy DEST --stack NAME

  the stack artifact (<stack>.stack.yml) that ccc copy writes is a
  disposable project record (definition + native bindings) - never a
  definition source; native updates never read it
```

## Where the two workflows meet

Exactly one artifact crosses the boundary: **`catalog.yml`**.

- The **stack workflow** (this map) produces and maintains it — today by
  hand; `stack new` / `stack edit` will own that once built
  ([ROADMAP](../ROADMAP.md)).
- The **project workflow** ([workflow](workflow.md), printable with
  `ccc help workflow`) consumes it: `ccc copy --stack NAME` resolves the named
  stack from the catalog
  ([spec C8](../spec.md)).

The `<stack>.stack.yml` artifact that `ccc copy` writes into a composed
project is **not** on this boundary: it is a disposable project record holding
the definition and native answers bindings, never a definition source, and
native updates never read it ([stack protocol](stack-protocol.md)).

## Catalog format (today's authoring interface)

Until `stack new` lands, a stack is created by hand-authoring the catalog:

```yaml
templates:
  python:
    role: base
    source: /path/to/python-project-template   # local path or git URL
    ref: v0.1.0                                # optional; quote shas with leading zeros
    answers:                                   # optional per-template answers
      project_name: example
  agentic:
    role: overlay
    capabilities: [agent-guidance]
    source: /path/to/agentic-project-template
stacks:
  python:
    templates: [python]
  agentic-python:
    templates: [python, agentic]               # ordered; overlay last
```

`ccc stack list` and `ccc stack show NAME` verify the catalog resolves
before any project run consumes it.
