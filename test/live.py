# live.py: the real page with its own clock, scrolled down to the footer and back like a person does it. Prints how sharp it draws each scene and any error
import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=await b.new_context(viewport={'width':360,'height':700},device_scale_factor=3,has_touch=True,is_mobile=True);g=await c.new_page()
    g.on('pageerror',lambda e:print('ERR',str(e)[:600]));g.on('console',lambda m:print(m.type,m.text[:300]) if m.type=='error' else None)
    for page in('','community/spotlight','conduct','about'):
      await g.goto('http://localhost:8150/index.html'+('#'+page if page else ''));await g.reload();await g.wait_for_function("!document.documentElement.classList.contains('loading')&&!document.querySelector('#load')",timeout=120000);await g.wait_for_timeout(2500)
      Q="()=>[document.querySelector('#c').width,!!(__home.live===__home.end),__home.sets.foot?+__home.sets.foot.on[8].toFixed(3):-1,document.querySelector('#foot').classList.contains('on')]"
      print(page or 'home','top',await g.evaluate(Q));await g.evaluate("scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'})")
      for i in range(16):await g.wait_for_timeout(1000)
      print('  end',await g.evaluate(Q));await g.screenshot(path='/tmp/s/live_%s.png'%(page.split('/')[-1] or 'home'),timeout=120000)
      await g.evaluate("scrollBy({top:-innerHeight*2.2,behavior:'instant'})");await g.wait_for_timeout(2500);print('  back',await g.evaluate(Q))
    await b.close()
asyncio.run(main())
