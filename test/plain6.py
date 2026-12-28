# plain6.py out.jpg conduct|privacy|report|events...: a page with less motion, without WebGL, with the 3D library missing, and without any script
import asyncio,io,sys
from playwright.async_api import async_playwright
from PIL import Image
GL=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
async def main():
  I=[];PG=sys.argv[2];PART={'report':'conduct','yours':'privacy'}.get(PG,PG)
  async with async_playwright() as p:
    for name,args,ok,hash,vp,o in(('less motion',GL,1,'#'+PG,(412,760),{'reduced_motion':'reduce'}),('no webgl',['--disable-gpu','--disable-3d-apis'],1,'#'+PG,(412,760),{}),('no webgl, from the footer',['--disable-gpu','--disable-3d-apis'],1,'',(412,760),{}),('library missing',GL,0,'#'+PG,(412,760),{}),('library missing, from the footer',GL,0,'',(412,760),{}),('no script',GL,1,'',(412,760),{'java_script_enabled':False}),('laptop, less motion',GL,1,'#'+PG,(1280,720),{'reduced_motion':'reduce'})):
      b=await p.chromium.launch(args=args);c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},**o);pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append('ERR '+str(e)[:300]));pg.on('console',lambda m:E.append(m.type+' '+m.text[:120]) if m.type=='error' else None)
      if not ok:await pg.route('**/js/three/**',lambda r:r.abort())
      await pg.goto('http://localhost:8150/index.html'+hash);js=o.get('java_script_enabled',True)
      if js:
        await pg.wait_for_function("document.documentElement.classList.contains('flat')",timeout=40000);await pg.wait_for_timeout(2600)
        if not hash:await pg.locator('footer a[data-page='+PART+']').last.click();await pg.wait_for_timeout(2600)
        print('%-34s'%name,E[:2],await pg.evaluate("[document.title,[...document.querySelectorAll('main')].filter(m=>!m.hidden).map(m=>m.id).join(),Math.round(scrollY),document.documentElement.scrollWidth,innerWidth,document.documentElement.className,[...document.querySelectorAll('.bars .bar,h1 .bar')].map(e=>getComputedStyle(e).getPropertyValue('--b')).join(' ')]"))
        n=await pg.evaluate("Math.ceil(document.documentElement.scrollHeight/innerHeight)")
        for i in range(n):await pg.evaluate("i=>scrollTo(0,i*innerHeight)",i);await pg.wait_for_timeout(60)
        await pg.evaluate("scrollTo(0,0)");await pg.wait_for_timeout(300)
      else:print('%-34s'%name,E[:2],'height in screens',await pg.evaluate("0") if 0 else '')
      if not js:
        im=Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=80,full_page=True)));H=im.height;print('   no script: whole page',im.size);el=await pg.query_selector('#m-'+PART);im=Image.open(io.BytesIO(await el.screenshot(type='jpeg',quality=85)))
        I.append(im)
      else:I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85,full_page=True))))
      await b.close()
  W=[215]*6+[600];hs=[int(i.height*w/i.width) for i,w in zip(I,W)];S=Image.new('RGB',(sum(W)+8*len(W),min(2000,max(hs))),(90,90,90));x=0
  for i,w,h in zip(I,W,hs):S.paste(i.resize((w,h),Image.LANCZOS),(x,0));x+=w+8
  S.save(sys.argv[1],quality=88);print(S.size,hs)
asyncio.run(main())
