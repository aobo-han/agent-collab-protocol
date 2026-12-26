import json
from pathlib import Path
import re
import unittest

import yaml

from validate import CardLoader, load_card, validator


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def block(path, language):
    text = path.read_text(encoding="utf-8")
    return re.search(r"^```" + language + r"\n(.*?)^```$", text, re.M | re.S)[1]


class CardTests(unittest.TestCase):
    def test_documented_cards_match_the_schema(self):
        validator.check_schema(validator.schema)
        protocol = ROOT / "protocol.md"
        card = json.loads(block(protocol, "json"))
        self.assertEqual(card, yaml.load(block(protocol, "yaml"), Loader=CardLoader))
        validator.validate(card)
        validator.validate(yaml.load(block(EXAMPLES / "state-card.md", "yaml"), Loader=CardLoader))

    def test_yaml_handoff_and_json_review_examples(self):
        for name in ("agent-loop-retry.yaml", "confirmed.json"):
            validator.validate(load_card(EXAMPLES / name))

    def test_confirmed_fact_cannot_use_blank_sources_or_reviewer(self):
        card = load_card(EXAMPLES / "invalid/missing-evidence.json")
        self.assertFalse(validator.is_valid(card))
        for fields in ({"reviewer": "  "}, {"evidence": [""]}, {"evidence": "single string"}):
            self.assertFalse(validator.is_valid({**card, "items": [{**card["items"][0], **fields}]}))

    def test_status_is_explicit_and_stale_is_not_a_type(self):
        card = load_card(EXAMPLES / "confirmed.json")
        for fields in ({}, {"status": "pending"}, {"type": "stale", "status": "proposed"}):
            item = {"type": "risk", "text": "A risk.", **fields}
            self.assertFalse(validator.is_valid({**card, "items": [item]}))

    def test_session_cannot_override_summary(self):
        card = load_card(EXAMPLES / "agent-loop-retry.yaml")
        self.assertFalse(validator.is_valid({**card, "session": {"summary": "other"}}))

    def test_timestamp_requires_a_valid_date_and_offset(self):
        card = load_card(EXAMPLES / "agent-loop-retry.yaml")
        validator.validate({**card, "created_at": "2026-01-01T00:00:00.1+08:00"})
        for value in ("2026-02-30T09:15:00Z", "2026-01-01T00:00:00"):
            self.assertFalse(validator.is_valid({**card, "created_at": value}))
