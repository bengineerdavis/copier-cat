---
id: DOC-14
title: Assembly UX prototype evidence
---

# Assembly UX prototype evidence

A throwaway prototype from the November 2026 design sessions. This page is
the reading path; the code is kept only as evidence on the tag
`evidence/cc-assembly-ux` (`bf924fd`), per
[decision-15](../decisions/decision-15%20-%20Prototype-evidence-lives-on-evidence-tags-and-main-carries-a-summary-doc.md).

## Question and verdict

**Question:** how should project assembly from a named stack feel on the
command line, for a human at a terminal and for an agent calling it, before
any real assembly exists?

**Verdict:** one command contract serves both. Read-only actions never need
approval, machine-readable output never counts as consent, and an approval
covers only the destination it names. Those rules shaped the production
command, now `ccc copy` (`assemble` was renamed by
[decision-11](../decisions/decision-11%20-%20Copy-names-new-project-creation-assemble-is-retired-as-a-CLI-verb.md)).

## Evidence boundary

The prototype was simulated. It never ran Copier, rendered templates,
composed files, or validated a generated project. Destinations and
validation results were faked. Its smoke tests prove the interface shape
only, not that assembly works.

## Behaviours it pinned

The seven smoke tests, as plain rules:

1. Help is read-only: `--help`, `help`, and `assemble --help` exit 0 and
   change nothing.
1. The command catalog (`help --json`) and per-command help
   (`assemble --help --json`) return the same contract, not two copies.
1. `--dry-run` shows the plan for the named destination and writes nothing,
   with no approval needed.
1. `--json` alone is a safe preview: status `preview`, not approved, no
   destination written.
1. `--yes` approves only the displayed new destination.
1. Guided review is real: `--guided` walks validate, resolve, answers,
   compose, and assemble steps that can change the result.
1. A typo fails with exit 2, suggests the nearest command, writes nothing,
   and prints nothing on stdout.

## Help model

`help_contract.py` paired human help text with a JSON schema per command
(`schema_version`, arguments, options). Each option declared its `effect`
(`read-only`, `interactive-review`, `approve-write`), whether it writes,
and for `--json` that it `implies_consent: false`. `--yes` carried the
scope `displayed-new-destination-only`. Exit codes: 0 success or preview,
1 review required, 2 usage error.

Production `ccc copy` has the flags (`--stack`, `--guided`, `--dry-run`,
`--yes`, `--json`); the shared machine-readable discovery contract is not
built yet and belongs to
[CCC-26](../tasks/ccc-26%20-%20Share-human-and-agent-command-discovery.md).
The full schema:
[help_contract.py at bf924fd](https://github.com/bengineerdavis/copier-cat/blob/bf924fd/prototype/cc-assembly-ux/help_contract.py).

## Where it fed in

- [CCC-11](../tasks/ccc-11%20-%20Settle-and-implement-the-deterministic-project-creation-MVP.md):
  the deterministic creation MVP.
- [CCC-14](../tasks/ccc-14%20-%20Ship-conversational-project-creation-through-an-installable-cc-skill.md)
  and [CCC-27](../tasks/ccc-27%20-%20Install-the-optional-conversational-workflow.md):
  the optional conversational skill.
- [CCC-17](../tasks/ccc-17%20-%20Review-the-CLI-against-human-and-agent-workflows.md)
  and [cli-workflow-review.md](cli-workflow-review.md): the CLI review.
- [CCC-24](../tasks/ccc-24%20-%20Assemble-Python-from-a-named-stack.md):
  the production assembly implementation.
- [CCC-26](../tasks/ccc-26%20-%20Share-human-and-agent-command-discovery.md)
  and [machine-readable-help-research.md](machine-readable-help-research.md):
  shared human and agent help.

## See the code

```sh
git fetch origin tag evidence/cc-assembly-ux
git checkout evidence/cc-assembly-ux
uv run pytest prototype/cc-assembly-ux/test_prototype.py -q
```

Or browse
[prototype/cc-assembly-ux at bf924fd](https://github.com/bengineerdavis/copier-cat/tree/bf924fd/prototype/cc-assembly-ux).
The branch README there documents the simulated `init` boundary.
