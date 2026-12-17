# Dogfood: real templates, copy-from-stack, native-update escape hatch

Date: 2026-12-16 (run recreated after a session restart; first attempt 2026-12-01)
Working copy: copier-cat @ `06e9dfd` (CCC-37 `copy` verb + CCC-39 adopt guards landed)
Scratch root: `~/.cache/tmp/opencode/ccc-user-tests/dogfood-20261201-205613/`

## Setup

Real, locally checked-out templates (the user's own, git-backed, both dirty):

- `python-project-template` — HEAD `79f5b9f`, tag `v0.1.0`, dirty (`.lore.md`)
- `agentic-project-template` — HEAD `0703106`, **no tags**, dirty (`.lore.md`, untracked task)

`catalog.yml` in the scratch root; stacks `python` (single member) and
`agentic-python` (`[python, agentic]`).

## Recorded runs

### 1. `ccc copy` with no answers — refused, correctly

```
copier-cat copy demo-project --stack agentic-python --catalog catalog.yml --yes --json
→ exit 2, stage "answers":
  missing required answer(s): project_name, author_name, author_email; supply --answers QUESTION=ANSWER
```

The real templates' questions are stricter than the test fixtures; the
refusal names the missing questions and the remedy. Good behavior.

### 2. `ccc copy` with answers, unpinned refs — validation failure (FINDING 1)

```
copier-cat copy ... --answers project_name=demo-project --answers author_name="Ben Davis" \
  --answers author_email=ben@example.com --yes --json
→ exit 1, stage "validation":
  native update left changes for python:  M .copier-answers.python-project-template.yml
```

Nothing was written to the destination (correct stop-with-evidence semantics).

Root cause (traced with a standalone reproduction using cc's own
`render`/`_validation_source`/`_check_native_update` internals):

1. The template checkout is **dirty**, so Copier renders it through its
   dirty-local path: it clones the local repo into Copier's cache and
   commits the dirty working tree as a **synthetic commit** (`7705d9b`,
   one past real HEAD `79f5b9f`).
2. Copier stamps that synthetic ref into the rendered answers file:
   `_commit: v0.1.0-9-g7705d9b`.
3. cc's `_check_native_update` then runs a **native** `copier update`
   against a fresh clone of the template. The synthetic commit does not
   exist there, so the update either fails to resolve the ref or
   re-renders the answers file with a different `_commit` — either way
   the answers file is no longer byte-stable, and cc's validation
   correctly refuses to ship a project whose documented native-update
   path immediately dirties the tree.

cc's own validation caught a real portability bug in the stamp. The
escape hatch would have been broken for any dirty-template adoption.

### 3. `ccc copy` with pinned refs — success (exit 0)

Pinned the catalog members (`ref: v0.1.0` for python; `ref: "0703106"`
for agentic — quoted, see FINDING 3):

```
copier-cat copy demo-project --stack agentic-python --catalog catalog.yml \
  --answers project_name=demo-project --answers author_name="Ben Davis" \
  --answers author_email=ben@example.com --yes --json
→ exit 0, status "assembled"
  validation includes:
    native Copier update succeeded: python
    native Copier update succeeded: agentic
    generated project tests passed
  native_updates recorded:
    copier update --defaults -a .copier-answers.python-project-template.yml
    copier update --defaults -a .agentic-answers.yml
```

Composed destination contains both templates' content (pyproject/mise/
prek from the base; AGENTS.md/.opencode/agents.toml/backlog from the
overlay), both answers files, and the disposable
`agentic-python.stack.yml`. Destination is intentionally not a git repo
(cc copy does not git-init).

### 4. Native-update escape hatch — PROVEN

```
cd demo-project && git init && git add -A && git commit
rm agentic-python.stack.yml          # delete cc's artifact
git commit the deletion              # copier refuses dirty destinations (expected)
copier update --defaults -a .copier-answers.python-project-template.yml
  → "Keeping template version 0.1.0", exit 0, answers byte-identical
copier update --defaults -a .agentic-answers.yml
  → "Updating to template version 0.0.0.post118.dev0+7244534", exit 0
  → tree: only .agentic-answers.yml modified (_commit 0703106 → 482ca0a);
    zero content drift
```

After deleting cc's stack artifact, plain Copier updates both templates
with no cc involvement — the no-lock-in boundary holds on real templates.

Note: the agentic template has no tags, so its native version string is
`0.0.0.post118.dev0+…`; updating without a pinned ref drifts to template
HEAD (482ca0a — the live repo had moved since the catalog was written).
Native Copier behavior, not a cc defect; worth a doc note.

## Findings

- **FINDING 1 (task filed: CCC-46):** dirty-template renders stamp a
  synthetic cache-clone ref into `_commit:` that native updates cannot
  resolve byte-stably. cc's validation catches it, but the shipped
  project is impossible for dirty templates without pinned refs. Needs
  a stamp normalization fix (record `git describe --tags --always` of
  the real repo, or refuse-and-advise) plus a regression test on a
  dirty template fixture.
- **FINDING 2 (doc note):** agentic template has no tags → odd native
  version strings; update-without-ref drifts to HEAD.
- **FINDING 3 (papercut):** YAML 1.1 parses an unquoted leading-zero
  sha ref (`ref: 0703106`) as an octal int; the catalog error says
  "ref must be a string" without hinting at the quoting fix.

## Fix verification (2026-12-16, CCC-46 landed)

Root cause refined during the fix: the instability came from cc forcing
`vcs_ref="HEAD"` on every unpinned render, bypassing Copier's own version
selection (latest tag, else HEAD) — the only selection whose recorded ref
native updates resolve byte-stably. Empirical matrix established with
controlled fixtures:

| template state | Copier selection | recorded `_commit` | native update |
|---|---|---|---|
| clean, tagged | latest tag | tag name | stable |
| dirty (untracked), tagged | latest tag | tag name | stable |
| clean, no tags | HEAD | real short sha | stable |
| dirty (tracked), no tags | HEAD+dirty | synthetic sha | `Unknown revision` — Copier cannot round-trip its own dirty render |

The fix: unpinned renders use Copier's native selection; a stamp whose
recorded ref does not resolve in the source checkout is refused with the
remedy (commit/stash, tag, or pin a ref); the user is warned when tag
selection skips checkout work. Re-running this log's original unpinned
scenario after the fix:

- `ccc copy --stack python` (tagged, dirty base template): **exit 0**,
  `_commit: v0.1.0`, warning "Copier selected v0.1.0; the checkout also
  has 8 commit(s) after v0.1.0 and uncommitted changes, which this
  project does not include — tag or pin a ref to compose them".
- `ccc copy --stack agentic-python` (agentic template dirty and
  untagged): **exit 2, stage "stamp"**, refusing with the remedy — the
  honest outcome; plain Copier cannot round-trip that checkout either
  (`Unknown revision` in the standalone probe).
