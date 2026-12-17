import unittest
from unittest.mock import patch

from engine.compiler import ROOT, compile_spec, read


class Channel(unittest.TestCase):
    def test_channel_without_private_assets(self):
        with patch("engine.compiler.context", return_value="TEST_FIXTURE_ONLY"):
            ir = compile_spec(ROOT / "episodes/demo/spec.md")
        self.assertEqual(ir["channel"]["review"], "NOT_RUN")
        patterns = {r["id"]: r for r in ir["channel"]["patterns"]}
        self.assertEqual(
            set(patterns),
            set(
                "hook character structure mechanism conflict camera sound ending".split()
            ),
        )
        self.assertEqual(patterns["hook"]["mute_test_seconds"], 3)
        self.assertEqual(patterns["hook"]["seconds"], [0, 4])
        self.assertEqual(patterns["character"]["min_reactions"], 1)
        self.assertEqual(patterns["structure"]["change_seconds"], [3, 5])
        self.assertEqual(
            patterns["structure"]["bonus"],
            dict(
                max=1,
                position="after_payoff",
                source_status="VERIFIED",
                ledger_match=True,
            ),
        )
        self.assertEqual(patterns["mechanism"]["accent"], "#E9AC43")
        self.assertEqual(patterns["mechanism"]["squint_test_seconds"], 1)
        self.assertEqual(patterns["sound"]["syllables_per_second"], [2.6, 3.2])
        self.assertEqual(patterns["sound"]["bgm_relative_db_target"], -16)
        self.assertEqual(patterns["sound"]["sfx_tolerance_frames_target"], 1)

    def test_documentation_matches_registry(self):
        text = (ROOT / "channel/README.md").read_text()
        for rule in read("channel/patterns.json"):
            for key in ("title", "rule", "acceptance"):
                self.assertIn(rule[key], text)

    def test_design_lock(self):
        from engine.channel_style import policy
        lock = policy()
        self.assertEqual(lock["id"], "HOARA-CHANNEL-SPEC-v0.3-2D-LOCKED")
        self.assertEqual(lock["scope"], "DESIGN_ONLY")
        self.assertEqual(lock["video"]["fps"], [30, 1])
        self.assertEqual(lock["audio"]["samples_per_frame"] * 30, lock["audio"]["rate_hz"])
        self.assertEqual(lock["zoom"]["boundaries"], [0, 6, 14, 20, 24])
        self.assertEqual(set(lock["modes"]), {"A", "B", "C"})
        self.assertEqual(len(lock["shared"]), 10)
        self.assertEqual(len(lock["gates"]), 5)
        self.assertEqual(len(lock["prototype_order"]), 4)
        self.assertTrue(set(lock["shared"]).isdisjoint(lock["episode_specific"]["H01"]))
        self.assertEqual(compile_spec(ROOT / "episodes/demo/spec.md")["channel"]["policy"], lock)
