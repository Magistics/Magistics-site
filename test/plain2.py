# plain2.py out.jpg: the Partners page with less motion, without WebGL, without the 3D library, and without any script
import asyncio,io,re,sys,time
from playwright.async_api import async_playwright
from PIL import Image
NM='/home/claude/work/plan/node_modules/';GL=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
async def main():
  I=[]
  async with async_playwright() as p:
    for name,args,cdnok,hash,vp,o in(('less motion',GL,1,'#partners',(412,760),{'reduced_motion':'reduce'}),('no webgl, from the menu',['--disable-gpu','--disable-3d-apis'],1,'',(412,760),{}),('library blocked',GL,0,'#partners',(412,760),{}),('no script',GL,1,'',(412,760),{'java_script_enabled':False}),('laptop, less motion',GL,1,'#partners',(1280,720),{'reduced_motion':'reduce'})):
      b=await p.chromium.launch(args=args);c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},**o);pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append('ERR '+str(e)[:300]));pg.on('console',lambda m:E.append(m.type+' '+m.text[:120]) if m.type=='error' else None)
      async def cdn(r):
        if not cdnok:return await r.abort()
        f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
      await pg.route('https://cdn.jsdelivr.net/**',cdn);await pg.goto('http://localhost:8150/index.html'+hash);js=o.get('java_script_enabled',True)
      if js:
        await pg.wait_for_function("document.documentElement.classList.contains('flat')",timeout=40000)
        if not hash:await pg.click('#mb');await pg.wait_for_timeout(900);await pg.click('#menu .big a[data-page=partners]');await pg.wait_for_timeout(500)
        print(name,E[:3],await pg.evaluate("[document.title,document.querySelector('#m-partners').hidden,document.querySelector('#home').hidden,document.documentElement.scrollWidth,innerWidth]"))
        n=await pg.evaluate("Math.ceil(document.documentElement.scrollHeight/innerHeight)")
        for i in range(n):await pg.evaluate("i=>scrollTo(0,i*innerHeight)",i);await pg.wait_for_timeout(140)
        await pg.evaluate("scrollTo(0,0)");await pg.wait_for_timeout(400)
      else:print(name,E[:3])
      I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85,full_page=True))));await b.close()
  W=[190,190,190,120,520];hs=[int(i.height*w/i.width) for i,w in zip(I,W)];S=Image.new('RGB',(sum(W)+8*len(W),min(1900,max(hs))),(90,90,90));x=0
  for i,w,h in zip(I,W,hs):S.paste(i.resize((w,h),Image.LANCZOS),(x,0));x+=w+8
  S.save(sys.argv[1],quality=86);print(S.size,hs)
asyncio.run(main())
