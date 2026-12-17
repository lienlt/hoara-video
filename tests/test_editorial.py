import json
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from engine.editorial import ROOT, run_editorial


class Editorial(unittest.TestCase):
    def test_private_assets_required(self):
        spec = (ROOT / "editorial/episode.json").read_text()
        with patch.object(Path, "read_text", return_value=spec), patch.object(
            Path, "is_file", return_value=False
        ), self.assertRaisesRegex(SystemExit, "BLOCKED_ASSET"):
            run_editorial(SimpleNamespace(shot=None, preview=False))

    def test_composition_contract(self):
        data = json.loads((ROOT / "editorial/episode.json").read_text())
        self.assertEqual(data["frames"], 20 * data["fps"])
        self.assertEqual(len(data["poses"]), 5)
        self.assertEqual(len(data["assets"]), 5)
        self.assertEqual(data["size"], [1080, 1920])
        source = (ROOT / "editorial/index.jsx").read_text()
        for forbidden in ("Math.random", "Date.now", "requestAnimationFrame", "WebGL", "<canvas"):
            self.assertNotIn(forbidden, source)
        for part in ("W02", "W04", "ADual", "Dual2D", "clipPath", "useCurrentFrame"):
            self.assertIn(part, source)

    def test_clean_export_and_eye_assets(self):
        data = json.loads((ROOT / "channel/eye-assets.json").read_text())
        episode = json.loads((ROOT / "editorial/episode.json").read_text())
        self.assertEqual(episode["components"], list(data["assets"]))
        source = (ROOT / data["module"]).read_text()
        for identifier, entry in data["assets"].items():
            self.assertIn(identifier, source)
            self.assertIn('function ' + entry["component"] + '(', source)
        index = (ROOT / "editorial/index.jsx").read_text()
        for token in ("<Brand", "01   /", "02   /", "03   /", "04   /", "step="):
            self.assertNotIn(token, index)
