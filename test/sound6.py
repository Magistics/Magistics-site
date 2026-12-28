# About with the sound on: a deep thud when a layer lets go or lands, a splash when it goes into the water, a rumble while it moves, his steps
import asyncio,re
from playwright.async_api import async_playwright
NM='/home/claude/work/plan/node_modules/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    c=await b.new_context(viewport={'width':360,'height':640},has_touch=True,is_mobile=True);pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:600]));pg.on('console',lambda m:print(m.type,m.text[:300]) if m.type=='error' else None)
    async def cdn(r):
      f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    await pg.route('https://cdn.jsdelivr.net/**',cdn);await pg.goto('http://localhost:8150/index.html#about');await pg.wait_for_function("window.__home&&!document.querySelector('#load')",timeout=60000);await pg.tap('#snd');await pg.wait_for_timeout(300);print(await pg.evaluate("document.querySelector('#snd').textContent"))
    out=[]
    for i in range(121):
      await pg.evaluate("k=>{const f=__home.films.find(f=>f.n=='first');scrollTo(0,f.top+f.len*k)}",i/120);await pg.wait_for_timeout(210)
      out.append(await pg.evaluate("()=>{const s=__home.sets.first,h=s.heard;return[+(__home.live.p*26.5).toFixed(2),h.thud,h.crash,h.step,+s.rumble.toFixed(2),+s.heat.toFixed(2)]}"))
    a=out[0]
    for o in out[1:]:
      if o[1]!=a[1]:print('  thud  at',o[0],'x',o[1]-a[1])
      if o[2]!=a[2]:print('  crash at',o[0],'x',o[2]-a[2])
      a=o
    print('  steps',out[-1][3],'rumble at',[o[0] for o in out if o[4]>.25],'heat at',[o[0] for o in out if o[5]>.1]);await b.close()
asyncio.run(main())
