import os
from playwright.sync_api import sync_playwright
from pathlib import Path
from urllib.parse import unquote
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
import threading
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*args): pass
server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
base='http://127.0.0.1:'+str(server.server_port)
errors=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME_PATH'))
 page=b.new_page(reduced_motion='reduce')
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('response',lambda r:errors.append(r.url) if r.status>=400 else None)
 page.set_default_timeout(3000)
 def fits():
  gap=page.evaluate('document.documentElement.scrollWidth-innerWidth')
  if gap>1: errors.append((page.url,page.viewport_size['width'],gap,page.locator('#loc').all_text_contents()))
 for f in sorted(Path(".").rglob("index.html")):
  page.goto(base+'/'+str(f.parent).replace('.','')+('/' if f.parent!=Path('.') else ''))
  page.evaluate('document.fonts.ready')
  assert page.locator('h1').count()==1
  assert page.evaluate("JSON.parse(document.querySelector('script[type=\"application/ld+json\"]').textContent)['@graph'].length")
  for href in page.locator('a').evaluate_all('els=>els.map(e=>e.getAttribute("href"))'):
   if href.startswith('#'):assert page.locator(href).count(),href
   if href=='/Lingzy-Phrasebook.html':
    assert page.locator('a[download]').get_attribute('href')==href
    continue
   if href.startswith('/'):
    url=href.split('?')[0].split('#')[0]
    assert (Path('.'+url)/'index.html').exists(),url
  for w in (320,360,390,768,970,1100,1440):
   page.set_viewport_size({'width':w,'height':820})
   fits()
   if page.locator('#locale').count():
    for code in ['ar','bn','ja','zh','es','ru','en']:
     page.select_option('#locale',code)
     fits()
  print(f,'checked')
 page.goto(base+'/')
 page.set_viewport_size({'width':360,'height':760})
 page.click('#menu')
 page.keyboard.press('Escape')
 assert page.get_attribute('#menu','aria-expanded')=='false'
 for i in range(3):
  page.click('.p'+str(i))
  assert page.is_visible('dialog')
  page.keyboard.press('Escape')
 page.click('#more')
 codes=page.locator('.lang').evaluate_all('els=>els.map(e=>e.dataset.code)')
 assert len(set(codes))==20
 for code in codes:
  page.click('[data-code="'+code+'"]')
  name=page.inner_text('#selected')
  assert page.get_attribute('#phrase','lang')==code
  page.click('#copy')
  page.wait_for_function("document.querySelector('#feedback').textContent.length>0")
  href=page.get_attribute('#invite','href')
  assert href.endswith('?lang='+code)
  page.click('#close')
  page2=b.new_page()
  page2.goto(base+href)
  assert name in unquote(page2.get_attribute('#mail','href'))
  page2.close()
 print('20 prompts, copy/fallback and mail links passed')
 page.goto(base+'/language-exchange/#timer')
 page.evaluate('window.testMs=0; Date.now=()=>window.testMs')
 page.click('#run')
 for sec,label in [(120,'Your turn'),(480,'Switch languages'),(840,'Choose one phrase'),(900,'Practice complete')]:
  page.evaluate('n=>{window.testMs=n*1000;document.dispatchEvent(new Event("visibilitychange"))}',sec)
  assert page.inner_text('#turn')==label
 page.click('#run')
 page.click('#run')
 assert page.inner_text('#run')=='Resume'
 page.click('#reset')
 assert page.inner_text('#remaining')=='02:00'
 print('All timer phases passed')
 page.set_viewport_size(dict(width=360,height=740))
 for code in codes:
  page.goto(base+'/practice/'+code+'/')
  assert page.locator('.study-card').count()==5
  for i in range(5):
   assert page.locator('.study-card:visible h2').get_attribute('lang')==code
   assert page.locator('.study-card').nth(i).is_visible()
   assert page.locator('.study-card:visible p').is_hidden()
   page.click('#reveal')
   assert page.locator('.study-card:visible p').is_visible()
   assert page.locator('.study-card:visible p').evaluate('el=>getComputedStyle(el).color')=='rgb(220, 255, 249)'
   fits()
   page.click('#next-card')
  assert page.locator('#prev-card').is_disabled()
 page.goto(base+'/help/')
 page.fill('#faq-search','zzz-no-results')
 assert not page.locator('.answers details:visible').count()
 page.fill('#faq-search','')
 assert page.locator('.answers details:visible').count()
 page.goto(base+'/status/')
 for offline in [False,True,False]:
  page.context.set_offline(offline)
  page.click('#probe')
  page.wait_for_selector('#probe:enabled')
  assert page.locator('#checks '+('.failed' if offline else '.healthy')).count()==4
 print('100 card reveals, search and network checks passed')
 page.goto(base+'/practice/')
 with page.expect_download() as dl:
  page.locator('a[download]').click()
 assert dl.value.suggested_filename=='Lingzy-Phrasebook.html'
 assert dl.value.path().read_bytes()==Path('Lingzy-Phrasebook.html').read_bytes()
 page.goto(dl.value.path().as_uri() if str(dl.value.path()).endswith('.html') else Path('Lingzy-Phrasebook.html').resolve().as_uri())
 page.context.set_offline(True)
 page.reload()
 assert page.locator('section').count()==20
 assert page.locator('details').count()==100
 page.click('a[href="#bn"]')
 page.locator('#bn summary').first.click()
 assert page.locator('#bn details[open] p').inner_text()=='Hello!'
 for w in [320,768,1280]:
  page.set_viewport_size(dict(width=w,height=800))
  fits()
 print('Offline phrasebook passed')
 print('Errors',errors[:20])
 assert not errors
