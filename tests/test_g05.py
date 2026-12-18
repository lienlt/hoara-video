import csv
import json
import unittest
from collections import Counter
from pathlib import Path

BANK = Path(__file__).resolve().parents[1] / 'channel/intelligence/G05'


def rows(name):
    with (BANK / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


class Discovery(unittest.TestCase):
    def test_sources(self):
        ids = [s['id'] for s in rows('sources.csv')]
        self.assertEqual(ids, [f'SRC{i:02}' for i in range(1, 28)])
        refs = json.loads((BANK / 'files.json').read_text())
        self.assertEqual(len(refs), len({(r['repo'], r['commit'], r['path']) for r in refs}))
        for r in refs:
            self.assertIn(r['id'], ids)
            for field in ('commit', 'blob'):
                self.assertRegex(r[field], '^[0-9a-f]{40}$')
        self.assertEqual({r['id'] for r in refs},
                         {s['id'] for s in rows('sources.csv') if s['qualification'].startswith('PINNED')})

    def test_routing(self):
        components = rows('components.csv')
        self.assertEqual(len(set(r['component'] for r in components)), 28)
        self.assertEqual(Counter(r['wp'] for r in components),
                         {f'WP{i:02}': n for i, n in enumerate((5, 5, 5, 3, 5, 3, 2), 1)})
        self.assertEqual({s for r in components for s in r['sources'].split()},
                         {r['id'] for r in rows('sources.csv')})
        sprints = rows('sprints.csv')
        self.assertEqual([s['sprint'] for s in sprints], [f'{i:02}' for i in range(1, 7)])
        tests = {f'T{i:02}' for i in range(1, 17)}
        self.assertCountEqual([t for s in sprints for t in s['tests'].split()], tests)
        self.assertEqual({t for r in components for t in r['tests'].split()}, tests)
