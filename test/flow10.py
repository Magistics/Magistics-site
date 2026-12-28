# flow10.py: the team and the end of every page, used like a visitor does, with everything running
import asyncio,time
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=await b.new_context(viewport={'width':300,'height':560},has_touch=True,is_mobile=True);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append('ERR '+str(e)[:400]));g.on('console',lambda m:E.append(m.type+' '+m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'KHR_par' not in m.text else None)
    async def ready(id):await g.wait_for_function("id=>window.__home&&__home.at===id&&!document.querySelector('#load')&&document.querySelector('#gate').hasAttribute('hidden')",arg=id,timeout=90000)
    async def st():return await g.evaluate("(()=>{const s=__home.sets.first,e=__home.end;return{at:__home.at,live:__home.live?.n,who:s?.cur,lit:+(s?.lit??0).toFixed(2),name:document.querySelector('.one').innerText.replace(/\\s+/g,' ').trim(),on:document.querySelector('.one').classList.contains('on'),dot:[...document.querySelectorAll('.dots button')].findIndex(b=>b.classList.contains('on')),s:+e.s.toFixed(2),foot:e.e.classList.contains('on'),hash:location.hash,y:Math.round(scrollY)}})()")
    await g.goto('http://localhost:8150/#team');await ready('about');await g.wait_for_timeout(2500);print('#team        ',await st())
    await g.evaluate("scrollBy({top:800,behavior:'smooth'})");await g.wait_for_timeout(6000);print('scrolled     ',await st())
    await g.locator('.dots button').nth(7).click();await g.wait_for_timeout(7000);print('lamp 8       ',await st())
    await g.locator('.dots button').nth(3).focus();await g.keyboard.press('Enter');await g.wait_for_timeout(7000);print('key, lamp 4  ',await st())
    await g.evaluate("(()=>{const f=__home.films.find(f=>f.n=='first'),N=parseFloat(f.e.style.getPropertyValue('--n'));scrollTo({top:f.top+f.len*(N-3.5+.95)/N,behavior:'instant'})})()");await g.wait_for_timeout(5000);print('wall on      ',await g.evaluate("[document.querySelector('.wall').classList.contains('on'),getComputedStyle(document.querySelector('.wall')).opacity,getComputedStyle(document.querySelector('#crew li:last-child'),'::after').opacity]"))
    await g.locator('#crew li').nth(9).click();await g.wait_for_timeout(8000);print('tap on a face',await st())
    await g.evaluate("scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'})");await g.wait_for_timeout(9000);print('end          ',await st(),await g.evaluate("[...document.querySelectorAll('main .t.on')].map(e=>e.className+e.innerText.slice(0,20))"))
    for sel,id in(('#foot a[data-page=events]','events'),('#foot a[data-page=privacy]','privacy'),('#foot a[data-page=about]','about'),('#foot a[data-page=spotlight]','spotlight')):
      await g.evaluate("scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'})");await g.wait_for_timeout(3500);await g.locator(sel).click();await ready(id);await g.wait_for_timeout(1200);print('footer to    ',await st(),'words' if await g.evaluate("document.documentElement.classList.contains('words')") else '')
    await g.go_back();await ready('about');await g.wait_for_timeout(1500);print('back         ',await st())
    print(E[:8]);await b.close()
asyncio.run(main())
