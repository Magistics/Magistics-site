# flow.py: someone uses the page for real: scrolls, taps a stone, goes back, opens the menu, turns sound on. Prints every error and the state after each step.
import asyncio,io,re,sys,time
from playwright.async_api import async_playwright
from PIL import Image
NM='/home/claude/work/plan/node_modules/'
async def main():
  I=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':412,'height':760},has_touch=True,is_mobile=True);pg=await c.new_page();E=[]
    pg.on('pageerror',lambda e:print('ERR',str(e)[:900]));pg.on('console',lambda m:print(m.type,m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text else None);pg.on('requestfailed',lambda r:print('failed',r.url));sizes={}
    async def resp(r):
      try:sizes[r.url.split('/')[-1]]=len(await r.body())
      except Exception:pass
    pg.on('response',resp)
    async def cdn(r):
      f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    await pg.route('https://cdn.jsdelivr.net/**',cdn);t=time.time();await pg.goto('http://localhost:8150/index.html');await pg.wait_for_function("window.__home&&!document.querySelector('#load')",timeout=60000);print('open after %.1f s'%(time.time()-t))
    async def st(n):print('%-14s'%n,await pg.evaluate("(()=>{const P=__home;return[Math.round(scrollY),P.live&&P.live.n,P.live&&+P.live.p.toFixed(3),document.querySelector('#c').classList.contains('on'),[...document.querySelectorAll('.t.on')].map(e=>e.querySelector('.h').textContent.trim()).join('|'),location.hash,document.documentElement.className,document.querySelector('#fps').textContent]})()"))
    async def snap():I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85,timeout=60000))))
    async def to(sel_js,steps=14):
      y0=await pg.evaluate('scrollY');y1=await pg.evaluate(sel_js)
      for i in range(1,steps+1):await pg.evaluate('y=>scrollTo(0,y)',y0+(y1-y0)*i/steps);await pg.wait_for_timeout(110)
      await pg.wait_for_timeout(1300)
    F="(n,k)=>{const f=__home.films.find(f=>f.n==n);return f.top+f.len*k}"
    await st('start');await pg.tap('#snd');await pg.wait_for_timeout(500);print('sound',await pg.evaluate("document.querySelector('#snd').textContent"))
    for n,k in(('film',.21),('film',.38),('film',.68),('film',1)):await to(f"({F})('{n}',{k})");await st(f'{n} {k}');await snap()
    await to("document.querySelector('#say').offsetTop");await st('say');await snap()
    for k in(0,.22,.58):await to(f"({F})('doors',{k})");await st(f'doors {k}');await snap()
    # tap the stone that is in front
    xy=await pg.evaluate("(async()=>{const{outline}=await import('./js/stone.js');const d=__home.sets.doors,o=outline(d.S[d.who],__home.stage);let x=0,y=0;const T=[0,1,2].map(i=>o[i]);return[d.who,o,T]})()");print('in front',xy[0]);
    pts=xy[1];
    import random
    def inside(x,y):
      c=False;j=len(pts)-1
      for i in range(len(pts)):
        if (pts[i][1]>y)!=(pts[j][1]>y) and x<(pts[j][0]-pts[i][0])*(y-pts[i][1])/(pts[j][1]-pts[i][1])+pts[i][0]:c=not c
        j=i
      return c
    for _ in range(5000):
      x,y=random.uniform(20,390),random.uniform(90,420)
      if inside(x,y):break
    await pg.touchscreen.tap(x,y);await pg.wait_for_timeout(3600);await st('tapped stone');await snap()
    await pg.go_back();await pg.wait_for_timeout(3200);await st('back');await snap()
    await pg.tap('#mb');await pg.wait_for_timeout(1500);await snap();await pg.tap('#menu .map a[data-page=events]');await pg.wait_for_timeout(3600);await st('menu, events');await snap();await pg.tap('#p-events a[data-page=\"\"]');await pg.wait_for_timeout(3200);await st('back to home');await snap()
    await to(f"({F})('doors',1)");await st('doors 1');await snap();await to("document.documentElement.scrollHeight");await st('end');await snap()
    await pg.tap('#logo');await pg.wait_for_timeout(3600);await st('logo');await snap()
    await pg.evaluate("for(let i=0;i<5;i++)document.querySelector('#logo').click()")
    await pg.wait_for_timeout(1500);print('fps shown',await pg.evaluate("[document.querySelector('#fps').hidden,document.querySelector('#fps').textContent]"));print('bytes',sum(sizes.values()),sorted(sizes.items(),key=lambda x:-x[1])[:9]);await b.close()
  w=250;h=int(I[0].height*w/I[0].width);S=Image.new('RGB',(8*(w+6),-(-len(I)//8)*(h+6)),(90,90,90))
  for i,im in enumerate(I):S.paste(im.resize((w,h),Image.LANCZOS),((i%8)*(w+6),(i//8)*(h+6)))
  S.save(sys.argv[1],quality=86);print(S.size)
asyncio.run(main())
