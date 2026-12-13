import json
import unittest
from pathlib import Path
from datetime import datetime, timezone
from intune_evidence_cli.transform import normalize_managed_device


class ExampleTest(unittest.TestCase):
    def test_output_excerpt(self):
        root = Path(__file__).resolve().parents[1]
        example = json.loads((root / "examples/device.json").read_text())
        doc = (root / "README.md").read_text(encoding="utf-8")
        expected = json.loads(doc.split("## Quickstart", 1)[1].split("```json", 1)[1].split("```", 1)[0])
        actual = normalize_managed_device(example, now=datetime(2026, 3, 15, 10, tzinfo=timezone.utc))
        self.assertEqual({key: actual[key] for key in expected}, expected)
