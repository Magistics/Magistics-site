# the Events page with the sound on: no errors, one note for every word, a rumble when the stone opens
import asyncio,re
from playwright.async_api import async_playwright
NM='/home/claude/work/plan/node_modules/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':360,'height':640},has_touch=True,is_mobile=True);pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:600]));pg.on('console',lambda m:print(m.type,m.text[:300]) if m.type=='error' else None)
    async def cdn(r):
      f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    await pg.route('https://cdn.jsdelivr.net/**',cdn);await pg.goto('http://localhost:8150/index.html#events');await pg.wait_for_function("window.__home&&!document.querySelector('#load')",timeout=60000);await pg.tap('#snd');await pg.wait_for_timeout(300);print(await pg.evaluate("document.querySelector('#snd').textContent"))
    out=[]
    for i in range(61):
      await pg.evaluate("k=>{const f=__home.films.find(f=>f.n=='day');scrollTo(0,f.top+f.len*k)}",i/60);await pg.wait_for_timeout(230);out.append(await pg.evaluate("[+__home.live.p.toFixed(2),__home.sets.day.heard.name,+__home.sets.day.rumble.toFixed(2)]"))
    last=-1
    for p_,n,r in out:
      if n!=last:print('word',n,'at',p_);last=n
    print('rumble',[(p_,r) for p_,n,r in out if r>.05]);await b.close()
asyncio.run(main())
