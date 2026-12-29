# roam.py [W H] : a restless visitor on the full version. Opens every page through menu, links and back, turns the phone, reloads, goes offline for a moment. Prints every error, every failed file, every empty picture and every page that did not open
import asyncio,sys
from playwright.async_api import async_playwright
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else(360,640)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=await b.new_context(viewport={'width':W,'height':H},has_touch=W<800,is_mobile=W<800);g=await c.new_page();E=[]
    g.on('pageerror',lambda e:E.append('ERROR '+str(e)[:160]));g.on('console',lambda m:m.type in('error','warning') and not 'GPU stall' in m.text and not 'GL Driver' in m.text and E.append(m.type+' '+m.text[:160]));g.on('response',lambda r:r.status>=400 and E.append(f'{r.status} {r.url}'))
    async def settle():
      await g.wait_for_function("window.__home&&!document.querySelector('#load')&&document.querySelector('#gate').hasAttribute('hidden')",timeout=60000);await g.wait_for_timeout(500)
    async def say(n,want=None):
      r=await g.evaluate("()=>({at:__home.at,cls:document.documentElement.className,open:[...document.querySelectorAll('main:not([hidden])')].map(m=>m.id||'home').join(),y:Math.round(scrollY),live:__home.live&&__home.live.n,scene:!!(__home.live&&(__home.sets[__home.live.n])),hole:[...document.images].filter(i=>i.offsetParent&&i.complete&&!i.naturalWidth).length})")
      bad=(want is not None and r['at']!=want) or 'flat' in r['cls'] or r['hole'];print('BAD' if bad else 'ok ',n,r)
    await g.goto('http://localhost:8150/');await settle();await say('open','')
    for id in('events','community','spotlight','partners','about'):
      await g.click('#mb');await g.wait_for_timeout(900);await g.click(f'#menu .big a[data-page="{id}"]');await g.wait_for_timeout(700);await settle();await say('menu '+id,id)
      for k in(.3,.7,1):await g.evaluate("k=>scrollTo({top:(document.documentElement.scrollHeight-innerHeight)*k,behavior:'instant'})",k);await g.wait_for_timeout(700)
      await say('end of '+id,id)
    await g.go_back();await g.wait_for_timeout(700);await settle();await say('back','partners');await g.go_forward();await g.wait_for_timeout(700);await settle();await say('forward','about')
    await g.set_viewport_size({'width':H,'height':W});await g.wait_for_timeout(1500);await say('turned','about');await g.evaluate("scrollTo({top:12600,behavior:'instant'})");await g.wait_for_timeout(600);print('   moment',await g.evaluate("__home.films.find(f=>f.n=='first').t"));await g.set_viewport_size({'width':W,'height':H});await g.wait_for_timeout(1200);await say('turned back','about');print('   moment',await g.evaluate("__home.films.find(f=>f.n=='first').t"))
    await g.evaluate("document.querySelector('#foot a[data-page=conduct]').click()");await g.wait_for_timeout(700);await settle();await say('conduct','conduct');await g.evaluate("document.querySelector('#foot a[data-page=events]').click()");await g.wait_for_timeout(700);await settle();await say('footer events','events')
    await g.reload();await settle();await say('reload','events')
    await g.goto('http://localhost:8150/#team');await g.reload();await settle();await say('#team','about')
    await g.goto('http://localhost:8150/#evnts');await g.reload();await settle();await say('#evnts','lost')
    # two taps at once
    await g.evaluate("()=>{document.querySelector('#menu .big a[data-page=events]').click();document.querySelector('#menu .big a[data-page=partners]').click()}");await g.wait_for_timeout(1500);await settle();await say('two taps')
    await g.evaluate("(window.XX=__home.stage.r.getContext().getExtension('WEBGL_lose_context')).loseContext()");await g.wait_for_timeout(1500);r=await g.evaluate("document.documentElement.className");print('graphics taken away:',r);await g.evaluate("XX.restoreContext()");await g.wait_for_timeout(1500);await settle();print('given back:',await g.evaluate("document.documentElement.className"))
    print('\n'.join(dict.fromkeys(E)) or 'no errors');await b.close()
asyncio.run(main())
