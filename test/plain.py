# plain.py out.jpg: the page with less motion, without WebGL, without the 3D library, and without any script
import asyncio,io,re,sys,time
from playwright.async_api import async_playwright
from PIL import Image
NM='/home/claude/work/plan/node_modules/'
async def main():
  I=[]
  async with async_playwright() as p:
    for name,args,o in(('less motion',['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],{'reduced_motion':'reduce'}),('no webgl',['--disable-gpu','--disable-3d-apis'],{}),('no library',['--disable-gpu'],{'cdn':False}),('no script',[],{'java_script_enabled':False}),('wide no webgl',['--disable-gpu','--disable-3d-apis'],{'wide':1})):
      b=await p.chromium.launch(args=args);cdnok=o.pop('cdn',True);w=o.pop('wide',0);c=await b.new_context(viewport={'width':1280,'height':720} if w else {'width':412,'height':760},**o);pg=await c.new_page();E=[]
      pg.on('pageerror',lambda e:E.append('ERR '+str(e)[:300]));pg.on('console',lambda m:E.append(m.type+' '+m.text[:160]) if m.type in('error','warning') else None)
      async def cdn(r):
        if not cdnok:return await r.abort()
        f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
      await pg.route('https://cdn.jsdelivr.net/**',cdn);t=time.time();await pg.goto('http://localhost:8150/index.html')
      if o.get('java_script_enabled',True):
        await pg.wait_for_function("document.documentElement.classList.contains('flat')",timeout=40000)
      print(name,'%.1f s'%(time.time()-t),E[:4])
      if o.get('java_script_enabled',True):
        await pg.evaluate("document.querySelectorAll('.still').forEach(i=>i.loading='eager')");await pg.wait_for_timeout(900)
      I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85,full_page=True))))
      if name=='no webgl':
        h=await pg.evaluate("document.documentElement.scrollWidth");print('width',h);await pg.click('#mb');await pg.wait_for_timeout(1200);I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85))));await pg.click('#menu .big a[data-page=about]');await pg.wait_for_timeout(500);I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85))));print('page',await pg.evaluate("[location.hash,document.querySelector('#page').hidden]"));await pg.go_back();await pg.wait_for_timeout(400);print('back',await pg.evaluate("[location.hash,document.querySelector('#page').hidden]"))
      await b.close()
  W=[min(i.width,300) if i.width<900 else 620 for i in I];hs=[int(i.height*w/i.width) for i,w in zip(I,W)];S=Image.new('RGB',(sum(W)+8*len(W),max(hs)),(90,90,90));x=0
  for i,w,h in zip(I,W,hs):S.paste(i.resize((w,h),Image.LANCZOS),(x,0));x+=w+8
  S.save(sys.argv[1],quality=86);print(S.size)
asyncio.run(main())
