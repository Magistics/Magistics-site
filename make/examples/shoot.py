# Turns works.html into the ten pictures in site/img. The four renders come from scenes.py and lie in the folder renders. python shoot.py ../../site/img
import asyncio,io,sys,os
from playwright.async_api import async_playwright
from PIL import Image
O=sys.argv[1];H=os.path.abspath(os.path.join(os.path.dirname(__file__),'works.html'))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_page(viewport={'width':2600,'height':1400});c.on('pageerror',lambda e:print('ERR',str(e)[:300]));await c.goto('file://'+H);await c.wait_for_function('window.ready');await c.wait_for_timeout(600)
    for n in('poster','cover','app','cloth','story','fog','chair','pots','rover','island'):
      im=Image.open(io.BytesIO(await c.locator('#'+n).screenshot(type='png'))).convert('RGB');f=f'{O}/ex-{n}.webp';im.save(f,quality=58 if n=='cloth' else 84,method=6);print(n,im.size,os.path.getsize(f)//1024,'KB')
    await b.close()
asyncio.run(main())
