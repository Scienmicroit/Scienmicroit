import datetime as dt
import unittest
from xml.etree import ElementTree as ET

import cameo
from data import ZONE, coordinates, project_row, year_progress


class ProfileTest(unittest.TestCase):
    def test_minute_cameo(self):
        hashes = ['00000001', '12345678', '90abcdef', 'fedcba98', 'ffffffff']
        rows = [(None, None, sha, None) for sha in hashes]
        scene = cameo.scene(rows, [5, 108, 380, 550, 786])
        root = ET.fromstring(f'<svg xmlns:xlink="http://www.w3.org/1999/xlink">{scene}</svg>')
        digits = [t for t in root.iter('text') if t.get('class', '').startswith('digit ')]
        bits = ''.join(t.text for t in digits)
        self.assertEqual(len(bits), 96)
        self.assertEqual(int(bits, 2).to_bytes(12, 'big'), b'Scienmicroit')
        grain = root.findall('.//g[@class="grain"]/text')
        self.assertEqual([t.text for t in grain], [f'{int(h, 16):032b}' * 5 for h in hashes] * 6)
        css = cameo.style()
        self.assertIn('animation-duration:60s', css)
        self.assertIn('minutes 3932160s steps(65536,end)', css)

    def test_calendar(self):
        for today in (dt.date(2027, 1, 1), dt.date(2028, 2, 29), dt.date(2028, 12, 31)):
            cells = {coordinates(today - dt.timedelta(days=d), today) for d in range(365)}
            self.assertEqual(len(cells), 365)
            self.assertTrue(all(44 <= x <= 876 and 600 <= y <= 684 for x, y in cells))
            self.assertEqual(coordinates(today, today)[0], 876)
        self.assertEqual(year_progress(dt.datetime(2027, 1, 1, tzinfo=ZONE)), 0)
        self.assertEqual(year_progress(dt.datetime(2028, 7, 2, tzinfo=ZONE)), .5)

    def test_release_and_fallback(self):
        head = dict(oid='a'*40, committedDate='2026-12-31T16:00:00Z',
                    messageHeadline='Release Anchorback Motion v1.0.7', parents={'totalCount': 1})
        repo = dict(name='demo', isPrivate=False, latestRelease=None,
                    defaultBranchRef={'target': head})
        self.assertEqual(project_row(repo, 'demo')[1:], ('v1.0.7', 'aaaaaaaa', dt.datetime(2027, 1, 1, tzinfo=ZONE)))
        repo['latestRelease'] = dict(tagName='v1.0.6', tagCommit=dict(head, oid='b'*40))
        self.assertEqual(project_row(repo, 'demo')[1:3], ('v1.0.6', 'bbbbbbbb'))
        repo['latestRelease']['tagName'] = '<bad/>'
        self.assertEqual(project_row(repo, 'demo')[1], 'release')
        repo['isPrivate'] = True
        with self.assertRaises(ValueError):
            project_row(repo, 'demo')


if __name__ == '__main__':
    unittest.main()
