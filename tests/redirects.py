"""Check canonical URL rules locally and inspect public aliases on demand."""
import sys
import unittest
from urllib.error import HTTPError
from urllib.parse import urljoin

from health import DIRECT, ORIGIN, ROUTES, Page, check_internal_link, check_robots


class IndexingRules(unittest.TestCase):
    def test_alias_links_are_rejected(self):
        for link in ('http://lingzy.live/', 'https://www.lingzy.live/help/',
                     '/help', '/index.html', '/practice/es/index.html'):
            with self.subTest(link=link), self.assertRaises(AssertionError):
                check_internal_link('/', link)

    def test_canonical_link_and_assets(self):
        self.assertEqual(check_internal_link('/help/', '../privacy/#scope').path, '/privacy/')
        self.assertEqual(check_internal_link('/', '/favicon.svg').path, '/favicon.svg')
        self.assertIsNone(check_internal_link('/', 'https://example.com/'))

    def test_indexing_directives(self):
        check_robots('/', 'max-image-preview:large')
        for value in ('NoIndex, follow', 'googlebot: none'):
            with self.assertRaises(AssertionError):
                check_robots('/', value)


def check_alias(url, target, *verified_intermediates):
    # No automatic following. A redirect to another host must never be fetched.
    try:
        with DIRECT.open(url, timeout=12) as response:
            raise AssertionError((url, response.status, 'expected a permanent redirect', target))
    except HTTPError as error:
        with error:
            destination = urljoin(url, error.headers.get('Location', ''))
            print(url, error.code, destination)
            assert error.code in (301, 308) and destination in (target, *verified_intermediates), (
                url, error.code, destination, target
            )


def check_live():
    home = ORIGIN + '/'
    page = Page('/')
    assert page.one('link', 'rel', 'canonical')['href'] == home
    print('Verified direct 200 and canonical', home)
    check_alias('http://lingzy.live/', home)
    check_alias('https://www.lingzy.live/', home)
    # Some hosts enforce HTTPS and host normalization separately. Only accept
    # an intermediate that was independently verified to go straight to home.
    check_alias('http://www.lingzy.live/', home, 'https://www.lingzy.live/', 'http://lingzy.live/')
    if '--homepages' not in sys.argv:
        for path in sorted(ROUTES - {'/'}):
            check_alias(ORIGIN + path.rstrip('/'), ORIGIN + path)


if __name__ == '__main__':
    if '--live' in sys.argv:
        check_live()
    else:
        unittest.main()
