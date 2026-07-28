#!/usr/bin/env python3
"""Validate every example against the intentspec and classdict schemas.

Beyond JSON Schema, checks the cross-document rules the schema cannot express:
every Requirement.attribute must exist in the spec's class dictionary, the
operator must be one the attribute permits, and every attribute marked
required_for_spec must be either constrained, fixed, or raised as an open
question.

    python3 scripts/validate.py
"""

import json
import pathlib
import sys

from jsonschema import Draft202012Validator

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCHEMA_DIR = ROOT / "schema"
EXAMPLES = ROOT / "examples"

failures = []


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def report(path, message):
    failures.append(f"{path.relative_to(ROOT)}: {message}")


def check_schema(path, doc, schema):
    validator = Draft202012Validator(schema)
    for error in sorted(validator.iter_errors(doc), key=lambda e: e.path):
        location = "/".join(str(p) for p in error.absolute_path) or "<root>"
        report(path, f"{location}: {error.message}")


def check_against_class(path, spec, classdicts):
    class_id = spec.get("class")
    classdict = classdicts.get(class_id)
    if classdict is None:
        report(path, f"no class dictionary found for class {class_id!r}")
        return

    attributes = {a["key"]: a for a in classdict["attributes"]}

    constrained = set()
    for requirement in spec.get("requirements", []):
        key = requirement.get("attribute")
        if key is None:
            continue
        constrained.add(key)
        attribute = attributes.get(key)
        if attribute is None:
            report(path, f"{requirement['id']}: attribute {key!r} is not in {class_id}")
            continue
        operator = requirement.get("operator")
        if operator not in attribute["operators"]:
            report(
                path,
                f"{requirement['id']}: operator {operator!r} not permitted on {key!r} "
                f"(allowed: {', '.join(attribute['operators'])})",
            )

    fixed = set(spec.get("fixed_attributes", {}))
    for key in fixed:
        if key not in attributes:
            report(path, f"fixed_attributes: {key!r} is not in {class_id}")

    questioned = " ".join(q["question"] for q in spec.get("open_questions", []))
    for key, attribute in attributes.items():
        if not attribute["required_for_spec"]:
            continue
        if key in constrained or key in fixed:
            continue
        if f"'{key}'" in questioned or key in questioned:
            continue
        report(
            path,
            f"{key!r} is required_for_spec in {class_id} but is neither constrained, "
            f"fixed, nor raised as an open question",
        )


def main():
    spec_schema = load(SCHEMA_DIR / "intentspec-0.1.schema.json")
    class_schema = load(SCHEMA_DIR / "classdict-0.1.schema.json")

    classdicts = {}
    class_paths = sorted((EXAMPLES / "classes").glob("*.json"))
    for path in class_paths:
        doc = load(path)
        check_schema(path, doc, class_schema)
        classdicts[doc["class"]] = doc

    spec_paths = sorted(EXAMPLES.glob("*.spec.json"))
    for path in spec_paths:
        doc = load(path)
        check_schema(path, doc, spec_schema)
        check_against_class(path, doc, classdicts)

    checked = len(class_paths) + len(spec_paths)
    if failures:
        print(f"FAIL — {len(failures)} problem(s) across {checked} document(s):\n")
        for failure in failures:
            print(f"  {failure}")
        return 1

    print(f"OK — {len(class_paths)} class dictionaries, {len(spec_paths)} specs, all valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
