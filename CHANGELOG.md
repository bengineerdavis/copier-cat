# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.0.0/); versioning follows
[SemVer](https://semver.org).

## [Unreleased]

### Changed

- The workflow maps moved under the help surface and render with typer
  colors: `ccc help workflow` (project lifecycle) and `ccc stack workflow`
  (stack lifecycle, listed in the stack command's help). Headers are bold
  cyan, the workflow boundary bold yellow, the escape hatch bold green,
  shipped stages green, designed-not-built stages magenta — and click
  strips ANSI when output is piped. The maps remain single-source in the
  package with docs embeds pinned by sync tests.
- `ccc` is now a real console script alongside `copier-cat` (`pyproject.toml`
  `[project.scripts]`), making the documented built-in alias installable:
  `uv tool install --editable <repo>` exposes both entrypoints in
  `~/.local/bin`, and `mise run ccc-sync` (global mise task) refreshes the
  install from the working copy in any directory.
- The CLI verb for new-project creation is `ccc copy`; `assemble` is retired
  as a CLI verb ([decision-11](backlog/decisions/decision-11%20-%20Copy-names-new-project-creation-assemble-is-retired-as-a-CLI-verb.md),
  [CCC-37](backlog/tasks/ccc-37%20-%20Migrate-the-CLI-verb-from-assemble-to-copy.md)).
  Behavior is unchanged apart from the rename: `copy` refuses an existing
  destination and points at `ccc adopt`, and "assembly" survives as the
  internal composition-stage capability name (spec C8).
- Assembly writes one `<stack name>.stack.yml` containing the stack definition
  and its application state, rather than `.copier-cat-stack.yml` and a separate
  stamp record. Copier's native per-template answers files remain separate.
  The assembly JSON result names this artifact in `stack_artifact` rather than
  `provenance`.

### Fixed

- Adopt preserves Copier's rendered answers file byte-for-byte, including
  template-specific formatting. Sequential native updates no longer leave a
  formatting-only change that makes Copier refuse the next dirty project.
- Stack names and template IDs are validated before preview paths are built,
  so catalog input cannot write outside the isolated preview or destination.
  A template contribution that uses the reserved stack-artifact path is
  rejected rather than overwritten.
- Plain-directory templates can be assembled without Git. They have no commit
  baseline for a versioned Copier update, which validation reports explicitly.
  Dirty no-ref Git templates retain their working-tree render; validation uses
  a clean committed copy without modifying the source template.
- Trusted templates pass their `unsafe` setting to native-update validation,
  and their emitted update commands include `--trust`.
- Shared TOML same-key conflicts require a declared precedence rule or review.
  Empty TOML documents are accepted as valid contributions.

### Verified

- Lifecycle scenarios apply a base stack, extend it through reviewed
  single-template adoption, delete the stack artifact, and upgrade both
  templates to real tagged versions through plain Copier. Project-owned files
  survive and repeated unchanged updates leave Git clean.

## [0.1.0] - bootstrap

### Added

- Initial project scaffold, stamped from `python-project-template` (base)
  and `agentic-project-template` (agentic layer).
