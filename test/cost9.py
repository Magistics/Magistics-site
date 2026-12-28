# cost9.py: how long one picture takes here (no graphics card), scene by scene, so the new parts can be compared with the old ones
import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=await b.new_context(viewport={'width':412,'height':760},has_touch=True,is_mobile=True);g=await c.new_page()
    await g.add_init_script("window.__raf=requestAnimationFrame.bind(window);window.__stop=false;window.requestAnimationFrame=f=>window.__stop?0:window.__raf(f)")
    await g.goto('http://localhost:8150/index.html#about');await g.wait_for_function("window.__home&&__home.sets.foot&&__home.sets.film&&__home.sets.first&&__home.sets.film.lived&&__home.sets.foot.lived&&!document.querySelector('#load')",timeout=200000);await g.evaluate("window.__stop=true;__home.q=1")
    print(await g.evaluate('''async()=>{const P=__home,gl=P.stage.r.getContext(),px=new Uint8Array(4),N=34.22,R={};const t=async(n,S,p)=>{for(let i=0;i<14;i++)S.update(p,2+i*.05,.05);await new Promise(r=>setTimeout(r,500));for(let i=0;i<14;i++)S.update(p,2+i*.05,.05);P.stage.draw(S,1);const L=[];for(let i=0;i<4;i++){const a=performance.now();S.update(p,3,.016);P.stage.draw(S,3);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);L.push(performance.now()-a)}L.sort((a,b)=>a-b);const m=P.stage.r.info;R[n]=[Math.round(L[1])+' ms',m.render.triangles,m.render.calls,m.memory.textures]};
      await t('home start',P.sets.film,0);await t('home end',P.sets.film,.97);await t('about 2026',P.sets.first,3.2/N);await t('about crowd back',P.sets.first,23.4/N);await t('about 2023',P.sets.first,14/N);await t('his face',P.sets.first,19.2/N);await t('team row',P.sets.first,24.95/N);await t('one face',P.sets.first,27/N);await t('wall',P.sets.first,31.7/N);await t('about end',P.sets.first,1);await t('footer',P.sets.foot,.5);await t('footer end',P.sets.foot,1);return JSON.stringify(R,null,1)}'''));await b.close()
asyncio.run(main())
