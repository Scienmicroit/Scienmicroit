import datetime as dt
import unittest

from data import ZONE, coordinates, project_row, year_progress


class ProfileTest(unittest.TestCase):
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
