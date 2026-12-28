# Community and Spotlight with the sound on: no errors, strings under a finger, a rumble while the stone rises, one note for every thing the lights draw
import asyncio,re
from playwright.async_api import async_playwright
NM='/home/claude/work/plan/node_modules/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    for page,film in(('community','lift'),('spotlight','spot')):
      c=await b.new_context(viewport={'width':360,'height':640},has_touch=True,is_mobile=True);pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:600]));pg.on('console',lambda m:print(m.type,m.text[:300]) if m.type=='error' else None)
      async def cdn(r):
        f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
      await pg.route('https://cdn.jsdelivr.net/**',cdn);await pg.goto('http://localhost:8150/index.html#'+page);await pg.wait_for_function("window.__home&&!document.querySelector('#load')",timeout=60000);await pg.tap('#snd');await pg.wait_for_timeout(300);print(page,await pg.evaluate("document.querySelector('#snd').textContent"))
      out=[]
      for i in range(61):
        await pg.evaluate("([k,n])=>{const f=__home.films.find(f=>f.n==n);scrollTo(0,f.top+f.len*k)}",[i/60,film])
        if film=='lift' and .62<i/60<.69:await pg.evaluate("i=>{const o=new Touch({identifier:1,target:document.body,clientX:60+(i*70)%240,clientY:200});dispatchEvent(new TouchEvent('touchmove',{touches:[o],changedTouches:[o]}))}",i)
        await pg.wait_for_timeout(260);out.append(await pg.evaluate("n=>{const h=__home.sets[n].heard;return[+__home.live.p.toFixed(2),h.name,+__home.sets[n].rumble.toFixed(2),h.pluck,h.step]}",film))
      last=-1
      for p_,n,*_ in out:
        if n!=last:print('  thing',n,'at',p_);last=n
      print('  rumble',[(o[0],o[2]) for o in out if o[2]>.05][:8],'strings',out[-1][3],'steps',out[-1][4]);await c.close()
    await b.close()
asyncio.run(main())
