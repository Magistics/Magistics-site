import asyncio,json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=await b.new_page();pg.on('console',lambda m:print(m.text[:120]) if '_' in m.text and len(m.text)<60 or 'NO FACE' in m.text else None);pg.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    await pg.goto('http://localhost:8172/many.html');await pg.wait_for_function('window.done',timeout=300000);json.dump(await pg.evaluate('window.O'),open('/tmp/ft/team/faces.json','w'));await b.close()
asyncio.run(main())
