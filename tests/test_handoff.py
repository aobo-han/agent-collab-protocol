from contextlib import redirect_stderr, redirect_stdout
import io
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from handoff import main
from validate import load_card, validator

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class HandoffTests(unittest.TestCase):
    def run_cli(self, *args):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            return main([str(arg) for arg in args])

    def test_export_and_review_leave_original_and_other_items_intact(self):
        source = EXAMPLES / "agent-loop-retry.yaml"
        with TemporaryDirectory() as tmp:
            export = Path(tmp) / "draft.json"
            reviewed = Path(tmp) / "reviewed.json"
            self.assertEqual(self.run_cli(source, export), 0)
            original = load_card(source)
            self.assertEqual(load_card(export), original)
            args = ["--item", 1, "--status", "challenged", "--reviewer", "demo"]
            self.assertEqual(self.run_cli(export, reviewed, *args), 0)
            card = load_card(reviewed)
            validator.validate(card)
            self.assertEqual(card["items"][0], {
                **original["items"][0], "status": "challenged", "reviewer": "demo"
            })
            self.assertEqual(card["items"][1:], original["items"][1:])
            self.assertEqual(card["status"], original["status"])
            self.assertEqual(self.run_cli(source, reviewed), 2)
            self.assertEqual(load_card(reviewed), card)
            self.assertEqual(load_card(export), original)

    def test_invalid_card_or_blank_reviewer_creates_no_export(self):
        with TemporaryDirectory() as tmp:
            output = Path(tmp) / "result.json"
            self.assertEqual(self.run_cli(EXAMPLES / "invalid/missing-evidence.json", output), 1)
            self.assertEqual(self.run_cli(
                EXAMPLES / "agent-loop-retry.yaml", output,
                "--item", 1, "--reviewer", "  ", "--status", "confirmed"
            ), 1)
            self.assertFalse(output.exists())
