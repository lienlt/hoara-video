import csv
import unittest
from collections import Counter
from math import cos, pi

from components.cutaway import state
from engine.compiler import ROOT, compile_spec, read


class Intelligence(unittest.TestCase):
    def test_catalog(self):
        bank = ROOT / 'channel/intelligence'
        rows = (bank / 'G02.txt').read_text().splitlines()
        self.assertEqual(len(rows), 60)
        for i in range(12):
            self.assertTrue(rows[5*i].startswith(f'Q{i+1:02} '))
            for domain in rows[5*i+1:5*i+5]:
                self.assertEqual(len(domain.split('|')), 7)
        with (bank / 'G04.csv').open() as f:
            audit = list(csv.DictReader(f))
        tech = (bank / 'G03.txt').read_text().splitlines()
        self.assertEqual(len(tech), 96)
        self.assertEqual(len(audit), 96)
        for i, row in enumerate(audit):
            self.assertEqual(row['id'], f'K{i+1:03}')
            self.assertEqual(tech[i], row['input_evidence'] + ' ' + row['technique'])
            self.assertIn(row['input_evidence'], ['P','D','H'])
            if row['code'] != 'NOT_FOUND':
                self.assertTrue((ROOT / row['code']).is_file())
        self.assertEqual(len(Counter(r['system'] for r in audit)), 12)

    def test_assembly(self):
        for cap in read('registry/capability-registry.json'):
            if cap['status'] != 'DEFERRED':
                self.assertTrue((ROOT / cap['module']).is_file(), cap['id'])
        ir = compile_spec(ROOT / 'episodes/cutaway/spec.md')
        self.assertEqual(ir['channel']['policy']['lens_portal']['frames'],24)
        self.assertEqual((ir['fps'],ir['frames']), (30,120))

    def test_motion_continues(self):
        self.assertEqual([state(t)[1] for t in (0,.5,1)], [0,1,0])
        for i in range(120):
            t = i/119
            travel, aperture = state(t)
            self.assertAlmostEqual(travel, 1.95 + .66*cos(6*pi*t))
            self.assertAlmostEqual(aperture, state(1-t)[1])
            self.assertTrue(0 <= aperture <= 1)
