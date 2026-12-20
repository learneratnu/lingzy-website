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
