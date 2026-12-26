"""Validate a JSON or YAML state card against the local draft schema."""

import argparse
from datetime import datetime
import json
from pathlib import Path
import re
import sys

from jsonschema import Draft202012Validator, FormatChecker
import yaml


class CardLoader(yaml.SafeLoader):
    """Keep YAML timestamps as strings, as in JSON."""


CardLoader.add_constructor("tag:yaml.org,2002:timestamp", CardLoader.construct_scalar)
formats = FormatChecker()


@formats.checks("date-time", raises=ValueError)
def date_time(value):
    if not isinstance(value, str):
        return True  # The schema checks the type.
    timestamp = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{1,6})?(?:Z|[+-](?:[01]\d|2[0-3]):[0-5]\d)"
    if not re.fullmatch(timestamp, value):
        return False
    fmt = "%Y-%m-%dT%H:%M:%S" + (".%f" if "." in value else "") + "%z"
    return datetime.strptime(value, fmt).tzinfo is not None


schema = json.loads(Path(__file__).with_name("state-card.schema.json").read_text(encoding="utf-8"))
validator = Draft202012Validator(schema, format_checker=formats)


def load_card(path):
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        return json.loads(text)
    if path.suffix.lower() in (".yaml", ".yml"):
        return yaml.load(text, Loader=CardLoader)
    raise ValueError("Expected a .json, .yaml or .yml file")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        card = load_card(args.file)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(f"{args.file}: {exc}", file=sys.stderr)
        return 2
    errors = list(validator.iter_errors(card))
    for error in errors:
        message = error.message
        if error.validator == "anyOf":
            message = "A confirmed fact requires at least one evidence entry or a reviewer."
        print(f"{args.file}: {error.json_path}: {message}", file=sys.stderr)
    if errors:
        return 1
    print(f"{args.file}: valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
