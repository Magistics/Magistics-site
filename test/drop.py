# drop.py [full|short] : weak network. The first request of every file fails (or only pictures and data: arg "soft"). Which files never arrive, which pictures stay empty?
import asyncio,sys
from playwright.async_api import async_playwright
short='short' in sys.argv;soft='soft' in sys.argv;PAGES=[x for x in sys.argv[1:] if x not in('short','full','soft')] or ['home','events','community','spotlight','partners','about']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for pg in PAGES:
      c=await b.new_context(viewport={'width':360,'height':640},has_touch=True,is_mobile=True);
      if short:await c.add_init_script("try{sessionStorage.short=1}catch(e){}")
      g=await c.new_page();failed={};came=set();errs=[]
      g.on('pageerror',lambda e:errs.append(str(e)[:120]))
      async def route(r):
        u=r.request.url.split('?')[0].replace('http://localhost:8150/','')
        if u in('','index.html') or soft and not u.startswith(('img/','data/')):return await r.continue_()
        if u not in failed:failed[u]=1;return await r.abort('connectionreset')
        failed[u]+=1;came.add(u);await r.continue_()
      await g.route('**/*',route);await g.goto('http://localhost:8150/'+('' if pg=='home' else '#'+pg))
      ok=True
      try:await g.wait_for_function("window.__home&&!document.querySelector('#load')&&!document.documentElement.classList.contains('loading')",timeout=60000)
      except Exception:ok=False
      mode=await g.evaluate("document.documentElement.className")
      if ok:
        n=await g.evaluate("document.documentElement.scrollHeight/innerHeight");i=0
        while i<n:await g.evaluate("i=>scrollTo({top:i*innerHeight,behavior:'instant'})",i);await g.wait_for_timeout(260 if short else 420);i+=.9 if short else 1.6
        await g.wait_for_timeout(6000)
      hole=await g.evaluate("[...document.images].filter(i=>i.offsetParent&&i.complete&&!i.naturalWidth&&i.getAttribute('src')).length")
      never=[u for u in failed if u not in came]
      print(f"{pg}: opened {ok}, class '{mode}', failed once {len(failed)}, never came {len(never)}, empty pictures {hole}");print('   ',never[:14],errs[:2]);await c.close()
    await b.close()
asyncio.run(main())
