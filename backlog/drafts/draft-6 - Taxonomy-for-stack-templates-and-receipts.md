# Draft 6 — Taxonomy for stack templates and receipts

**Status**: pre-decision review draft — **not** a decision record. Written so
external reviewers can attack the conclusions before they land in
`backlog/decisions/`. On approval this becomes a new decision record (next
free id), a glossary refactor, and task records for the follow-on work.

**How to review**: this document is self-contained; reviewers are expected to
have zero conversation context. Attack the conclusions, not the process.
Terms marked *(approved)* passed the maintainer; everything else is fair game.
When judging the vocabulary, apply the deletion test: if a term were deleted,
what complexity reappears across callers? A term that fails the deletion test
should be cut or merged.

## System summary

A stack composes project templates, in a fixed linear order, into one
subproject. **Promoting** a stack saves it as its own project template — its
own repo, its own version line. Member increments cascade: when a member's
version increments, the stack's version increments and both capture git-tagged
**receipts**. Receipts also exist below the promotion line: any resolution of
any composition — anonymous, cataloged, or inline — can produce an
**unversioned receipt**. Receipts record outcomes only. A rendered standalone
template is the derived product of **export**, regenerable from a receipt,
never authoritative.

### Terms

| Term                                   | Definition                                                                                                                 | Boundary test                                                                                                   |
| -------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| **promote** *(approved)*               | Save a stack definition as its own stampable, versioned template identity                                                  | The act that ends definitionhood; the sole state-changing verb on the persistence axis                          |
| **promoted stack**                     | A stack that has undergone promote; stamps like any single project template                                                | Gloss: a promoted stack is a *composite template* — a project template composed of project templates            |
| **stack definition**                   | A composition that is not promoted: anonymous (point of use), cataloged (app data), or inline (carried in a host template) | Own repo? No → definition                                                                                       |
| **receipt** *(approved)*               | The manifest certifying a resolution — per-member pins, immutable                                                          | "Does the tag certify exactly this member set?"                                                                 |
| **member pin**                         | One receipt entry: canonical name, source, ref-at-release, resolved commit digest, position, options fingerprint           | Digest wins when the ref stops resolving                                                                        |
| **stamping**                           | The act: template → subproject                                                                                             |                                                                                                                 |
| **generating**                         | Running the generator contract: template → template                                                                        | Reserved for contract-bearing acts                                                                              |
| **exporting**                          | Rendering a standalone template without a generator contract (the CCC-13 path)                                             | Product: snapshot template                                                                                      |
| **snapshot template**                  | Export's product; regenerable from a receipt alone                                                                         | Never authoritative; editing it directly forks it into its own template                                         |
| **meta-template** *(approved as kind)* | A template whose declared product is templates; may also stamp subprojects                                                 | Kind, not role: declared product, not exclusive use                                                             |
| **graduate** *(approved)*              | The logged, one-way conversion that creates a meta-template from an existing template                                      | The template's own content becomes the scaffolding it emits; its structural choices become generator parameters |
| **member**                             | One ordered entry in a stack                                                                                               | Everyday word; **slot** is gated until members are name-addressable                                             |

### Rules

1. **Receipts record resolutions; only releases version them.** An
   unversioned receipt is regenerable evidence of a definition's last
   resolution; a versioned receipt is an immutable release record under a
   promoted identity's tag.
1. **Definitions never version.** Member ref movement in a definition is a
   reviewed definition edit (draft-5), not an increment.
1. **Outcomes only.** Precedence rules never ride in a receipt; mutable policy
   inside would make it a second answers file with its own drift problem.
1. **The digest wins.** Pins carry ref-at-release *and* resolved digest;
   rebuild survives member-repo history rewrites and repo deletion.
1. **Cascade is enumerable.** "An increment occurred with no receipt" must be
   a detectable violation state (CI-lintable), not prose.
1. **Provenance outlives artifacts.** An unsaved composition is never
   unprovenanced; the audit trail outlives the artifact.
1. **Defect nouns resolve to member repos.** The stack appears in the route,
   never as a defect's destination.
1. **Promote is logged and one-way.** A template's kind is derivable from
   provenance (the logged promotion event), not from mutable state.
   Unpromotion is deliberately unnamed — an open spec question.

### Rejected alternatives (with reasons)

