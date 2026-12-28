# flow8.py out.jpg: a visitor on the two text pages: footer, links to a part, back, menu, direct links, light load, the way on to a 3D page
import asyncio,io,re,sys,time
from playwright.async_api import async_playwright
from PIL import Image
async def main():
  I=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=await b.new_context(viewport={'width':412,'height':760},has_touch=True,is_mobile=True);R=[]
    async def new(u,loader=False):
      pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:900]));pg.on('console',lambda m:print(m.type,m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text else None);pg.on('requestfailed',lambda r:print('failed',r.url));R.clear();pg.on('request',lambda r:R.append(r.url))
      t=time.time();await pg.goto('http://localhost:8150/index.html'+u)
      if loader:
        await pg.wait_for_function("window.__home&&!document.documentElement.classList.contains('loading')",timeout=60000)
        for i in range(8):await snap(pg);await pg.wait_for_timeout(230)
      await pg.wait_for_function("window.__home&&!document.querySelector('#load')",timeout=60000);print('open',u or '/','after %.1f s'%(time.time()-t));return pg
    async def st(pg,n):print('%-30s'%n,await pg.evaluate("(()=>{const P=__home,h=[...document.querySelectorAll('main:not([hidden]) h1,main:not([hidden]) h2')].filter(e=>e.getBoundingClientRect().top>60)[0];return[Math.round(scrollY),P.at,P.live&&P.live.n,document.querySelector('#c').classList.contains('on'),h&&h.textContent.trim()+' '+Math.round(h.getBoundingClientRect().top),location.hash,document.title,document.documentElement.className,document.activeElement.tagName+' '+(document.activeElement.textContent||'').trim().slice(0,22),Object.keys(P.sets).join()]})()"))
    async def snap(pg):I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85,timeout=60000))))
    shut="document.querySelector('#gate').hasAttribute('hidden')"
    async def tap(pg,sel,at):
      await pg.locator(sel).last.scroll_into_view_if_needed();await pg.wait_for_timeout(300);t=time.time();await pg.locator(sel).last.tap();await pg.wait_for_function("a=>__home.at==a",arg=at,timeout=60000);await pg.wait_for_function(shut,timeout=60000);print('   open after %.1f s'%(time.time()-t));await pg.wait_for_timeout(1300)
    pg=await new('');await pg.wait_for_timeout(500);await pg.evaluate("scrollTo(0,1e6)");await pg.wait_for_timeout(500);await tap(pg,'footer a[data-page=conduct]','conduct');await st(pg,'footer, code of conduct');await snap(pg)
    await pg.tap('.top a[data-part=report]');await pg.wait_for_timeout(1700);await st(pg,'tap: Report it');await snap(pg)
    print('mail',await pg.evaluate("document.querySelector('#report .btn').href"));print('112',await pg.evaluate("document.querySelector('#report .in-text').href"),'full text',await pg.evaluate("[...document.querySelectorAll('#m-conduct .lnk')].pop().href"))
    await tap(pg,'footer a[data-page=privacy]','privacy');await st(pg,'footer, privacy');await snap(pg)
    await tap(pg,'#m-privacy .rows a[data-part=report]','conduct');await st(pg,'How a report works');await snap(pg)
    await pg.go_back();await pg.wait_for_function("__home.at=='privacy'");await pg.wait_for_function(shut);await pg.wait_for_timeout(700);await st(pg,'back');await snap(pg)
    await pg.go_back();await pg.wait_for_function("__home.at=='conduct'");await pg.wait_for_function(shut);await pg.wait_for_timeout(700);await st(pg,'back');await pg.go_back();await pg.wait_for_function("__home.at==''");await pg.wait_for_function(shut);await pg.wait_for_timeout(1500);await st(pg,'back, home')
    await tap(pg,'footer a[data-page=privacy]','privacy');await pg.tap('#mb');await pg.wait_for_timeout(1300);await snap(pg);await pg.tap('#menu .big a[data-page=community]');await pg.wait_for_function("__home.at=='community'",timeout=60000);await pg.wait_for_function(shut,timeout=60000);await pg.wait_for_timeout(1500);await st(pg,'menu, community');await snap(pg)
    y=await pg.evaluate("(()=>{const f=__home.films.find(f=>f.n=='lift');return f.top+f.len*.737})()")
    for i in range(1,25):await pg.evaluate('y=>scrollTo(0,y)',y*i/24);await pg.wait_for_timeout(110)
    await pg.wait_for_function("document.querySelector('#lift .t.on a[data-page=conduct]')",timeout=60000);await pg.wait_for_timeout(1500);await pg.tap('#lift .t.on a[data-page=conduct]');await pg.wait_for_function("__home.at=='conduct'");await pg.wait_for_function(shut);await pg.wait_for_timeout(900);await st(pg,'community, how we treat each other');await pg.close()
    # straight from a message in a group
    pg=await new('#privacy',True);n=len(R);await pg.wait_for_timeout(4000);print('files on a text page',n,'and 4 s later',len(R));await st(pg,'direct, privacy');await tap(pg,'#logo','');await st(pg,'logo, home');await snap(pg);await pg.wait_for_timeout(6000);print('then',len(R),await pg.evaluate("[Object.keys(__home.sets).join(),__q&&__q.map(x=>+x.toFixed(2)).join()]"));await pg.close()
    pg=await new('#report',True);await st(pg,'direct, #report');await tap(pg,'footer a[data-page=events]','events');await st(pg,'events');await snap(pg);print('sharpness',await pg.evaluate("__q&&__q.map(x=>+x.toFixed(2)).join()"));await pg.go_back();await pg.wait_for_function("__home.at=='conduct'");await pg.wait_for_function(shut);await pg.wait_for_timeout(700);await st(pg,'back')
    # someone types another address on the open site
    await pg.evaluate("location.hash='yours'");await pg.wait_for_function("__home.at=='privacy'");await pg.wait_for_function(shut);await pg.wait_for_timeout(700);await st(pg,'typed #yours');await snap(pg);await pg.evaluate("location.hash='events'");await pg.wait_for_function("__home.at=='events'",timeout=60000);await pg.wait_for_function(shut);await st(pg,'typed #events');await b.close()
  w=245;h=int(I[0].height*w/I[0].width);S=Image.new('RGB',(8*(w+6),-(-len(I)//8)*(h+6)),(90,90,90))
  for i,im in enumerate(I):S.paste(im.resize((w,h),Image.LANCZOS),((i%8)*(w+6),(i//8)*(h+6)))
  S.save(sys.argv[1],quality=88);print(S.size)
asyncio.run(main())
