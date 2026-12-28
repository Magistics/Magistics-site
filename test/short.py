# short.py outdir : the short version. Turns it on from the first screen, walks to other pages, reloads, and goes back to the full one
import asyncio,io,sys
from playwright.async_api import async_playwright
from PIL import Image
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for W,H in((360,660),(1366,650)):
      I=[];c=await b.new_context(viewport={'width':W,'height':H},has_touch=W<800,is_mobile=W<800);g=await c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:200]))
      ok=lambda:g.wait_for_function("window.__home&&!document.querySelector('#load')&&!document.documentElement.classList.contains('loading')",timeout=90000)
      async def snap():I.append(Image.open(io.BytesIO(await g.screenshot(type='jpeg',quality=85,timeout=90000))))
      cl=lambda:g.evaluate("[document.documentElement.className,document.querySelector('main:not([hidden])').id,scrollY,+(document.documentElement.scrollHeight/innerHeight).toFixed(1),document.querySelector('#act').innerText,document.querySelector('.ver').textContent]")
      await g.goto('http://localhost:8150/#events');await ok();await g.wait_for_timeout(2600);await snap()
      await g.click('main:not([hidden]) .ver');await g.wait_for_timeout(900);await snap();print(W,'on',await cl())
      await g.evaluate("scrollTo({top:innerHeight*1.4,behavior:'instant'})");await g.wait_for_timeout(700);await snap()
      await g.click('#mb');await g.wait_for_timeout(1500);await snap();await g.click('#menu .big a[data-page=partners]');await g.wait_for_timeout(1200);await snap();print(W,'partners',await cl())
      await g.reload();await ok();await g.wait_for_timeout(900);print(W,'after reload',await cl())
      await g.click('#mb');await g.wait_for_timeout(1200);await g.click('#menu .ver');await g.wait_for_timeout(500);await ok();await g.wait_for_timeout(2500);await snap();print(W,'full again',await cl())
      await g.click('#mb');await g.wait_for_timeout(1500);await snap()
      k=300/W if W<800 else 620/W;w,h=int(W*k),int(H*k);n=7 if W<800 else 3;S=Image.new('RGB',(n*(w+6),-(-len(I)//n)*(h+6)),(90,90,90))
      for i,x in enumerate(I):S.paste(x.resize((w,h),Image.LANCZOS),(i%n*(w+6),i//n*(h+6)))
      S.save(f'{sys.argv[1]}/short-{W}.jpg',quality=88);await c.close()
    await b.close()
asyncio.run(main())