- **"No repo, no receipt"** — retracted: it bound two independent things
  (whether a receipt exists, whether a receipt claims a release) together.
  Replaced by rule 1.
- **"ephemeral" as the defining term for the unsaved side** — its lifecycle
  reading caused the "versioned ephemeral stack" contradiction; retired to the
  avoid list. The umbrella already existed: *stack definition*.
- **"lift" for the conversion** — collides with Haskell's `lift` exactly for
  the glossary's audience. Also rejected: *derive* (Deriving), *raise* (hides
  the restructuring), *graduate* (no load-bearing collision, but carries
  academic-ceremony connotations that may mislead outside English), *forge*
  (signature forgery). Chosen: **promote** — public, logged, irreversible by
  convention; the name teaches the event semantics.
- **Role-only meta-template** — under a role reading, the same artifact
  stamps *and* generates, so the kind must flip per use; a kind derived from
  provenance cannot flip. Role language survives as the verb table
  (stamping/generating/exporting).
- **Capability reading ("can be used to generate")** — fails the CCC-13
  stress case: generation already exists for every stack before any
  conversion does, so capability would make every template meta.
- **Named slot vocabulary now** — "slot" enters prose the day members become
  name-addressable, not before (CCC-9's slot machinery stays roadmap).
- **Inline composition receipts riding the host's release tag** — retracted
  with "no repo, no receipt": an unversioned receipt of an inline definition
  lives beside its resolution evidence, not in the host's tag.

### Stress cases (resolved; re-attack them)

1. **Duality** — the same promoted stack stamps subprojects *and* can be fed
   through generation. Resolution: the kind does not flip; the verb does
   (stamping vs generating).
1. **Generation-before-promote** — export exists before any graduate
   conversion does. Resolution: that path is *exporting*; its product is a
   snapshot template; no meta-template is created, and the producing stack
   remains a composition.
1. **"Isn't a versioned unsaved stack a receipt?"** — a definition never
   versions (rule 2); an unversioned receipt records its resolution without
   claiming a version (rule 1).

### Relationship to existing decisions

- **CCC-13** (standalone templates from stacks) — recast as the *export*
  path. Its output is a snapshot template, **not** a meta-template; the stack
  that produced it stays a composition. Its constraints (no fabricated Copier
  inheritance, independent member identity, no merged version histories) are
  unchanged; receipts are its evidence primitive.
- **decision-12** (one artifact: definition + application state) — untouched.
  Receipts are resolution/release evidence, not application state; the stamped
  subproject's application state remains the per-project record.
- **decision-14** (composition stamps Copier's native version selection) and
  **draft-5** (predictable version incrementation) — receipts consume their
  outputs as pins.

### Open items (sequenced, not decided here)

- **collection** (roadmap, Phase 4) — a monorepo format for storing project
  templates, stack templates, and stacks and incrementing on them, with
  name-based member resolution (a stack references a collection; ccc fetches
  each member from it by name). Note: the glossary's Collection avoid-list
  says "template monorepo" — the concept is now deliberately monorepo-shaped,
  so the avoid-list wording needs revisiting with the definition.
- Receipts down to stamped subprojects (baseline gains its own receipt) —
  sequenced after stack-level receipts prove out.
- Attestation export (receipts rendered as third-party-verifiable
  attestations) — reserved, not built.
- Unpromotion — the deliberately unnamed reverse of promotion; backlog draft
  only.

## Review charter

Attack before this becomes a decision:

1. **Term depth** — deletion test per term: if you deleted *receipt*,
   *promote*, *promoted stack*, *graduate*, or *snapshot template*, what
   complexity reappears across callers? Merge or cut any term that fails.
1. **The versioning split** (rules 1+2) — find the composition that breaks
   "receipts record resolutions; only releases version them."
1. **The kind boundary** — find the sentence that breaks kind-only
   meta-template given the verb table (stamping/generating/exporting).
1. **Naming collisions** — *receipt* (commerce), *promote* (generic
   elevation), *promoted* (graduation), *stamping* (manufacturing): name any
   domain where these mislead more than they teach.
1. **Unversioned receipt vs application state** — is the catalog-side receipt
   a duplicate of the stamped subproject's application state, or a genuinely
   different artifact? State the difference precisely, or argue for cutting.
1. **Rebuild sufficiency** — are position + options fingerprint + digest
   enough to regenerate a bit-identical export, or is the receipt
   under-specified? Name what's missing if so.
