# plain7.py out.jpg: the page for wrong links with less motion, without WebGL, with the 3D library missing, and without any script
import asyncio,io,sys
from playwright.async_api import async_playwright
from PIL import Image
GL=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'];NO=['--disable-gpu','--disable-3d-apis']
async def main():
  I=[]
  async with async_playwright() as p:
    for name,args,ok,adr,vp,o in(('less motion',GL,1,'/evnts',(412,760),{'reduced_motion':'reduce'}),('no webgl',NO,1,'/merch',(412,760),{}),('no webgl, from the preview link',NO,1,'/',(412,760),{}),('library missing',GL,0,'/evnts',(412,760),{}),('no script',GL,1,'/evnts',(412,760),{'java_script_enabled':False}),('no script, laptop',GL,1,'/evnts',(1280,720),{'java_script_enabled':False}),('laptop, less motion',GL,1,'/abuot',(1280,720),{'reduced_motion':'reduce'})):
      b=await p.chromium.launch(args=args);c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},**o);pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append('ERR '+str(e)[:300]));pg.on('console',lambda m:E.append(m.type+' '+m.text[:120]) if m.type=='error' else None)
      if not ok:await pg.route('**/js/three/**',lambda r:r.abort())
      await pg.goto('http://localhost:8160'+adr)
      if o.get('java_script_enabled',True):
        await pg.wait_for_function("document.documentElement.classList.contains('flat')",timeout=40000);await pg.wait_for_timeout(2600)
        if adr=='/':await pg.locator('#try').click();await pg.wait_for_timeout(2600)
        print('%-34s'%name,E[:2],await pg.evaluate("[document.title,[...document.querySelectorAll('main')].filter(m=>!m.hidden).map(m=>m.id).join(),Math.round(scrollY),document.documentElement.scrollWidth,innerWidth,document.documentElement.className,document.querySelector('[data-say]').textContent,location.hash]"))
        n=await pg.evaluate("Math.ceil(document.documentElement.scrollHeight/innerHeight)")
        for i in range(n):await pg.evaluate("i=>scrollTo(0,i*innerHeight)",i);await pg.wait_for_timeout(60)
        await pg.evaluate("scrollTo(0,0)");await pg.wait_for_timeout(300)
      else:await pg.wait_for_timeout(1900);print('%-34s'%name,E[:2],pg.url)
      I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85,full_page=True))))
      await b.close()
  W=[230]*5+[480]*2;hs=[int(i.height*w/i.width) for i,w in zip(I,W)];S=Image.new('RGB',(sum(W)+8*len(W),min(2000,max(hs))),(90,90,90));x=0
  for i,w,h in zip(I,W,hs):S.paste(i.resize((w,h),Image.LANCZOS),(x,0));x+=w+8
  S.save(sys.argv[1],quality=88);print(S.size,hs)
asyncio.run(main())
