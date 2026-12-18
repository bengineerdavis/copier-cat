---
type: history
tags:
- history
- provenance
id: DOC-11
title: Seed and implementation-session handoff archive
---

# Seed and implementation-session handoff archive

This document preserves the original root `HANDOFF.md` as historical evidence.
It is not an active instruction source. Some paths, version claims, task states,
and suggested next actions below describe the repository at earlier dates.

Current work lives in native Backlog tasks. DOC-9 defines the deterministic
assembly MVP. CCC-30 owns the remaining adopt/update teaching skill from the
original roadmap. PRINCIPLES.md, spec.md, GLOSSARY.md, and ROADMAP.md retain
their established roles.

## Original handoff text

# HANDOFF — copier-cat seed (2026-10-12)

Handoff for the next agent/human session. Read top to bottom.

## Read order

1. This file.
2. `PRINCIPLES.md` — the constitution: intent, principles, constraints,
   the amendment rule. Conflicts with it escalate; it is never edited as
   a side effect of other work.
3. `spec.md` — requirements only: capabilities, MUSTs, and open gates
   as store pointers. Decisions, session residue, and evidence
   accumulating there are a bug.
4. `GLOSSARY.md` — cc's canonical domain language; avoid-words there are
   active rulings, not style notes.
5. `backlog/` — the working memory: tasks carry requirements as
   acceptance criteria, drafts carry open questions (safe default +
   owner in the body), `backlog/decisions/` and `backlog/docs/` carry
   decisions and evidence.
6. `ROADMAP.md` — phases.
7. Grounding: [copier#2486](https://github.com/copier-org/copier/issues/2486)
   (`copier adopt` feature request — the core gap cc addresses), plus the
   related issues it cites: #955 (rebase existing project), #2005 (conflict
   markers on copy), #1738 (merge across templates). PR #2487 was an
   implementation attempt that was closed; worth reading before designing.

## Current implementation entry point

Start with **CCC-24**, the first usable Python-assembly vertical slice. The
approved requirements are in DOC-9 (`backlog/docs/cc-assembly-mvp-spec.md`),
and the native implementation queue is in `backlog/tasks/`. DOC-10
(`backlog/docs/assembly-original-implementation-tickets.md`) preserves the
original ticket text and native-task mapping as audit evidence. CCC-29 is an
independent distribution-design task outside the assembly MVP.

