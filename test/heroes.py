# heroes.py out.jpg WxH [y ...] : the first screens of the short version on all six pages, side by side. y: how far down, in screens
import asyncio,io,sys
from playwright.async_api import async_playwright
from PIL import Image
async def main():
  W,H=map(int,sys.argv[2].split('x'));Y=[float(y) for y in sys.argv[3:]] or [0]
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':W,'height':H},has_touch=W<800,is_mobile=W<800);await c.add_init_script("try{sessionStorage.short=1}catch(e){}");I=[]
    for pg in('','events','community','spotlight','partners','about'):
      g=await c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:200]));await g.goto('http://localhost:8150/'+(pg and '#'+pg));await g.wait_for_function("window.__home&&document.documentElement.classList.contains('short')&&!document.querySelector('#load')");await g.wait_for_timeout(3000)
      for y in Y:
        await g.evaluate("y=>scrollTo({top:y*innerHeight,behavior:'instant'})",y);await g.wait_for_timeout(500);I.append(Image.open(io.BytesIO(await g.screenshot(type='jpeg',quality=90))))
      await g.close()
    n=6 if W<800 else 2 if len(Y)==1 else len(Y);k=(330 if W<800 else 940)/W;w,h=int(W*k),int(H*k);S=Image.new('RGB',(n*(w+6),-(-len(I)//n)*(h+6)),(90,90,90))
    for i,x in enumerate(I):S.paste(x.resize((w,h),Image.LANCZOS),(i%n*(w+6),i//n*(h+6)))
    S.save(sys.argv[1],quality=88);await b.close()
asyncio.run(main())
