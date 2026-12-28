# every way to a wrong link: typed addresses on a host with a 404 page, old addresses, links from other apps
import asyncio,sys
from playwright.async_api import async_playwright
P='http://localhost:8160'
#      address            the page that opens   the address afterwards   words
CASE=[('/events','events','/#events',None),('/evnts','lost','/#evnts','Did you mean Events?|Open Events'),('/Events.html','events','/#events',None),('/sponsors','partners','/#partners',None),('/a/b/merch','lost','/#merch','The link may be old, or a letter is missing.|Back to Home'),
 ('/events/2026','events','/#events',None),('/contact','lost','/#contact','You can reach us by mail.|Write to us'),('/privacy-policy','privacy','/#privacy',None),('/abuot','lost','/#abuot','Did you mean About?|Open About'),('/2026','lost','/#lost','The link may be old, or a letter is missing.|Back to Home'),
 ('/#evnts','lost','/#evnts','Did you mean Events?|Open Events'),('/#home','','/#home',None),('/#report','conduct','/#report',None),('/#yours','privacy','/#yours',None),('/#tgWebAppData=x&y=2','','/#tgWebAppData=x&y=2',None),('/#_=_','','/#_=_',None),('/?fbclid=abc','','/?fbclid=abc',None),('/#spotlite','lost','/#spotlite','Did you mean Spotlight?|Open Spotlight'),('/#privcy','lost','/#privcy','Did you mean Privacy?|Open Privacy')]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);bad=0
    # less motion: the 3D is off, so a page opens in a moment. The way to the page is the same code
    for adr,at,url,words in CASE:
      c=await b.new_context(viewport={'width':390,'height':760},reduced_motion='reduce');g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:200]))
      await g.goto(P+adr);await g.wait_for_function("window.__home&&document.documentElement.classList.contains('flat')",timeout=30000);await g.wait_for_timeout(250)
      r=await g.evaluate("[__home.at,location.pathname+location.search+location.hash,[...document.querySelectorAll('main')].filter(m=>!m.hidden).map(m=>m.id).join(),document.title,__home.at=='lost'?document.querySelector('[data-say]').textContent+'|'+document.querySelector('[data-near] .btn').textContent:null,document.querySelector('[data-near] .btn').getAttribute('href')]")
      ok=r[0]==at and r[1]==url and (words is None or r[4]==words) and not E;bad+=not ok;print('ok ' if ok else 'BAD',adr.ljust(24),r,E or '');await c.close()
    await b.close();print('all fine' if not bad else str(bad)+' wrong')
asyncio.run(main())
