"""Install only the reviewed archive, without overwriting a local context."""

import hashlib, sys, zipfile
from pathlib import Path

archive = Path(sys.argv[1])
target = Path(__file__).resolve().parents[1] / "context"
if (
    hashlib.sha256(archive.read_bytes()).hexdigest()
    != "67a9a41eb146b67fda376dabeaacf61f6584b53ee1b6f766a78dfe58a9504137"
):
    sys.exit("Unknown archive. Review revision and assets before updating pin.")
with zipfile.ZipFile(archive) as z:
    if z.testzip():
        sys.exit("Failed integrity check")
    target.mkdir(exist_ok=False)
    z.extractall(target)
