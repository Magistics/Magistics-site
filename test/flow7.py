# flow7.py out.jpg [week-file]: a visitor on Spotlight, works first. Tells when the pictures are loaded, taps on a work, goes back, opens the page by its own address.
import asyncio,io,re,sys,time
from playwright.async_api import async_playwright
from PIL import Image
NM='/home/claude/work/plan/node_modules/';WEEK=sys.argv[2] if len(sys.argv)>2 else None
async def main():
  I=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':412,'height':760},has_touch=True,is_mobile=True);got=[]
    async def cdn(r):
      f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    async def works(r):await r.fulfill(path=WEEK,headers={'content-type':'application/json'})
    async def out(r):await r.fulfill(body='<title>outside</title>',headers={'content-type':'text/html'})
    await c.route('https://hackinverse-s1.magistics.in/**',out)
    async def new(u):
      pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:900]));pg.on('console',lambda m:print(m.type,m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text else None);pg.on('request',lambda r:got.append(r.url.split('/')[-1]) if '/img/ex-' in r.url else None);await pg.route('https://cdn.jsdelivr.net/**',cdn)
      if WEEK:await pg.route('**/data/spotlight.json',works)
      t=time.time();await pg.goto('http://localhost:8150/index.html'+u);await pg.wait_for_function("window.__home&&!document.querySelector('#load')",timeout=60000);print('open',u or '/','after %.1f s'%(time.time()-t));return pg
    async def st(pg,n):print('%-22s'%n,await pg.evaluate("(()=>{const P=__home;return[Math.round(scrollY),P.at,P.page,P.live&&P.live.n,P.live&&+P.live.p.toFixed(3),[...document.querySelectorAll('.t.on')].map(e=>(e.querySelector('h1,h2,.num')||e).textContent.trim()).join('|'),location.hash,document.title]})()"))
    async def snap(pg):I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85,timeout=60000))))
    async def to(pg,js,steps=10):
      y0=await pg.evaluate('scrollY');y1=await pg.evaluate(js)
      for i in range(1,steps+1):await pg.evaluate('y=>scrollTo(0,y)',y0+(y1-y0)*i/steps);await pg.wait_for_timeout(110)
      await pg.wait_for_timeout(1500)
    F="(x=>{const f=__home.films.find(f=>f.n=='spot');return f.top+f.len*x/parseFloat(f.e.style.getPropertyValue('--n'))})";shut="document.querySelector('#gate').hasAttribute('hidden')"
    pg=await new('');await pg.wait_for_timeout(16000);print('on Home, scenes ready:',await pg.evaluate("Object.keys(__home.sets)"),'pictures of works asked for:',len(got))
    await pg.tap('#mb');await pg.wait_for_timeout(1300);t=time.time();await pg.tap('#menu .sub');await pg.wait_for_function("__home.at=='spotlight'",timeout=60000);await pg.wait_for_function(shut,timeout=60000);print('Spotlight open after %.1f s, pictures: %d'%(time.time()-t,len(got)));await pg.wait_for_timeout(1800);await st(pg,'opened');await snap(pg)
    print(await pg.evaluate("[...document.querySelectorAll('#spot .t')].map(e=>e.textContent.trim().replace(/\\s+/g,' ').slice(0,60)+' @'+__home.films.find(f=>f.n=='spot').x.find(x=>x.e==e).w.map(v=>v.toFixed(3)))"))
    await to(pg,F+'(3.65)');await st(pg,'first work');await snap(pg);n0=len(c.pages);await pg.touchscreen.tap(206,230);await pg.wait_for_timeout(700);print('tap on the picture:',await pg.evaluate("document.querySelector('.work.on .ex')?.textContent"),'new tabs',len(c.pages)-n0);await snap(pg)
    for q in c.pages[1:]:await q.close()
    await to(pg,F+'(4.95)');n0=len(c.pages);await pg.tap('.work.on .lnk');await pg.wait_for_timeout(700);print('tap on the words:',await pg.evaluate("document.querySelector('.work.on .ex')?.textContent"),'new tabs',len(c.pages)-n0,[q.url for q in c.pages[1:]]);await snap(pg)
    for q in c.pages[1:]:await q.close()
    n=await pg.evaluate("__home.sets.spot.plan.K")*1.3
    for x in(5.6,*([3+n-.65] if n>3 else[]),3+n+.95,3+n+2.1,3+n+6.4,3+n+9.95,3+n+11.9,3+n+13.4,3+n+15.4):await to(pg,F+f'({x})',14);await st(pg,'%.2f'%x);await snap(pg)
    print('mail',(await pg.evaluate("document.querySelector('#spot .btn').href"))[:330])
    if await pg.evaluate("!!document.querySelector('.past')"):await to(pg,"document.querySelector('.past').offsetTop-60");await snap(pg)
    await to(pg,F+'(3.65)',30);await st(pg,'back to work 1');await snap(pg);await pg.go_back();await pg.wait_for_function(shut);await pg.wait_for_timeout(2600);await st(pg,'back on Home');await pg.close();got.clear()
    pg=await new('#spotlight');await pg.wait_for_timeout(1500);await st(pg,'direct');print('pictures',len(got));await snap(pg);await b.close()
  w=250;h=int(I[0].height*w/I[0].width);S=Image.new('RGB',(8*(w+6),-(-len(I)//8)*(h+6)),(90,90,90))
  for i,im in enumerate(I):S.paste(im.resize((w,h),Image.LANCZOS),((i%8)*(w+6),(i//8)*(h+6)))
  S.save(sys.argv[1],quality=86);print(S.size)
asyncio.run(main())
