# flow2.py out.jpg: a visitor on the Partners page. From the stone on Home, through the film, back, by the menu, another page on top of it, a direct link.
import asyncio,io,re,sys,time,random
from playwright.async_api import async_playwright
from PIL import Image
NM='/home/claude/work/plan/node_modules/'
async def main():
  I=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':412,'height':760},has_touch=True,is_mobile=True)
    async def cdn(r):
      f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    async def new(u):
      pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:900]));pg.on('console',lambda m:print(m.type,m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text else None);pg.on('requestfailed',lambda r:print('failed',r.url));await pg.route('https://cdn.jsdelivr.net/**',cdn);t=time.time();await pg.goto('http://localhost:8150/index.html'+u);await pg.wait_for_function("window.__home&&!document.querySelector('#load')",timeout=60000);print('open',u or '/','after %.1f s'%(time.time()-t));return pg
    async def st(pg,n):print('%-22s'%n,await pg.evaluate("(()=>{const P=__home;return[Math.round(scrollY),P.at,P.page,P.live&&P.live.n,P.live&&+P.live.p.toFixed(3),document.querySelector('#c').classList.contains('on'),[...document.querySelectorAll('.t.on')].map(e=>(e.querySelector('h1,h2')||e).textContent.trim()).join('|'),location.hash,document.title,document.documentElement.className]})()"))
    async def snap(pg):I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85,timeout=60000))))
    async def to(pg,js,steps=10):
      y0=await pg.evaluate('scrollY');y1=await pg.evaluate(js)
      for i in range(1,steps+1):await pg.evaluate('y=>scrollTo(0,y)',y0+(y1-y0)*i/steps);await pg.wait_for_timeout(110)
      await pg.wait_for_timeout(1300)
    F="(n,k)=>{const f=__home.films.find(f=>f.n==n);return f.top+f.len*k}";shut="document.querySelector('#gate').hasAttribute('hidden')"
    pg=await new('');await to(pg,f"({F})('doors',.58)");await st(pg,'home, partners stone')
    who,pts=await pg.evaluate("(async()=>{const{outline}=await import('./js/stone.js');const d=__home.sets.doors;return[d.who,outline(d.S[d.who],__home.stage)]})()")
    def inside(x,y):
      c=False;j=len(pts)-1
      for i in range(len(pts)):
        if (pts[i][1]>y)!=(pts[j][1]>y) and x<(pts[j][0]-pts[i][0])*(y-pts[i][1])/(pts[j][1]-pts[i][1])+pts[i][0]:c=not c
        j=i
      return c
    random.seed(3)
    for _ in range(5000):
      x,y=random.uniform(20,390),random.uniform(90,420)
      if inside(x,y):break
    t=time.time();await pg.touchscreen.tap(x,y);await pg.wait_for_function("__home.at=='partners'",timeout=30000);a=time.time()-t;await pg.wait_for_function(shut,timeout=30000);print('in front:',who,'| page swapped after %.1f s, open after %.1f s'%(a,time.time()-t));await pg.wait_for_timeout(1500);await st(pg,'partners opened');await snap(pg)
    for k in(.14,.5,.68,.76,1):await to(pg,f"({F})('wall',{k})",14);await st(pg,f'wall {k}');await snap(pg)
    # a finger on the open place
    await pg.evaluate("(()=>{const e=(n,x,y)=>window.dispatchEvent(Object.assign(new Event(n),{touches:[{clientX:x,clientY:y}]}));e('touchstart',290,285);window.__e=e})()");await pg.wait_for_timeout(1500);print('fill under the finger',await pg.evaluate("[...__home.sets.wall.fill].map(v=>+v.toFixed(2))"));await snap(pg);await pg.evaluate("window.dispatchEvent(new Event('touchend'))")
    await pg.evaluate("document.querySelector('#write').dispatchEvent(new Event('pointerdown'))");await pg.wait_for_timeout(1800);print('about to write',await pg.evaluate("[...__home.sets.wall.fill].map(v=>+v.toFixed(2))"));await snap(pg)
    await to(pg,"document.documentElement.scrollHeight");await st(pg,'footer');await snap(pg)
    await pg.tap('footer a[data-page=conduct]');await pg.wait_for_timeout(2600);await st(pg,'conduct on top');await pg.go_back();await pg.wait_for_timeout(2600);await st(pg,'back to partners')
    await pg.go_back();await pg.wait_for_function(shut);await pg.wait_for_timeout(2800);await st(pg,'back to home');await snap(pg)
    await pg.tap('#mb');await pg.wait_for_timeout(1300);await pg.tap('#menu .big a[data-page=partners]');await pg.wait_for_timeout(3600);await st(pg,'menu, partners');await snap(pg)
    await pg.tap('#logo');await pg.wait_for_timeout(3600);await st(pg,'logo');await snap(pg);await pg.close()
    pg=await new('#partners');await pg.wait_for_timeout(1500);await st(pg,'direct link');await snap(pg);await pg.wait_for_timeout(9000);print('loaded later',await pg.evaluate("Object.keys(__home.sets)"));await pg.tap('#logo');await pg.wait_for_timeout(4000);await st(pg,'logo from direct link');await snap(pg);await b.close()
  w=250;h=int(I[0].height*w/I[0].width);S=Image.new('RGB',(8*(w+6),-(-len(I)//8)*(h+6)),(90,90,90))
  for i,im in enumerate(I):S.paste(im.resize((w,h),Image.LANCZOS),((i%8)*(w+6),(i//8)*(h+6)))
  S.save(sys.argv[1],quality=86);print(S.size)
asyncio.run(main())