The synthetic assembly UX evidence is preserved at commit `bf924fd` on
[`prototype/cc-assembly-ux`](https://github.com/bengineerdavis/copier-cat/tree/bf924fd/prototype/cc-assembly-ux) (branch since retired to tag `evidence/cc-assembly-ux`; see [DOC-14](prototype-cc-assembly-ux.md)).
Its README explains how to run its simulated interface and read-only smoke
checks. It does not invoke Copier or validate a generated project; production
behavior remains unimplemented. The older HTML/JS prototype remains on
`prototype/cc-composition-cli`.

The Copier composition experiments are preserved at commit `5d0d5ad` on
[`prototype/cc-composition-evidence`](https://github.com/bengineerdavis/copier-cat/tree/prototype/cc-composition-evidence/prototype/cc-composition-evidence).
Their README records the nine measured findings: whole-mapping `--data`
replacement, structured-data composition, native-render extraction boundaries,
and visible `.rej` failure handling. These are experimental fixtures, not
production assembly behavior.

## What exists here

Seeded (2026-10-15/16, store workflow 2026-10-17): PRINCIPLES.md
(constitution), thin requirements spec, glossary, the backlog store
(decisions 1-5, drafts 1-2, decision log, prior-art doc; tasks CCC-1..3
completed and archived under `backlog/completed/`), the harness (mise,
prek.toml, uv, roborev reviewing every commit).

Implemented (2026-10-18, tasks CCC-1..3): the merger registry library
(`src/copier_cat/merge/`), the adopt flow library
(`src/copier_cat/adopt.py`), and the `copier-cat` CLI (`merge`,
`mergers`, `adopt`). CCC-4 (2026-10-24) added copier-equivalent help
texts with an enforcement test and the README CLI reference; the C6
enforcement mechanism is decision-6.

Dogfooded (2026-10-26): cc is now derived from
`python-project-template` (the modern Python CLI base), stamped at
`.copier-answers.copier-cat.yml`; update with
`copier update -a .copier-answers.copier-cat.yml`. An earlier mistaken
adopt of copier-template-copier-template was reset away unpushed. 83
tests, prek all-files clean. Phase 1's remainder is the first cc skill
(adopt/update, C6).

## Session 2026-10-26 — python-project-template dogfood adopt

Adopted `python-project-template` into cc itself: 2 adds
(`.github/workflows/test.yml`, `CHANGELOG.md`), 3 TOML merges
(mise.toml, prek.toml, pyproject.toml), `.gitignore` unioned. Kept cc's
AGENTS.md, LICENSE, README.md, and all source/test files
(src/copier_cat/__init__.py, src/copier_cat/cli.py, tests/test_cli.py)
— the template contributes harness and conventions, not product code.
Cleaned the TOML merges (duplicate typer constraint; remote
ruff-pre-commit block dropped to keep the local uv-run hooks as the
single ruff source). The template's stricter lint/type config caught a
real bug: `typer.edit` does not exist in Typer 0.27, so the interactive
edit path now uses `click.edit` with an explicit click dependency.

Update path: `copier update -a .copier-answers.copier-cat.yml`
(the answers filename is namespaced per the template's
`_answers_file` convention; always pass `-a`).

## The relationship to agentic-project-template

`~/code/projects/personal/templates/agentic-project-template` (GitHub:
bengineerdavis/agentic-project-template) is the **prototype** of cc's
hardest concepts:

- Its CLI (`src/agentic_project_template/`) already implements an
  adopt-shaped flow: render to temp, apply clean paths with a
  marker-guarded overwrite rule, and **deterministic shared-file merges**
  (TOML deep-merge base-wins, prek repo-signature dedupe, gitignore append,
  marked markdown section). That merge engine is the seed of cc's
  structure-aware merge registry.
- Its spec (Behavior: Composition; ARCHITECTURE.md merge table) documents
  the "two answers files" pattern — one answer to the multi-template
  problem (#1738) for a two-layer case. cc generalizes to N templates.
- cc treats it as a regular copier template (2026-10-13 session): it will
  join cc's Phase 3 collection like any other template. Its CLI stays the
  prototype cc's C1 engine ports from; no absorb/consume mechanics for
  now.
- cc is seeded at `~/code/projects/personal/templates/copier-cat` (the
  template family moved under `templates/` on 2026-10-13).

## Session 2026-10-15 — grill round 1 + roborev

Grill-with-docs round 1 resolved the C1 shape (git-merge-driver-shaped
merger registry — ADR 0001; per-file review; empty-tree adopt-time merge
base with the answers file as the recorded update baseline — ADR 0002,
its text corrected after roborev caught the conflation), the C3 approach
(chooser as the chosen flow — see the superseded meta-template wording),
shared data via copier's sanctioned primitives, and harness seeding
(now; task-store evaluation for backlog-md-py: parity is **partial** —
CLI/MCP/file-format parity is documented and tested against upstream
backlog.md 1.50.1, upstream is now 1.53.0 and the Python port lags only
recent upstream conveniences (cycle-rejection in dependency graphs,
`task list --watch`, list pagination; gaps documented in that repo's
`docs/upstream-feature-parity.md`); caveats are single maintainer
(rmusser01) and a GPL-3.0 tool licence. Adoption therefore stays the
task-store decision's call, re-checking the parity doc before relying on
upstream features). Recorded as GLOSSARY.md, docs/adr/0001-0002, and the
spec decision record rows. roborev is wired in (.roborev.toml, hooks,
agent opencode); its first reviews produced the two Low findings that
closed the chooser wording and this read-order wiring.

## Session 2026-10-15 — grill round 2

All six frontier questions resolved with recommended answers:

- **Apply flow**: accepted merges land in the working tree; the accept
  is the consent moment, committing stays the user's act (spec decision
  record).
- **Answers-file naming**: copier-native per-template pattern (decision
  record) — plain `.copier-answers.yml` first, `.copier-answers.<template>.yml`
  as more coexist.
- **Adopt MVP scope**: single-template runs; #1738 N-coexistence stays a
  flow-level open question on shared primitives.
- **Marked regions**: registry interface built provider-open; evaluation
  of copier-uv-bleeding's mechanism is a Phase 1 study task, not a blind
  pick (ROADMAP Phase 1).
- **Task store**: backlog-md-py adopted (partial parity accepted with
  eyes open — see the round-1 session entry's verdict).
- **Harness shape**: full house harness (mise + prek + uv + backlog) from
  apt — next action after this session.

GLOSSARY gained per-file review and marked region (avoid-words:
preserve markers / template-preserve). The frontier now points at C2
(classification, state, trust) once the engine exists.

## Session 2026-10-15 — grill round 3 (C2)

All seven C2 frontier questions resolved; two answers carried author
nuance worth preserving:

- **Diff sourcing**: reuse copier's own update computation (library
  import, one source of truth — inherits #2376 rather than drifting).
- **Ownership**: render-derived + cc config overrides, and the boundary
  is a rule, not a taste: cc computes classification from artifacts
  copier and the template already produce; nothing is pushed onto
  either. A mechanism that would require template cooperation is a
  scope error (author wording: "out of the scope of copier and a given
  template, anyway").
- **Render→source mapping**: reconstruct by re-rendering with recorded
  answers. Author's conditional on record: if reconstruction proves
  expensive, cc owns the render-map cache — a template-maintained map
  file is never the fallback shape.
- Per-file changesets, cc-local state dir keyed by (project, template),
  two-command prepare/publish with the user's own `gh` auth, and a
  template-root offset in the ownership map (subpath PRs deferred to
  Phase 3).

C2's design questions in the spec are struck with these resolutions;
round 4's frontier is C3's choosing flow and shared data, plus the
C4/C6/C7 ground.

## Session 2026-10-15 — harness seeded

Phase 0's last item landed. The harness follows the apt house pattern,
with one deliberate deviation the author specified: **prek's config is
`prek.toml`** (prek 0.5.5 defaults to TOML), not the legacy
`.pre-commit-config.yaml`. Stack: uv + Python 3.12, ruff + pyrefly via
uv-run local prek hooks (tool pins live in pyproject.toml only), tombi
for TOML lint, copier >=9.8 locked at 9.19.1 in uv.lock as a real
dependency (C2's diff-sourcing decision exercised by the smoke test). Task store: backlog-md-py,
`backlog-py init --defaults --task-prefix cc`; seed tasks CCC-1 (merger
registry extraction), CCC-2 (marked-region study), CCC-3 (adopt CLI MVP).
AGENTS.md's "nothing is implemented" routing rule is retired. Phase 1
starts at CCC-1.

## Session 2026-10-17 — backlog workflow switch

The author judged spec.md a scratch pad — a live decision ledger wearing
a spec's clothes — and chose the full Backlog.md workflow with a thin
requirements-only spec (advisory precedent: Backlog.md's own
distributed-requirements model). The switch:

- Store homes opened via the CLI: decision log archive, prior-art doc,
  decisions 1-2 (from docs/adr/, now retired), draft-1 (#1738, safe
  default + owner in the body).
- spec.md reduced to requirements: capabilities, MUSTs distilled from
  the decisions they derive from, gates as store pointers.
- Routing rewired: AGENTS.md routes the store as the working memory and
  carries the store-CLI discipline (lifecycle via backlog-py, prose in
  files); roborev's guidelines now enforce requirements-only spec.md —
  the guard against the ledger regrowing.

Where decisions go from here: `backlog-py decision create` for durable
choices, the log's table for one-line entries, drafts for open
questions. Requirements gravity: task acceptance criteria gain weight
as CCC-1..3 flesh out.

## Session 2026-10-18 — CCC-3 implemented (adopt CLI flow MVP)

The adopt flow landed as a library (`src/copier_cat/adopt.py`) plus the
`copier-cat adopt` CLI, probed against copier 9.18's source first:

- **Render at HEAD through copier itself**: `run_copy(vcs_ref="HEAD",
  skip_tasks=True)` into a caller-owned temp dir; the worker supplies the
  questions, adopted answers, per-template answers filename, and current
  commit (plain-directory templates record `_src_path` only). The answers
  filter replicates the worker's `_answers_to_remember` — underscore-private
  API is not a dependency cc takes. Fixture lesson: `_copier_conf` carries
  template config, not question answers.
- **Classification is terminal over the registry's empty-base result**:
  add (absent/empty), identical (merged == project), conflict (markers
  carried for review), merge (clean proposal). No merge logic outside the
  registry (DOD). The answers file is the stamp — excluded from plans,
  written by cc even on full rejection.
- **Consent**: interactive y/n/e per file (edit replaces the proposal);
  `--json` refuses to apply anything without `--accept-all`/`--reject-all`
  (agent mode has no prompt), leaving the project untouched on refusal.
  Exit 1 whenever conflicts were presented, resolved or not; 2 on error.

15 new tests over real git-backed template fixtures (74 total); mise
lint/test clean. Committed as library then CLI (1098cab, 3008d19).
Phase 1 remainder: the first cc skill (adopt/update teaching sections —
the graduation principle exercised from the first release) and the
dogfood adopt of a real template into a real personal repo.

## Session 2026-10-18 — CCC-2 studied and closed (marked-region verdict)

CCC-2 ran as an evidence study, not a blind pick. copier-uv-bleeding's
mechanism was read at source (PR #329 at `9a80874`, v0.41.2:
skip-if-exists + `_tasks` regeneration with by-name
`template-preserve:<name>:start/:end` splicing) and evaluated against
the registry interface; evidence and pinned links live in
backlog/docs/prior-art.md, findings in the task's notes. Verdict
(**decision-5**): another merger provider, not a rival architecture —
decision-1 holds. Two generalizations gate any future port (named
markers; explicit region-body orientation — uv-bleeding's regions are
user-owned, cc's are template-owned), parked as **draft-2** with a safe
default. Upstream: copier#2762 (`{% ignore %}` tag, preview-leaning) owns
update-time region preservation — cc tracks it and stays adopt-time.
The spec's C1 marked-region gate closed in the same commit as the
decision. CCC-2/CCC-3 acceptance criteria were fleshed out first (store
requirements gravity); next: CCC-3 (adopt flow MVP).

## Session 2026-10-18 — CCC-1 implemented (merger registry)

CCC-1 fleshed out (9 acceptance criteria, store-first) then implemented:
the merger registry library at `src/copier_cat/merge/` and the
`copier-cat` CLI (`merge`, `mergers`) with stable exit codes and JSON
output. 59 tests; lint and pyrefly clean. Shaped by:

- decision-1: every merger is a git merge driver (base/ours/theirs →
  merged text + conflicted flag + warnings); the fallback is plain
  `git merge-file`.
- decision-2: the registry never invents a base — adopt passes the
  empty tree; fast paths: empty project file takes the render, empty
  render leaves project content standing.
- spec C1 (no cc residue): the marked-section merger's marker pair is a
  constructor parameter and it ships UNREGISTERED — no default markers;
  flows compose one for templates that use them (the provider-open
  interface CCC-2 evaluates).

Ported from the prototype: TOML/YAML deep-merge (project wins, template
fills gaps, named lists by name, plain lists union). Deliberately not
ported: prek repo-signature dedupe, gitignore append, JSON merge —
CCC-1's scope line governs; noted in the task for when adopt meets real
configs. Prototype re-serialization limitation carried (comments and
formatting do not survive a merge; deterministic, not byte-preserving)
— documented in the merger docstrings.

Design notes for the next session: git's xdiff adjacency means
adjacent-line changes conflict — the fallback's clean-merge tests
separate edits by unchanged lines. The marked-section merger keeps
project regions the render dropped (with a warning) and splices regions
byte-for-byte; non-region divergence always conflicts rather than
resolving silently. Registry fast paths fire only on the empty base —
a non-empty base with an emptied side reaches the fallback as a
modify/delete-style conflict. roborev findings were fixed forward
(fast-path gating, merge-file failure detection, CLI exit-code/output
holes). Next: CCC-3 (adopt flow MVP) renders → classifies → reviews per
file → writes the answers file.

## Session 2026-10-19 — catch-up: no merged changes; the roborev gap closed

Nothing to catch up on in the repo itself: origin/main sits at fffa7b8
with local main ahead 16 / behind 0 — the CCC-1..3 work is all unpushed,
and nothing merged remotely. Upstream grounding unchanged (checked via
gh): copier#2486 (adopt), #2376 (git-merge update rewrite), and #2762
(ignore tag) are all still open.

Siblings moved: agentic-project-template's board is through apt-18
(isolation design+wiring done; apt-22 per-tool fragments queued;
fragments/mise work still uncommitted in its tree);
copier-template-copier-template recorded declined upstream
contributions and advanced its self-update baseline;
copier-mise-sandbox has uncommitted template work. The cc↔apt
relationship is unchanged — apt's own handoff still names this CLI as
the prototype of cc's adopt.

The roborev review gap (jobs 82-85 dying at startup; job 93 running
2h33m then canceled) was root-caused: the agent had been invoking an
opencode V1 binary against the user's now-V2 config, and a transient
mise 404 (anomalyco/opencode@2.0.32) compounded it — both healed on
this machine; opencode v2.0.32 answers today, and the daemon healed on
the roborev 0.72 upgrade (2026-10-19) — it has run without restarts or
churn since. The five commits the gap left unreviewed — 1098cab,
3008d19, 1efb781, 051e783, 0118588 — all have completed verdicts now:
job 97 reviewed the e44483f..3008d19 range (covering 1098cab and
3008d19), job 98 covered 1efb781, job 99 covered 051e783, and job 100
covered 0118588 (verdicts F, P, P, F in that order). The 0-1s failed
jobs 82-85 are stale rows, not findings; every failed job predates the
0.72 heal.

## Session 2026-10-13 — open questions resolved

All four spec open questions resolved (see spec decision record):

- Stack: **Python, uv-managed**. Phase 0's stack decision has landed; the
  "no scaffolding before stack decision" rule in AGENTS.md is satisfied —
  harness seeding may begin.
- cc ↔ apt: revised mid-session — **agentic-project-template is just a
  regular copier template for now**, not an engine owner or special
  consumer. Its CLI remains the prototype cc's C1 engine ports from
  (APT-16 settled this way).
- Binary: **copier-cat**. Upstream: **prototype in cc, donatable**.
- New hard constraint recorded: **cc operates on regular copier
  templates as their own units** — cc-native structure is always
  additive, never a prerequisite for a template to work with cc.
  This came from the session's cc↔apt resolution: apt is just a
  regular template, and that generalized.

## Session 2026-10-13 — prior-art research landed

Findings recorded as the spec's new **References** section (not
decisions). Headlines:

- **cruft** is the closest analogue; its complaint history (all-or-nothing
  apply, `.rej` UX, blind re-prompt adoption, `git apply -3` blob
  dependency) is cc's requirements list for adopt/update UX.
- **copier#2376** proposes a `git merge`-based update rewrite — C1's
  design must be merge-shaped to stay donatable; conflict markers-only
  would fight the direction of travel.
- **C2's gap is real and unclaimed**: zero contribute-back tooling
  exists anywhere found. copier's update already computes the
  user-modifications diff internally; that's the seed.
- **C3 correction recorded**: copier DOES have `!include` and
  `_external_data`; the missing pieces are cross-repo sharing,
  conditional includes (#1076), inheritance (#934). No chooser/
  meta-picker exists anywhere — multiple-template repos in the wild
  all paper over it with custom wrapper CLIs.
- **Upstream risk noted**: copier#2487 (adopt PR) was closed unmerged
  with no stated reason; revivals got silence. Donatability requires
  small, deference-shaped changes.

## Changes since seed (2026-10-13)

- **C7 added** (learnings routing — the virtuous knowledge cycle): harvest
  learnings from project surfaces and route them to where they will be
  acted on; recurring learnings promote into generated skills. Real
  motivating instances: the naming-skill watchlist handoff, handoff docs,
  and agentic-project-template's shrink-loop retro.
- **C1 gained close prior art**: copier-uv-bleeding implements the
  alternative architecture (skip-if-exists + migration script regenerating
  mixed files while preserving `template-preserve:<name>:start/:end`
  marked regions byte-for-byte). Evaluate against the merger registry
  before designing.
- **C6 gained a references design question**: skills must cite the real
  foundational catalog (monorepo templates, agentic-project-template,
  mise, dotagents, base project templates), not generic advice.
- **The sibling fork is now a concrete monorepo candidate**:
  copier-template-copier-template (bengineerdavis's fork of cbrown1234's)
  was customized — go-task replaced by mise everywhere (repo + generated
  template + CI + renovate), licensing expanded to 16 SPDX options
  including BlueOak-1.0.0 and the FSL Fair Source pair. Its own
  HANDOFF.md documents divergence and the upstream-sync question.
- agentic-project-template tracks the cc relationship as backlog task
  APT-16 (absorb / consume / coexist — spec open question).

## First-session suggestions (in rough order)

1. ~~Read spec.md open questions; confirm or challenge them — the spec is
   a draft and the session should push back, not obey.~~ (2026-10-13, and
   grill rounds 1-3 pushed back several times.)
2. ~~Research prior art before designing: `cruft` (update story for
   cookiecutter), copier's own discussions on contribute-back workflows,
   monorepo template collections (how others host N templates in one repo).
   Record findings as spec references, not as decisions.~~ (2026-10-13,
   recorded as the spec's References section.)
3. ~~Prototype `adopt` first (Roadmap Phase 1, current): it is the most
   grounded feature — port the apt merge engine behind the merger
   registry (task CCC-1, then CCC-3), dogfood by adopting a real template
   into a real personal repo.~~ (2026-10-18, tasks CCC-1..3 done: the
   merger registry, the adopt flow, and the `copier-cat` CLI shipped;
   the marked-region study closed as decision-5.)
4. Finish Phase 1's remainder: ship the first cc skill (adopt/update,
   carrying its teaching sections — the graduation principle exercised
   from the first release) and dogfood by adopting a real template
   into a real existing personal repo.
5. Keep commits per commit-hygiene; keep the ambiguity discipline
   (open questions with safe defaults and owners, never guesses), and
   treat PRINCIPLES.md as the constitution its amendment rule says it is.

## Environment notes

- Fresh clone bootstrap: `mise run install` (tools, venv, prek hooks);
  then `roborev init --agent opencode` (git hooks are per-clone state —
  `.roborev.toml` is committed, `.git/hooks/*` is not). Continuing in
  an existing clone needs neither.
- `uv` is the Python toolchain on this machine (mise-managed); `copier`
  9.18.2 is pinned user-wide via pipx.
- GitHub CLI (`gh`) is authenticated as bengineerdavis.
- Backlog/backlog-md-py is the task-store convention in the sibling
  projects; **backlog-md-py is adopted here too** (grill round 2,
  2026-10-15 — partial parity accepted with the verdict recorded),
  seeding the harness/backlog store is done. Tasks CCC-1..3 are
  completed and archived; Phase 1's remainder is the first cc skill
  and the dogfood adopt.
