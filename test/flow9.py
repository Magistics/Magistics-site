# flow9.py out.jpg: a visitor on the page for wrong links: a typed address, the scroll, tapping a stone, back, the preview link, a second wrong name, the mail
import asyncio,io,re,sys,time
from playwright.async_api import async_playwright
from PIL import Image
async def main():
  I=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=await b.new_context(viewport={'width':412,'height':760},has_touch=True,is_mobile=True);R=[]
    async def new(u,loader=False):
      pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:900]));pg.on('console',lambda m:print(m.type,m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text else None);pg.on('requestfailed',lambda r:print('failed',r.url));R.clear();pg.on('request',lambda r:R.append(r.url))
      t=time.time();await pg.goto('http://localhost:8160'+u)
      if loader:
        await pg.wait_for_function("window.__home&&!document.documentElement.classList.contains('loading')",timeout=60000)
        for i in range(7):await snap(pg);await pg.wait_for_timeout(260)
      await pg.wait_for_function("window.__home&&!document.querySelector('#load')",timeout=60000);print('open',u or '/','after %.1f s'%(time.time()-t));return pg
    async def st(pg,n):print('%-30s'%n,await pg.evaluate("(()=>{const P=__home,h=[...document.querySelectorAll('main:not([hidden]) .t.on h1,main:not([hidden]) .t.on h2')][0];return[Math.round(scrollY),P.at,P.live&&P.live.n,P.live&&+P.live.p.toFixed(3),document.querySelector('#c').classList.contains('on'),h&&h.textContent.trim(),location.hash,document.title,document.querySelector('[data-say]').textContent,P.sets.lost&&P.sets.lost.miss,document.activeElement.tagName,Object.keys(P.sets).join()]})()"))
    async def snap(pg):I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85,timeout=60000))))
    shut="document.querySelector('#gate').hasAttribute('hidden')"
    async def there(pg,at):await pg.wait_for_function("a=>__home.at==a",arg=at,timeout=60000);await pg.wait_for_function(shut,timeout=60000)
    async def walk(pg,n,q,k=16):
      a,b=await pg.evaluate("([n,q])=>{const f=__home.films.find(f=>f.n==n);return[scrollY,f.top+f.len*q]}",[n,q])
      for i in range(1,k+1):await pg.evaluate('y=>scrollTo(0,y)',a+(b-a)*i/k);await pg.wait_for_timeout(90)
      await pg.wait_for_function("q=>Math.abs(__home.live.p-q)<.004",arg=q,timeout=60000)
    pg=await new('/evnts',True);await pg.wait_for_function("__home.sets.lost&&Object.keys(__home.sets).length>7",timeout=120000);await st(pg,'typed /evnts');await snap(pg)
    for q in(.3,.5,.6,.68,.76,1):
      await walk(pg,'lost',q);await snap(pg)
    await st(pg,'the end');print('heard',await pg.evaluate("JSON.stringify(__home.sets.lost.heard)"))
    # tap the stone with PARTNERS on it
    q=await pg.evaluate("(()=>{const s=__home.sets.lost.S.partners;s.updateWorldMatrix(true,false);const v=new s.position.constructor(28,16,0).applyMatrix4(s.matrixWorld).project(__home.stage.cam);return[(v.x*.5+.5)*innerWidth,(.5-v.y*.5)*__home.stage.css[1]]})()");print('tap at',q);t=time.time();await pg.touchscreen.tap(*q)
    for i in range(3):await pg.wait_for_timeout(170);await snap(pg)
    await there(pg,'partners');print('   open after %.1f s'%(time.time()-t));await pg.wait_for_timeout(1500);await st(pg,'tapped the stone');await snap(pg)
    await pg.go_back();await there(pg,'lost');await pg.wait_for_timeout(900);await st(pg,'back');await snap(pg)
    await pg.evaluate("scrollTo(0,0)");await pg.wait_for_timeout(1500);await pg.tap('[data-near] .btn');await there(pg,'events');await pg.wait_for_timeout(1200);await st(pg,'red button: Open Events');await snap(pg)
    # another wrong name on the open site, then one more on the same page
    await pg.evaluate("location.hash='sponser'");await there(pg,'lost');await pg.wait_for_timeout(1500);await st(pg,'typed #sponser');await snap(pg);await pg.evaluate("location.hash='comunity'");await pg.wait_for_timeout(900);await st(pg,'typed #comunity');await snap(pg);await pg.evaluate("location.hash='contact'");await pg.wait_for_timeout(900);await st(pg,'typed #contact');print(await pg.evaluate("[document.querySelector('[data-near] .btn').href,document.querySelector('[data-near] .lnk').hidden]"));await snap(pg)
    await pg.tap('[data-near] .lnk');await there(pg,'');await pg.wait_for_timeout(1200);await st(pg,'Back to Home');await snap(pg);await pg.close()
    # the way he will see it: the small link at the very end of any page
    pg=await new('/');await pg.wait_for_timeout(500);await pg.evaluate("scrollTo(0,1e6)");await pg.wait_for_timeout(900);await snap(pg);await pg.tap('#try');await there(pg,'lost');await pg.wait_for_timeout(1500);await st(pg,'preview link');await snap(pg);await walk(pg,'lost',1,20);await pg.tap('.all a[data-page=spotlight]');await there(pg,'spotlight');await pg.wait_for_timeout(1500);await st(pg,'link: Spotlight');await snap(pg);await b.close()
  w=245;h=int(I[0].height*w/I[0].width);S=Image.new('RGB',(8*(w+6),-(-len(I)//8)*(h+6)),(90,90,90))
  for i,im in enumerate(I):S.paste(im.resize((w,h),Image.LANCZOS),((i%8)*(w+6),(i//8)*(h+6)))
  S.save(sys.argv[1],quality=88);print(S.size)
asyncio.run(main())
