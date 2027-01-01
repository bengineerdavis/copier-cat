# Roadmap

> Seed phase complete. Nothing here is committed forever; phases re-order
> as design answers land. Current priorities live in the backlog store
> (`backlog/tasks/`).
>
> The project currently uses FSL-1.1-MIT, a source-available license that
> converts each version to MIT after two years. Whether to adopt an
> open-source license immediately is a separate roadmap decision, not a
> commitment made by the current licensing choice.

## What is shipped today

The authoritative shipped-versus-planned surface. Documentation links here
rather than inventing its own status claims; inline status belongs only where
a specific command is named.

| Command or capability              | Status                                                                                                                                                                                                                                                                                                |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ccc merge`, `ccc mergers`         | Shipped                                                                                                                                                                                                                                                                                               |
| `ccc adopt`                        | Shipped (single template)                                                                                                                                                                                                                                                                             |
| `ccc copy`                         | Shipped (single-member named stacks); refuses existing destinations and points at adopt ([decision-11](backlog/decisions/decision-11%20-%20Copy-names-new-project-creation-assemble-is-retired-as-a-CLI-verb.md), [CCC-37](backlog/tasks/ccc-37%20-%20Migrate-the-CLI-verb-from-assemble-to-copy.md)) |
| `ccc stack list`, `ccc stack show` | Shipped                                                                                                                                                                                                                                                                                               |
| `ccc upgrade`                      | **Designed, not built**                                                                                                                                                                                                                                                                               |
| `ccc stack new`, `ccc stack edit`  | **Designed, not built**                                                                                                                                                                                                                                                                               |
| Multi-member stack composition     | Shipped ([CCC-25](backlog/completed/ccc-25%20-%20Compose-the-independent-agentic-overlay.md))                                                                                                                                                                                                         |
| Stack specification and protocol   | Draft, unverified — [specification](docs/stack-specification.md), [protocol](docs/stack-protocol.md)                                                                                                                                                                                                  |
| No-lock-in boundary promises       | Requirements under test ([CCC-38](backlog/tasks/ccc-38%20-%20Prove-the-no-lock-in-boundary-on-dummy-projects.md))                                                                                                                                                                                     |
| Idempotent re-runs                 | Principle, not yet enforced by tests ([CCC-35 on the idempotency branch](https://github.com/bengineerdavis/copier-cat/blob/docs/idempotency-immutability-principle/backlog/tasks/ccc-35%20-%20Test-that-repeated-operations-converge.md))                                                             |
| Reset, backup, quarantine, restore | Requirements being specified ([CCC-34 on the idempotency branch](https://github.com/bengineerdavis/copier-cat/blob/docs/idempotency-immutability-principle/backlog/tasks/ccc-34%20-%20Specify-reset-with-restorable-backup-and-quarantine.md))                                                        |
| `ccc contribute`                   | Designed, not built (Phase 3)                                                                                                                                                                                                                                                                         |

## Milestones

### Supply chain security hardening

Milestone record: [m-1](backlog/milestones/m-1%20-%20supply-chain-security-hardening.md).
Adopt and verify industry-standard software supply-chain security practices for
copier-cat and its templates: Trusted Publishing (OIDC), PEP 740 digital
attestations, SLSA build provenance, Sigstore keyless signing, and protected
release workflows.

- [CCC-81](backlog/tasks/ccc-81%20-%20Define-the-software-supply-chain-security-baseline-and-template-architecture.md) — define the security baseline and template architecture (base rules, overlay, or specialization).
- [CCC-82](backlog/tasks/ccc-82%20-%20Harden-copier-cat-s-release-pipeline-with-Trusted-Publishing-attestations-and-provenance.md) — harden copier-cat's own release pipeline.
- [CCC-83](backlog/tasks/ccc-83%20-%20Apply-the-supply-chain-security-baseline-to-project-templates.md) — apply the baseline to project templates and existing templates.

## Phase 0 — Ground and design (complete)

- Read and digest copier#2486, #955, #2005, #1738, and the closed PR #2487.
- Survey prior art: cruft's update story, existing monorepo template
  collections, any copier contribute-back tooling.
- ~~Resolve the spec's open questions that gate C1 (merger registry shape,
  adopt UX, baseline establishment).~~ Resolved 2026-10-15 (spec decision
  record; backlog/decisions/decision-1 and decision-2 (formerly
  docs/adr/0001-0002); grill rounds 1-2 for per-file review and the
  apply flow), with the marked-region evaluation and multi-template
  answers-file coexistence (#1738) still open.
- ~~Choose stack~~ (2026-10-13); ~~seed the harness and adopt the task
  store (backlog-md-py)~~ (2026-10-15).

## Phase 1 — adopt MVP (C1, C5, C6) (current)

- ~~Merger-registry library extracted and generalized from the
  agentic-project-template prototype: per-format mergers (TOML, YAML,
  marked sections) + conflict-marker fallback for unknown formats —
  shipped as a tested library API and a CLI with stable commands, exit
  codes, and JSON output.~~ Done 2026-10-18 (CCC-1; decision-1's
  driver shape, decision-2's empty base).
- ~~Study task: evaluate copier-uv-bleeding's marked-region preservation
  against the merger-registry interface (grill round 2); the interface is
  being built so a marked-region provider is another merger, not a rival.~~
  Done 2026-10-18 (CCC-2; decision-5: another merger provider, not a rival;
  generalizations parked as draft-2).
- ~~`adopt` flow: render → classify per file (add / identical / conflict) →
  apply with review → write answers with a valid baseline.~~ Done
  2026-10-18 (CCC-3; classification is terminal over the registry's
  empty-base result — add / identical / merge / conflict — with the
  fourth class the clean-proposal case; the answers file is the stamp,
  written by cc even on full rejection).
- First cc skill shipped alongside (adopt/update), carrying its teaching
  sections — the graduation principle is exercised from the first release,
  not deferred. Tracked as CCC-30.
- ~~Dogfood: adopt a real template into a real existing personal repo.~~
  Done 2026-10-26: `python-project-template` adopted into cc itself
  (2 adds, 3 TOML merges, .gitignore union; cc's source, tests, docs,
  and store kept). Findings: jinja'd answers-filename expansion fixed
  (bdaf190), and the TOML merger's array-concatenation produced a
  duplicate requirement — recorded as a registry-semantics draft.

## Phase 2 — copy and converse (C8, C5, C6)

- Settle the smallest stack-definition schema, local catalog, and CLI grammar.
  Use `stack` for reusable configuration and `copy` for project creation
  (decision-11, 2026-11-22: `assemble` is retired as the CLI verb).
- Deterministically assemble Python alone and Python plus the language-independent
  agentic overlay: isolated Copier renders, structured TOML and gitignore
  composition, disposable provenance, native answers files, and fast validation.
- Provide concise default, verbose, debug, and JSON output plus an explicit
  guided review path. Unknown commands suggest rather than auto-execute.
- Ship the installable conversational skill over the same CLI. MCP and other
  host adapters follow the CLI contract; they do not own composition.
- Verify independent native updates. Add stack-wide forward-update orchestration
  only after real ordering and attribution evidence.
- Integrate alint structure validation: every project template and metatemplate
  ships expected-structure rules, and ccc validates rendered output against them
  without controlling user content (CCC-73, high priority).
- Later: language-independent overlay deduction, standalone template generation,
  agent-assisted adaptation, and template collections. These are not hidden in
  the first assembly slice.

## Phase 3 — contribute MVP (C2)

- Diff-reuse of copier's update computation.
- Per-chunk attribution for changes to files composed from multiple templates.
- Deterministic classification (template-bug vs project-specific) with an
  explainable report.
- Prepare portable contribution candidates; publish only with separate explicit
  approval through the user's own `gh` auth.

## Phase 4 — monorepo + chooser (C3)

- Monorepo layout with per-template copier roots.
- Align the Collection definition with monorepo stack and template hosting,
  name-based member resolution, and glossary wording
  ([draft-7](backlog/drafts/draft-7%20-%20Align-the-Collection-definition-with-monorepo-stack-and-template-hosting.md)).
- Choosing flow (the chooser: cc-native picker or a delegated flow),
  DRY shared-data mechanism.
- Template-authoring skill (C6): walks an agent or human through building
  a template with house conventions — questions, jinja, answers files,
  stamp tests — teaching copier concepts throughout.
- Migrate the maintainer's existing templates (copier-mise-sandbox,
  python-cli-template, dotfile-topic-copier, agentic-project-template) as
  the first collection.

## Phase 5 — templating templates (C4)

- `new-template` scaffolding with house conventions pre-wired.

## Future considerations

Not committed to a phase; revisit in this order when their dependencies land.

- Receipt retention and progressive thinning in app settings (CCC-65).
- VCS-backed app-state sync with a selectable git or jujutsu backend, plus a
  state index for saving and reverting renders (CCC-66).
- Versioned app-state layout with migrations and one subdirectory per rendered
  entity (CCC-67).
- Preflight checks for the rendering engine and git (CCC-68).
- A plain starter template and git-repository seeding for new subprojects and
  subtemplates (CCC-69).
- Multiple meta-templates in one subtemplate stack; currently capped at one
  (CCC-70, low priority).
- Evaluate whether templates may customize generated output types; fixed
  subproject, subtemplate, and overlay types are the current default (CCC-74,
  low priority).
- Evaluate optional schema extensions for generated output objects; schemas
  are closed for now (CCC-78, low priority).
- Path-pattern schema dispatch for optional valid schema extensions, so files
  matching a structural pattern can validate against a schema without opening
  the core output schemas (CCC-79).
- Specialization overlays that transform a given base and declare base
  dependencies (CCC-71, low priority; deferred until current project templates
  and metatemplates are in use).
- Python runtime type enforcement and Copier typing overlay: scope the
  overlay-versus-base architecture and type_enforced policy (CCC-75), pilot in
  one Python repo, then extract the validated typing profile into an overlay
  Copier template. The default recommendation is a dedicated overlay so base
  repos stay zero-dependency.
- Promoted stacks and explicit release cascades: versioned stack identities
  composed by ccc, reporting upstream member releases and releasing only after
  a reviewed pin edit (CCC-80).
- Attestation export for receipts: reserved, not designed; no attestation
  format, signing, or export command until separately designed
  ([draft-9](backlog/drafts/draft-9%20-%20Design-attestation-export-for-receipts.md)).
- Shareable composition rule sets: define a rule once and apply it across
  stacks (distant roadmap item).
- Undoing a promoted release (unpromotion): no operation; promotion stays
  one-way by convention and undoing is left to the project's own version
  control
  ([draft-8](backlog/drafts/draft-8%20-%20Define-unpromotion-for-promoted-stacks.md)).
