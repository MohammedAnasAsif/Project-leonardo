"""Offline checks for radar.py. No network."""
import datetime as dt, json, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
import radar as r

NOW = dt.datetime(2026, 12, 24, 3, tzinfo=dt.timezone.utc)
RSS = '<rss><channel><item><title>{}</title><link>https://example.com/a</link><pubDate>{}</pubDate></item></channel></rss>'


def row(title, text='', kind='paper', url='https://example.com/x', company=None):
    return dict(source='test', kind=kind, company=company, title=title, url=url, published='2026-12-24', text=text)


class Radar(unittest.TestCase):
    def test_ranking_prefers_evidence_over_staff_news(self):
        # From the 24 December shortlist, which put the appointment first and left out the paper.
        paper = row('Is Holm Correction the New "Delve"? Tracing AI Influence on Research Design', 'However, use rose to 1,489 papers, while 30% had no origin.')
        staff = row('Samuel Madden named head of the Department of Electrical Engineering and Computer Science', kind='research', url='https://example.com/y')
        self.assertEqual([x['title'] for x in r.rank([staff, paper], {})][0], paper['title'])

    def test_seen_duplicates_and_unsafe_links(self):
        a, b = row('Same story'), row('Same  Story!', url='https://example.com/b')
        self.assertEqual(len(r.rank([a, b], {})), 1)
        self.assertEqual(r.rank([a], {r.key(a['url'] + r.norm(a['title'])): '2026-12-24'}), [])
        self.assertEqual(r.rank([row('x', url='javascript:alert(1)'), row('y', url='http://example.com')], {}), [])

    def test_two_shutdowns_on_one_page_are_both_kept(self):
        rows = [row('Switches off Jan 6', kind='shutdown', url='https://example.com/d'), row('Switches off Jan 14', kind='shutdown', url='https://example.com/d')]
        self.assertEqual(len(r.rank(rows, {})), 2)

    def test_sitemap_baseline_then_new_page(self):
        page = '<urlset><url><loc>https://x.test/news/{}</loc></url><url><loc>https://x.test/careers/a</loc></url></urlset>'
        rows, known, total = r.new_pages('X', page.format('old-post'), r'/news/.', None)
        self.assertEqual((rows, total), ([], 1))
        rows, known, _ = r.new_pages('X', page.format('big-new-result'), r'/news/.', known)
        self.assertEqual([x['title'] for x in rows], ['big new result'])
        self.assertEqual(r.new_pages('X', page.format('big-new-result'), r'/news/.', known)[0], [])

    def test_one_broken_source_does_not_stop_the_rest(self):
        def fake(url):
            if 'openai.com/news' in url:
                return RSS.format('Fresh item', 'Wed, 23 Dec 2026 10:00:00 GMT')
            if 'mistral.ai' in url:
                return RSS.format('Old item', 'Tue, 01 Dec 2026 10:00:00 GMT')
            raise RuntimeError('HTTP 503')
        with patch.object(r, 'get', fake):
            rows, log = r.collect({}, NOW)
        self.assertEqual([x['title'] for x in rows], ['Fresh item'])
        self.assertEqual({l['source'] for l in log if l['ok']}, {'OpenAI', 'Mistral AI'})
        cover = {c['company']: c for c in r.coverage(rows, log)}
        self.assertEqual(len(cover), 30)
        self.assertTrue(cover['OpenAI']['covered'])
        self.assertIn('FAILED', cover['Nvidia']['status'])
        self.assertIn('not covered', cover['TSMC']['status'])

    def test_failed_sitemap_keeps_its_baseline(self):
        state = {'pages': {'Anthropic': ['abc']}}
        with patch.object(r, 'get', side_effect=RuntimeError('HTTP 500')):
            r.collect(state, NOW)
        self.assertEqual(state['pages'], {'Anthropic': ['abc']})

    def test_watchlist_matches_the_document(self):
        import re
        listed = re.findall(r'^\d+\. (.+)$', Path('WATCHLIST.md').read_text(encoding='utf8'), re.M)
        self.assertEqual(listed, list(r.WATCHLIST))
        self.assertLessEqual({c for c, _ in r.FEEDS.values() if c} | set(r.SITEMAPS), set(listed))

    def test_words_match_whole(self):
        self.assertNotIn('about people, not only models', r.score(row('Group selection for networks'))[1])
        self.assertIn('about people, not only models', r.score(row('Young workers after ChatGPT'))[1])

    def test_upcoming_shutdowns_repeat_until_the_date(self):
        table = '## Upcoming deprecations\n| **Jan 14, 2027** | `gpt-4o` | x | Jun 1, 2026 |\n| **Sep 1, 2027** | `other` | x | Jun 1, 2026 |\n'
        with patch.object(r, 'get', lambda u: table if 'deprecations' in u else '<x/>'):
            rows, _ = r.collect({}, NOW)
        self.assertEqual([x['title'] for x in rows], ['Switches off Jan 14, 2027: gpt-4o'])
        seen = {r.key(rows[0]['url'] + r.norm(rows[0]['title'])): '2026-12-24'}
        self.assertEqual(len(r.rank(rows, seen)), 1)

    def test_ambiguous_names(self):
        import re
        self.assertIsNone(re.search(r.WATCHLIST['Perplexity'], 'We report perplexity on held-out text'))
        self.assertIsNone(re.search(r.WATCHLIST['Meta'], 'Meta-learning for agents'))

    def test_report_escapes_titles(self):
        text = r.report(r.rank([row('A](https://evil.test) <img src=x> | @team')], {}), [], [], NOW)
        self.assertNotIn('](https://evil.test)', text.replace('\\]', ''))
        self.assertNotIn(' <img', text)

    def test_second_run_reports_nothing_twice(self):
        body = RSS.format('Fresh item', dt.datetime.now(dt.timezone.utc).strftime('%a, %d %b %Y %H:%M:%S GMT'))
        with tempfile.TemporaryDirectory() as d, patch.object(r, 'OUT', Path(d)), patch.object(r, 'get', lambda u: body if 'openai.com/news' in u else '<x/>'):
            r.main()
            self.assertEqual(len(json.loads((Path(d) / 'latest.json').read_text())['leads']), 1)
            r.main()
            self.assertEqual(json.loads((Path(d) / 'latest.json').read_text())['leads'], [])


if __name__ == '__main__':
    unittest.main()
