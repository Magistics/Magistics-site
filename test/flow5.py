# flow5.py out.jpg [works]: a visitor on Community and Spotlight. With "works" the page gets four made up test works instead of the empty week.
import asyncio,io,re,sys,time,random,json
from playwright.async_api import async_playwright
from PIL import Image
NM='/home/claude/work/plan/node_modules/';WORKS=len(sys.argv)>2
async def main():
  I=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':412,'height':760},has_touch=True,is_mobile=True)
    async def cdn(r):
      f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    async def works(r):await r.fulfill(path='/home/claude/work/home/site/dev-works.json',headers={'content-type':'application/json'})
    async def new(u):
      pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:900]));pg.on('console',lambda m:print(m.type,m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text else None);pg.on('requestfailed',lambda r:print('failed',r.url));await pg.route('https://cdn.jsdelivr.net/**',cdn)
      if WORKS:await pg.route('**/data/spotlight.json',works)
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
    if not WORKS:
      pg=await new('');await to(pg,f"({F})('doors',.40)");await st(pg,'home, community stone');who=await pg.evaluate("__home.sets.doors.who");print('in front:',who)
      t=time.time();await tapin(pg,"(async()=>{const{outline}=await import('./js/stone.js');const d=__home.sets.doors;return outline(d.S.community,__home.stage)})()");await pg.wait_for_function("__home.at=='community'",timeout=60000);await pg.wait_for_function(shut,timeout=60000);print('open after %.1f s'%(time.time()-t));await pg.wait_for_timeout(1500);await st(pg,'community opened');await snap(pg)
      for k in(.125,.21,.28,.34,.40,.47,.58,.655):await to(pg,f"({F})('lift',{k})",12);await st(pg,f'lift {k}');await snap(pg)
      # a finger drawn across the light
      n0=await pg.evaluate("__home.sets.lift.heard.pluck")
      await pg.evaluate("""async()=>{const T=(t,x,y)=>{const o=new Touch({identifier:1,target:document.body,clientX:x,clientY:y});dispatchEvent(new TouchEvent(t,{touches:t=='touchend'?[]:[o],changedTouches:[o],bubbles:true}))};T('touchstart',60,240);for(let i=0;i<14;i++){T('touchmove',60+i*22,240+Math.sin(i)*20);await new Promise(r=>setTimeout(r,120))}}""");await snap(pg);print('strings played',await pg.evaluate("__home.sets.lift.heard.pluck")-n0);await pg.evaluate("dispatchEvent(new TouchEvent('touchend',{touches:[],changedTouches:[]}))")
      for k in(.74,.85):await to(pg,f"({F})('lift',{k})",12);await st(pg,f'lift {k}');await snap(pg)
      # the slab itself opens Spotlight
      t=time.time();await tapin(pg,"(async()=>{const{outline}=await import('./js/stone.js');return outline(__home.sets.lift.S.spotlight,__home.stage)})()");await pg.wait_for_function("__home.at=='spotlight'",timeout=60000);await pg.wait_for_function(shut,timeout=60000);print('spotlight open after %.1f s'%(time.time()-t));await pg.wait_for_timeout(1800);await st(pg,'spotlight opened');await snap(pg)
      for k in(.10,.195,.235,.27,.34,.41,.475,.54,.60,.705,.82,.90,1):await to(pg,f"({F})('spot',{k})",12);await st(pg,f'spot {k}');await snap(pg)
      print('mail',(await pg.evaluate("document.querySelector('#spot .btn').href"))[:200])
      await pg.go_back();await pg.wait_for_function(shut);await pg.wait_for_timeout(2600);await st(pg,'back to community');await to(pg,f"({F})('lift',1)",14);await st(pg,'lift 1');await snap(pg)
      print('light before',await pg.evaluate("localStorage.getItem('magistics-light')"));await pg.touchscreen.tap(206,300);await pg.wait_for_timeout(3500);print('light after',await pg.evaluate("localStorage.getItem('magistics-light')"));await snap(pg)
      await pg.tap('#mb');await pg.wait_for_timeout(1300);await snap(pg);await pg.tap('#menu .sub');await pg.wait_for_timeout(3800);await st(pg,'menu, spotlight');await to(pg,"document.documentElement.scrollHeight");await st(pg,'footer');await snap(pg)
      await pg.tap('footer a[data-page=conduct]');await pg.wait_for_timeout(2600);await st(pg,'conduct on top');await pg.go_back();await pg.wait_for_timeout(2600);await st(pg,'back to spotlight')
      await pg.tap('#logo');await pg.wait_for_timeout(3800);await st(pg,'logo');await to(pg,f"({F})('film',.10)");await snap(pg);await pg.close()
      pg=await new('#community');await to(pg,f"({F})('lift',1)",14);await pg.wait_for_timeout(1500);await st(pg,'direct, light is still on');await snap(pg);await pg.close()
    pg=await new('#spotlight');await pg.wait_for_timeout(1500);await st(pg,'direct spotlight');await snap(pg)
    if WORKS:
      print(await pg.evaluate("[getComputedStyle(document.querySelector('#spot')).getPropertyValue('--n'),[...document.querySelectorAll('#spot .t')].map(e=>(e.querySelector('h1,h2')||e).textContent.trim()),document.querySelector('.past')?.textContent.slice(0,120)]"));W=await pg.evaluate("__home.films.find(f=>f.n=='spot').x.map(x=>x.w.map(v=>+v.toFixed(3)))")
      for w in W[9:]:await to(pg,f"({F})('spot',{(min(w[2],1)+w[1])/2})",12);await st(pg,'spot %.3f'%((min(w[2],1)+w[1])/2));await snap(pg)
      await to(pg,"document.querySelector('.past').offsetTop-60");await snap(pg)
    print('scenes',await pg.evaluate("Object.keys(__home.sets)"));await pg.wait_for_timeout(14000);print('loaded later',await pg.evaluate("Object.keys(__home.sets)"));await b.close()
  w=250;h=int(I[0].height*w/I[0].width);S=Image.new('RGB',(8*(w+6),-(-len(I)//8)*(h+6)),(90,90,90))
  for i,im in enumerate(I):S.paste(im.resize((w,h),Image.LANCZOS),((i%8)*(w+6),(i//8)*(h+6)))
  S.save(sys.argv[1],quality=86);print(S.size)
asyncio.run(main())
