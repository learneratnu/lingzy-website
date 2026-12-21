# Lingzy.live

Static site for the Lingzy Android language exchange beta. Serve the repository root with any static web server, for example `python3 -m http.server 8000`. No build step, external fonts, analytics, or credentials are required.

- The homepage includes 20 conversation prompts. The introduction has seven language options. Pronunciation appears only when a local voice is available.
- /language-exchange/ includes the complete text guide and a four-stage timer.
- /download/ prepares an invitation request in the visitor’s email app. It does not send email or distribute a debug APK.
- /privacy/, /terms/ and /delete-account/ preserve the app’s existing support links.
- Update sitemap.xml, llms.txt, llms-full.txt and the page metadata alongside content changes.

The globe uses public-domain Natural Earth geography. See font-license.txt and flag-license.txt for the font and flag artwork.

## Browser checks

Install Python Playwright with Chromium, then run `python3 tests/website.py` from the root. Set CHROME_PATH to use a local executable. The checks use a temporary loopback server and do not send mail.

## Offline practice

The twenty decks under /practice/ each include five phrases. After updating a deck, run `python3 tests/phrasebook.py` to refresh the standalone HTML download, then `python3 tests/health.py` to verify it. Browser tests open the file offline. The phrasebook contains no scripts or remote assets.

## Search indexing checks

Link to the HTTPS address on `lingzy.live` with a trailing slash for directories. Keep HTTP, www and slashless variants out of the sitemap and internal navigation. A redirecting source can appear as “Page with redirect” in Search Console even when the destination is indexed.

Run `python3 tests/health.py` and `python3 tests/redirects.py` locally. With `--live`, the first checks each published sitemap URL for a direct 200 response and matching canonical metadata. The second checks the common permanent redirects. Both run every six hours in GitHub Actions. After a Search Console alert, compare the exact example URL with its destination using URL Inspection. Investigate if the destination is wrong, is blocked, or redirects again.
