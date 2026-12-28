# The ten dummy pictures of Spotlight, until real works come in: python make/dummy.py  (in the folder that holds make and site, with the site served on port 8150)
import asyncio,io
from playwright.async_api import async_playwright
from PIL import Image
# ground, words. Eight upright pictures, a square one and a wide one, because real works come in every shape
TONE=[('#ecebe8','#0b0b0c'),('#1d1d20','#ffffff'),('#d11f2a','#ffffff'),('#a9a8a6','#0b0b0c')];SHAPE={2:(900,900),7:(1000,800)}
PAGE='''<style>@font-face{font-family:A;src:url(/fonts/anek.woff2);font-weight:100 800;font-stretch:75%% 125%%}*{margin:0;box-sizing:border-box}body{width:%dpx;height:%dpx;background:%s;color:%s;font-family:A;padding:64px;display:flex;flex-direction:column;justify-content:flex-end;gap:44px;overflow:hidden}
p{font-size:96px;line-height:.95;font-weight:600;font-stretch:100%%}b{font-size:%dpx;line-height:.72;font-weight:600;font-stretch:100%%;letter-spacing:-.03em;margin-bottom:-6px}</style><p>Dummy<br>work</p><b>%d</b>'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();g=await b.new_page()
    for i in range(1,11):
      w,h=SHAPE.get(i,(800,1000));bg,fg=TONE[(i-1)%4]
      await g.set_viewport_size({'width':w,'height':h});await g.goto('http://localhost:8150/fonts/');await g.set_content(PAGE%(w,h,bg,fg,h*.56,i));await g.evaluate('document.fonts.ready')
      Image.open(io.BytesIO(await g.screenshot())).convert('RGB').save(f'site/img/dummy-{i}.webp',quality=88,method=6)
    await b.close()
asyncio.run(main())
