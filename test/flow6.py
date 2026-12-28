# flow6.py out.jpg: a visitor on the About page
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
      pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:900]));pg.on('console',lambda m:print(m.type,m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text else None);pg.on('requestfailed',lambda r:print('failed',r.url));await pg.route('https://cdn.jsdelivr.net/**',cdn)
      t=time.time();await pg.goto('http://localhost:8150/index.html'+u);await pg.wait_for_function("window.__home&&!document.querySelector('#load')",timeout=60000);print('open',u or '/','after %.1f s'%(time.time()-t));return pg
    async def st(pg,n):print('%-24s'%n,await pg.evaluate("(()=>{const P=__home;return[Math.round(scrollY),P.at,P.page,P.live&&P.live.n,P.live&&+P.live.p.toFixed(3),document.querySelector('#c').classList.contains('on'),[...document.querySelectorAll('.t.on')].map(e=>(e.querySelector('h1,h2,.num')||e).textContent.trim()).join('|'),location.hash,document.title,document.documentElement.className]})()"))
    async def snap(pg):I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85,timeout=60000))))
    async def to(pg,js,steps=10):
      y0=await pg.evaluate('scrollY');y1=await pg.evaluate(js)
      for i in range(1,steps+1):await pg.evaluate('y=>scrollTo(0,y)',y0+(y1-y0)*i/steps);await pg.wait_for_timeout(110)
      await pg.wait_for_timeout(1500)
    F="(n,k)=>{const f=__home.films.find(f=>f.n==n);return f.top+f.len*k}";shut="document.querySelector('#gate').hasAttribute('hidden')"
    async def tapin(pg,js):
      pts=await pg.evaluate(js)
      def inside(x,y):
        c=False;j=len(pts)-1
        for i in range(len(pts)):
          if (pts[i][1]>y)!=(pts[j][1]>y) and x<(pts[j][0]-pts[i][0])*(y-pts[i][1])/(pts[j][1]-pts[i][1])+pts[i][0]:c=not c
          j=i
        return c
      random.seed(3)
      for _ in range(9000):
        x,y=random.uniform(20,390),random.uniform(90,430)
        if inside(x,y):break
      await pg.touchscreen.tap(x,y)
    pg=await new('')
    # which moment of the doors scene has the About stone in front
    for k in(.70,.74,.78,.82):
      await to(pg,f"({F})('doors',{k})",6);who=await pg.evaluate("__home.sets.doors.who")
      if who=='about':break
    print('in front:',who,'at',k);await st(pg,'home, about stone');await snap(pg)
    t=time.time();await tapin(pg,"(async()=>{const{outline}=await import('./js/stone.js');const d=__home.sets.doors;return outline(d.S.about,__home.stage)})()");await pg.wait_for_function("__home.at=='about'",timeout=60000);await pg.wait_for_function(shut,timeout=60000);print('open after %.1f s'%(time.time()-t));await pg.wait_for_timeout(1500);await st(pg,'about opened');await snap(pg)
    for u in(2.7,4.0,4.8,7.1,9.0,10.7,13.8,15.0,16.6,17.5,19.1):await to(pg,f"({F})('first',{u/26.5})",14);await st(pg,f'about {u}');await snap(pg)
    print('own site link',await pg.evaluate("document.querySelector('#first .t.on .lnk')?.href"))
    # a finger on his face: the lamp follows
    a=await pg.evaluate("__home.sets.first.S[4].u.uMw.value.toArray()");await pg.evaluate("()=>{const o=new Touch({identifier:1,target:document.body,clientX:330,clientY:200});dispatchEvent(new TouchEvent('touchstart',{touches:[o],changedTouches:[o]}))}");await pg.wait_for_timeout(1400);print('lamp',[round(x,2) for x in a],'->',[round(x,2) for x in await pg.evaluate("__home.sets.first.S[4].u.uMw.value.toArray()")]);await snap(pg);await pg.evaluate("dispatchEvent(new TouchEvent('touchend',{touches:[],changedTouches:[]}))")
    for u in(20.8,21.6,22.3,23.4,24.6,26.5):await to(pg,f"({F})('first',{u/26.5})",14);await st(pg,f'about {u}');await snap(pg)
    print('heard',await pg.evaluate("JSON.stringify(__home.sets.first.heard)"),'links',await pg.evaluate("[...document.querySelectorAll('#first .t.on a')].map(a=>a.textContent+' '+a.getAttribute('href'))"))
    await pg.tap('#first .t.on a[data-page=events]');await pg.wait_for_function("__home.at=='events'",timeout=60000);await pg.wait_for_function(shut,timeout=60000);await pg.wait_for_timeout(1500);await st(pg,'see our events');await pg.go_back();await pg.wait_for_function("__home.at=='about'");await pg.wait_for_function(shut);await pg.wait_for_timeout(2200);await st(pg,'back');await snap(pg)
    await pg.tap('#mb');await pg.wait_for_timeout(1300);await snap(pg);await pg.tap('#menu .big a[data-page=about]');await pg.wait_for_timeout(2500);await st(pg,'menu, about again')
    await to(pg,"document.documentElement.scrollHeight",16);await st(pg,'footer');await snap(pg);await pg.tap('footer a[data-page=community]');await pg.wait_for_function("__home.at=='community'",timeout=60000);await pg.wait_for_timeout(2500);await st(pg,'footer, community');await pg.close()
    pg=await new('#about');await pg.wait_for_timeout(1500);await st(pg,'direct link');await snap(pg);await to(pg,f"({F})('first',{23.9/26.5})",30);await snap(pg);print('scenes',await pg.evaluate("Object.keys(__home.sets)"));await pg.wait_for_timeout(9000);print('loaded later',await pg.evaluate("Object.keys(__home.sets)"));await b.close()
  w=250;h=int(I[0].height*w/I[0].width);S=Image.new('RGB',(8*(w+6),-(-len(I)//8)*(h+6)),(90,90,90))
  for i,im in enumerate(I):S.paste(im.resize((w,h),Image.LANCZOS),((i%8)*(w+6),(i//8)*(h+6)))
  S.save(sys.argv[1],quality=86);print(S.size)
asyncio.run(main())
