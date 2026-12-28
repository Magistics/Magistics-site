# plain9.py out.jpg: About and its end with less motion, without WebGL, with the 3D library missing, and without any script. Pictures from the team on
import asyncio,io,sys
from playwright.async_api import async_playwright
from PIL import Image
GL=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'];NO=['--disable-gpu','--disable-3d-apis']
def im0(b):
  # where the team starts without a script: found by the page itself is not possible, so by its share of the height
  im=Image.open(io.BytesIO(b));return int(im.height*float(sys.argv[2] if len(sys.argv)>2 else .5))
async def main():
  I=[]
  async with async_playwright() as p:
    for name,args,ok,adr,vp,o in(('less motion',GL,1,'#about',(412,760),{'reduced_motion':'reduce'}),('no webgl, #team',NO,1,'#team',(412,760),{}),('library missing',GL,0,'#about',(412,760),{}),('no script',GL,1,'#about',(412,760),{'java_script_enabled':False}),('laptop, less motion',GL,1,'#team',(1280,720),{'reduced_motion':'reduce'})):
      b=await p.chromium.launch(args=args);c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},**o);pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append('ERR '+str(e)[:300]));pg.on('console',lambda m:E.append(m.type+' '+m.text[:120]) if m.type=='error' else None)
      if not ok:await pg.route('**/js/three/**',lambda r:r.abort())
      await pg.goto('http://localhost:8150/'+adr);js=o.get('java_script_enabled',True)
      if js:
        await pg.wait_for_function("document.documentElement.classList.contains('flat')",timeout=40000);await pg.wait_for_timeout(1200);print('%-22s'%name,E[:2],await pg.evaluate("[[...document.querySelectorAll('main')].filter(m=>!m.hidden).map(m=>m.id).join(),Math.round(scrollY),document.documentElement.scrollWidth,innerWidth,document.documentElement.className,Math.round(document.querySelector('.wall').getBoundingClientRect().top)]"))
        n=await pg.evaluate("Math.ceil(document.documentElement.scrollHeight/innerHeight)")
        for i in range(n):await pg.evaluate("i=>scrollTo({top:i*innerHeight,behavior:'instant'})",i);await pg.wait_for_timeout(60)
        await pg.evaluate("scrollTo(0,0)");await pg.wait_for_timeout(300)
      else:await pg.wait_for_timeout(1500);NS=max(0,im0(await pg.screenshot(type='jpeg',quality=40,full_page=True)));print('%-22s'%name,E[:2])
      im=Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85,full_page=True)));y=0
      if js:y=await pg.evaluate("(()=>{const e=[...document.querySelectorAll('#first .shot')].find(e=>e.innerHTML.includes('first-team'));return e.getBoundingClientRect().top+scrollY})()")
      else:y=NS
      I.append(im.crop((0,int(y)-40,im.width,im.height)));await b.close()
  W=[300]*4+[560];hs=[int(i.height*w/i.width) for i,w in zip(I,W)];S=Image.new('RGB',(sum(W)+8*len(W),min(3200,max(hs))),(90,90,90));x=0
  for i,w,h in zip(I,W,hs):S.paste(i.resize((w,h),Image.LANCZOS),(x,0));x+=w+8
  S.save(sys.argv[1],quality=88);print(S.size,hs)
asyncio.run(main())
