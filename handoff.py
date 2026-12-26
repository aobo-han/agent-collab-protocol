"""Export a validated handoff, optionally recording one explicit review."""

import argparse
import json
from pathlib import Path
import sys

from jsonschema.exceptions import ValidationError
import yaml

from validate import load_card, validator


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path, help="New .json file, never overwritten")
    parser.add_argument("--item", type=int, help="Item to review (counting from 1)")
    parser.add_argument("--reviewer")
    parser.add_argument("--status", choices=["confirmed", "challenged", "rejected", "stale"])
    args = parser.parse_args(argv)
    review = (args.item, args.reviewer, args.status)
    if any(value is not None for value in review) and None in review:
        parser.error("Review requires --item, --reviewer and --status together")
    if args.output.suffix.lower() != ".json":
        parser.error("Use a new .json output path")
    try:
        card = load_card(args.source)
        validator.validate(card)
        if args.item is not None:
            if not 1 <= args.item <= len(card["items"]):
                parser.error("Item number is outside this card")
            item = card["items"][args.item - 1]
            item.update(status=args.status, reviewer=args.reviewer.strip())
            validator.validate(card)
        encoded = json.dumps(card, ensure_ascii=False, indent=2, allow_nan=False)
        with args.output.open("x", encoding="utf-8") as stream:
            stream.write(encoded + "\n")
    except ValidationError as exc:
        print(f"{exc.json_path}: {exc.message}", file=sys.stderr)
        return 1
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(f"Exported {len(card['items'])} items to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
