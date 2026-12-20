"""Check local files or the public Lingzy site, without credentials or form submissions."""
import json
import struct
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import urlopen
from xml.etree.ElementTree import fromstring

ORIGIN = 'https://lingzy.live'
ROUTES = {'/', '/language-exchange/', '/download/', '/terms/', '/privacy/', '/delete-account/'}
ROUTES.update(['/safety/', '/child-safety/', '/help/', '/status/', '/updates/', '/practice/', '/practice/es/', '/practice/en/', '/practice/ja/', '/practice/fr/', '/practice/ko/', '/practice/de/', '/practice/bn/', '/practice/pt/', '/practice/zh/', '/practice/ru/', '/practice/ar/', '/practice/hi/', '/practice/tr/', '/practice/id/', '/practice/it/', '/practice/vi/', '/practice/th/', '/practice/pl/', '/practice/nl/', '/practice/uk/'])
ROOT = Path(__file__).resolve().parents[1]
LIVE = '--live' in sys.argv


def read(path):
    assert path.startswith('/') and not path.startswith('//')
    if LIVE:
        with urlopen(ORIGIN + path, timeout=12) as response:
            assert response.status == 200 and response.url == ORIGIN + path, path
            return response.read(4_000_000)
    return (ROOT / path[1:] / 'index.html' if path.endswith('/') else ROOT / path[1:]).read_bytes()


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.feed(read(path).decode('utf-8'))

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def one(self, tag, key, value):
        matches = [a for t, a in self.tags if t == tag and a.get(key) == value]
        assert len(matches) == 1, (tag, key, value)
        return matches[0]


def check():
    sitemap = fromstring(read('/sitemap.xml'))
    locations = [e.text for e in sitemap.findall('.//{*}loc')]
    assert sorted(locations) == sorted(ORIGIN + route for route in ROUTES)
    icon = read('/favicon-96.png')
    assert icon.startswith(b'\x89PNG\r\n\x1a\n') and struct.unpack('>II', icon[16:24]) == (96, 96)
    assets = {i['src'] for i in json.loads(read('/site.webmanifest'))['icons']}
    pages = {path: Page(path) for path in sorted(ROUTES)}
    for path, page in pages.items():
        assert page.one('link', 'rel', 'canonical')['href'] == ORIGIN + path, path
        assert page.one('link', 'rel', 'icon')['href'] == '/favicon-96.png', path
        assert page.one('meta', 'name', 'description')['content'].strip(), path
        social = page.one('meta', 'property', 'og:image')['content']
        assert social.startswith(ORIGIN + '/')
        assets.add(urlsplit(social).path)
        for tag, attrs in page.tags:
            link = attrs.get('src') or attrs.get('href')
            if not link:
                continue
            dest = urlsplit(urljoin(ORIGIN + path, link))
            if dest.netloc != 'lingzy.live':
                continue
            assert dest.scheme == 'https'
            if dest.path in pages:
                if dest.fragment:
                    assert any(a.get('id') == dest.fragment for _, a in pages[dest.path].tags), (path, link)
            else:
                assets.add(dest.path)
        print('Checked', path)
    for path in sorted(assets):
        data = read(path)
        if path == '/Lingzy-Phrasebook.html':
            assert data.count(b'<details>') == 100 and b'<script' not in data
            if not LIVE:
                from phrasebook import phrasebook
                assert data.decode() == phrasebook()
            continue
        assert data and not data.lstrip().lower().startswith(b'<!doctype html'), path
    print(len(assets), 'assets, internal links, favicon, canonical URLs and sitemap passed')


if __name__ == '__main__':
    check()
