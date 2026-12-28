import asyncio,re,sys
from playwright.async_api import async_playwright
NM='/home/claude/work/plan/node_modules/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=await b.new_page(viewport={'width':2048,'height':1024})
    pg.on('pageerror',lambda e:print('ERR',str(e)[:1500]));pg.on('console',lambda m:print(m.type,m.text[:2500]) if m.type in('error','warning') and 'GPU stall' not in m.text else None)
    async def cdn(r):
      f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    await pg.route('https://cdn.jsdelivr.net/**',cdn);await pg.goto('http://localhost:8150/dev-tex.html');await pg.wait_for_function('window.ok',timeout=60000);print(await pg.evaluate('ms'));await pg.screenshot(path='/tmp/t1.jpg',type='jpeg',quality=90)
    await pg.evaluate("show('waves')");await pg.screenshot(path='/tmp/t2.jpg',type='jpeg',quality=88);await b.close()
asyncio.run(main())
