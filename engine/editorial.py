"""Standalone 2D channel renderer. The five input files stay private."""
import hashlib
import json
import os
import subprocess
from pathlib import Path

from .compiler import ROOT

from .pipeline import qa


def run_editorial(args):
    base = ROOT / 'editorial'
    spec = json.loads((base / 'episode.json').read_text())
    spec['channel'] = json.loads((ROOT / 'channel/legacy-2d/patterns.json').read_text())
    spec['channel_policy'] = json.loads((ROOT / 'channel/legacy-2d/policy.json').read_text())
    spec['eye_assets'] = json.loads((ROOT / 'channel/eye-assets.json').read_text())
    if args.shot:
        raise SystemExit('Editorial uses a continuous composition. Omit --shot.')
    if args.preview:
        spec['size'] = [n // 2 for n in spec['size']]
    for rel, expected in spec['assets'].items():
        file = base / 'public' / rel
        if not file.is_file() or hashlib.sha256(file.read_bytes()).hexdigest() != expected:
            raise SystemExit('BLOCKED_ASSET ' + rel)
    spec['source'] = hashlib.sha256(b''.join((base / n).read_bytes() for n in
        ['index.jsx', 'eye.jsx', 'package-lock.json', 'render.sh'])).hexdigest()
    if args.dry_run or args.cmd in ['validate', 'inspect-assets']:
        print(json.dumps(spec, ensure_ascii=False, indent=2))
        return
    out = ROOT / 'out/editorial' / ('preview' if args.preview else 'full')
    out.mkdir(parents=True, exist_ok=True)
    video = out / 'video.mp4'
    signature = json.dumps(spec, ensure_ascii=False, indent=2)
    if args.cmd in ['compile', 'render']:
        (out / 'ir.json').write_text(signature)
    if args.cmd == 'render':
        pending = out / 'pending.mp4'
        subprocess.run(['bash', base / 'render.sh', '--scale=0.5' if args.preview else '--scale=1'],
                       env=dict(os.environ, OUTPUT=str(pending)), check=True)
        qa(spec, pending)
        pending.replace(video)
        (out / 'signature').write_text(signature)
    if args.cmd in ['qa', 'export']:
        if not video.exists() or (out / 'signature').read_text() != signature:
            raise SystemExit('Render editorial again before QA or export')
        print(qa(spec, video))
        if args.cmd == 'export':
            (out / 'LIEN-Editorial.mp4').write_bytes(video.read_bytes())
    print(out)
