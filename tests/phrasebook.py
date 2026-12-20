"""Build the downloadable, script-free HTML phrasebook from the live deck sources."""
from pathlib import Path
from html import escape,unescape
import re
import base64
root=Path(__file__).resolve().parents[1]

def phrasebook():
    icon=base64.b64encode((root/'favicon-96.png').read_bytes()).decode()
    options=[]
    chapters=[]
    for src in sorted((root/'practice').glob('*/index.html')):
        page=src.read_text()
        code=src.parent.name
        assert re.fullmatch('[a-z]{2}',code)
        name=re.search('aria-label="([^"]+) practice cards"',page)[1]
        options.append((name,f'<a href="#{code}">{escape(name)}</a>'))
        pairs=re.findall(r'<div class="study-card"><small>([^<]+)</small><h2 lang="'+code+r'" dir="auto">([^<]+)</h2><p>([^<]+)</p>',page)
        assert len(pairs)==5
        content=''
        for step,phrase,meaning in pairs:
            content+=f'<details><summary><small>{escape(step)}</small><b lang="{code}" dir="auto">{escape(unescape(phrase))}</b></summary><p>{escape(unescape(meaning))}</p></details>'
        chapters.append((name,f'<section id="{code}"><header><h2>{escape(name)}</h2><a href="#languages">All languages ↑</a></header>{content}</section>'))
    assert len(chapters)==20
    return """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<meta name="robots" content="noindex">
<title>Lingzy • Pocket phrasebook</title><style>
*{box-sizing:border-box}body{margin:auto;max-width:800px;padding:24px 16px;background:#f3f6ff;color:#11275b;font:17px/1.55 system-ui}
header{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px}header:first-child{justify-content:start;font-weight:800;font-size:22px}
h1{font-size:clamp(30px,6vw,48px);letter-spacing:-.04em;line-height:1.12;margin:28px 0 12px}
a{color:#1d46b6;font-weight:600}nav{display:grid;grid-template-columns:repeat(auto-fit,minmax(122px,1fr));gap:8px}
nav a{display:block;background:#1943bc;color:white;text-decoration:none;padding:12px;border-radius:16px;text-align:center}
nav a:nth-child(3n+2){background:#b7f5e7;color:#122f5d}
section{margin:30px 0;background:white;border-radius:26px;padding:18px;scroll-margin-top:14px}
h2{margin:0}summary{cursor:pointer;padding:16px 0}details{border-top:1px solid #e1e7f8}
section header{margin-bottom:18px}small{color:#3157ad;font-weight:bold}b{display:block;font-size:22px;overflow-wrap:anywhere}details p{margin:0 0 16px;color:#174e56;background:#e8faf6;border-radius:14px;padding:12px}
:focus-visible{outline:3px solid #ba5100;outline-offset:2px}
</style><body><header><img src="data:image/png;base64,"""+icon+"""" width="40" height="40" alt="">Lingzy</header>
<h1>Your pocket phrasebook</h1><p>Pick a language. Say the phrase aloud, then tap it to reveal its meaning or a practice tip. All 100 cards work offline.</p>
<nav id="languages" aria-label="Languages">"""+''.join(a for _,a in sorted(options))+'</nav>'+''.join(a for _,a in sorted(chapters))+'</body></html>'

if __name__=='__main__':
    (root/'Lingzy-Phrasebook.html').write_text(phrasebook())
