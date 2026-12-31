#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["jsonschema>=4.23", "referencing>=0.35", "pyyaml>=6"]
# ///
"""Validate copier-cat documents against the schemas in ``schemas/``.

With no arguments, check every schema and every example under
``schemas/examples/<schema>/``: files named ``valid-*`` must pass and files
named ``invalid-*`` must fail. With arguments, validate real files:

    scripts/validate_schemas.py stack-artifact mytool/python-service.stack.yml
    scripts/validate_schemas.py catalog ~/.config/copier-cat/catalog.yml

Exit status is 0 when every check behaves as expected, 1 otherwise.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS = ROOT / "schemas"
EXAMPLES = SCHEMAS / "examples"


def load(path: Path) -> object:
    """Read JSON or YAML. YAML timestamps stay strings, as in JSON."""
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".json":
        return json.loads(text)
    return yaml.load(text, Loader=_StringTimestampLoader)


class _StringTimestampLoader(yaml.SafeLoader):
    """SafeLoader that leaves timestamps as strings instead of datetimes."""


_StringTimestampLoader.yaml_implicit_resolvers = {
    key: [
        (tag, regexp)
        for tag, regexp in resolvers
        if tag != "tag:yaml.org,2002:timestamp"
    ]
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def schemas() -> dict[str, dict]:
    return {
        path.name.removesuffix(".schema.json"): json.loads(
            path.read_text(encoding="utf-8")
        )
        for path in sorted(SCHEMAS.glob("*.schema.json"))
    }


def validator(name: str, all_schemas: dict[str, dict]) -> Draft202012Validator:
    registry = Registry().with_resources(
        (schema["$id"], Resource.from_contents(schema))
        for schema in all_schemas.values()
    )
    return Draft202012Validator(all_schemas[name], registry=registry)


def errors(name: str, document: object, all_schemas: dict[str, dict]) -> list[str]:
    found = validator(name, all_schemas).iter_errors(document)
    return [
        f"{'/'.join(map(str, e.absolute_path)) or '<root>'}: {e.message}" for e in found
    ]


def check_examples(all_schemas: dict[str, dict]) -> bool:
    ok = True
    for name, schema in all_schemas.items():
        Draft202012Validator.check_schema(schema)
        print(f"schema   ok    {name}")
    for path in sorted(EXAMPLES.glob("*/*")):
        name = path.parent.name
        if name not in all_schemas:
            print(f"example  FAIL  {path.relative_to(ROOT)}: no schema named {name!r}")
            ok = False
            continue
        problems = errors(name, load(path), all_schemas)
        expect_valid = path.name.startswith("valid-")
        passed = not problems if expect_valid else bool(problems)
        verdict = "ok   " if passed else "FAIL "
        expected = "valid" if expect_valid else "rejected"
        print(f"example  {verdict} {path.relative_to(ROOT)} (expected {expected})")
        if not passed:
            ok = False
            for problem in problems or ["passed, but was expected to be rejected"]:
                print(f"           - {problem}")
    return ok


def check_files(name: str, paths: list[str], all_schemas: dict[str, dict]) -> bool:
    if name not in all_schemas:
        print(f"unknown schema {name!r}; choose one of: {', '.join(all_schemas)}")
        return False
    ok = True
    for raw in paths:
        problems = errors(name, load(Path(raw)), all_schemas)
        print(f"{'ok  ' if not problems else 'FAIL'}  {raw}")
        for problem in problems:
            print(f"        - {problem}")
        ok = ok and not problems
    return ok


def main(argv: list[str]) -> int:
    all_schemas = schemas()
    if not argv:
        return 0 if check_examples(all_schemas) else 1
    if len(argv) < 2:
        print(__doc__)
        return 1
    return 0 if check_files(argv[0], argv[1:], all_schemas) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
