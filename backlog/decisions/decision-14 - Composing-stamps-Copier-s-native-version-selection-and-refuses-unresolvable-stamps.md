---
id: decision-14
title: Composing stamps Copier's native version selection and refuses unresolvable stamps
date: 2026-12-17 06:30
status: accepted
---

## Context

The 2026-12-16 dogfood run against real templates
([backlog/docs/dogfood-real-templates-2026-12-16.md](../docs/dogfood-real-templates-2026-12-16.md))
found that `ccc copy` on an unpinned, dirty template checkout produced a
project whose advertised native-update path was broken: validation refused
with "native update left changes".

Tracing with controlled fixtures established the full contract. Copier's
ref resolution (`_resolve_ref`) accepts only what
`git cat-file --batch-check=<ref>^{commit}` resolves — refs and shas. The
remediation task (CCC-46) originally prescribed stamping
`git describe --tags --always` output; that proposal was impossible on three
stacked grounds:

1. **Unresolvable string.** Describe output past a tag has the shape
   `v0.1.0-8-g79f5b9f` — a description, not an address. Neither `git
   cat-file` nor a fresh clone can resolve it.
2. **Unresolvable object.** For dirty checkouts Copier commits the uncommitted
   work as a synthetic commit inside its cache clone and stamps that sha. The
   object exists nowhere except that disposable cache (probe:
   `Unknown revision` on the next update, from Copier itself).
3. **Byte-instability.** A native update always rewrites `_commit:` to the
   describe of the version *it* selects — with no ref given, latest tag else
   HEAD. A stamp of a past-tag HEAD sha is therefore rewritten on first
   update. The only byte-stable stamp is one that already equals what the
   update will select.

Copier's own selection (latest tag, else HEAD) is exactly that, and it is
what native `copier copy` does unprompted.

## Decision

Composing (`ccc copy` / the assemble flow) stamps what Copier's native
version selection records — never a ref cc computes itself:

- Unpinned members render with Copier's selection (no `vcs_ref` override).
  For a tagged template that is the latest tag; for an untagged one, HEAD.
- A stamp whose recorded ref does not resolve in the source checkout is
  refused (stage `stamp`) with the remedy named: commit or stash the
  checkout, tag the state, or pin an explicit catalog `ref:`. This is the
  dirty-untagged case, where Copier itself cannot round-trip its own render.
- When the selection skips checkout work (commits after the selected tag,
  uncommitted changes), the run warns naming what was skipped rather than
  silently composing older content.

Known edge, recorded not fixed: a *sha* pin on a *tagged* repo records a
describe-suffix form and is refused by the same guard; the refusal's remedy
wording should say "pin the tag name" for that case (follow-up with CCC-47's
shared-helper work if it surfaces in practice).

Adopt keeps its own rendering semantics for now — the same defect reproduces
there (synthetic stamp, crashing native update, reproduced 2026-12-17) and is
scoped as CCC-47, which will move adopt onto this contract.

## Consequences

- `ccc copy` on unpinned members behaves byte-identically to native
  `copier copy` version selection, strengthening the decision-6 teaching
  surface instead of fighting it.
- Composed projects' escape hatch (delete the stack artifact, run plain
  `copier update`) is byte-stable for every state the flow allows through,
  verified by regression test on a dirty tagged fixture.
- Users composing from template WIP must tag, commit, or pin first — the
  refusal says so. Plain Copier ships broken in that state; cc refuses with
  the remedy instead.
