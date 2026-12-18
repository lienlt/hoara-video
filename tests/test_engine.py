import unittest, tempfile, json, subprocess
from pathlib import Path
from jsonschema import ValidationError
from engine.compiler import compile_spec, ROOT
from engine.pipeline import qa


class Engine(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "spec.json"
        self.spec = json.loads(
            (ROOT / "episodes/demo/spec.md")
            .read_text()
            .split("```json")[1]
            .split("```")[0]
        )

    def compile(self):
        self.path.write_text(json.dumps(self.spec))
        return compile_spec(self.path)

    def test_ir(self):
        ir = self.compile()
        self.assertEqual(ir["shots"][1]["start"], 45)
        self.assertEqual(ir["frames"], 90)

    def test_t12(self):
        self.spec["shots"][0]["asset"] = "missing"
        with self.assertRaisesRegex(ValueError, "BLOCKED_ASSET"):
            self.compile()

    def test_t13(self):
        self.spec["audio"][0]["frame"] = 90
        with self.assertRaisesRegex(ValueError, "outside timeline"):
            self.compile()

    def test_ambiguous(self):
        self.spec["shots"][0]["frames"] = "soon"
        with self.assertRaises(ValidationError):
            self.compile()

    def test_identity(self):
        self.spec["mode"] = "PRODUCTION"
        with self.assertRaises(ValidationError):
            self.compile()

    def test_t14(self):
        path = self.path.with_suffix(".mp4")
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-f",
                "lavfi",
                "-i",
                "color=black:s=64x64:r=12:d=1",
                path,
            ],
            check=True,
        )
        with self.assertRaisesRegex(ValueError, "Black frame"):
            qa(dict(size=[64, 64], frames=12, fps=12, audio=[]), path)
