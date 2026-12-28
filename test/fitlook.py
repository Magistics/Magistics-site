# fitlook.py outdir WxH page:where ...   real pictures (scene drawn) of pages at chosen places. where: a number = that caption of the film, foot, menu, or y=screens
import asyncio,io,sys
from playwright.async_api import async_playwright
from PIL import Image
async def main():
  out,s,*J=sys.argv[1:];W,H=map(int,s.split('x'));mob=H<450 or W<1025 and W!=1024
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);at=None;I=[]
    for j in J:
      page,wh=j.split(':')
      if page!=at:
        if at:await c.close()
        at=page;c=await b.new_context(viewport={'width':W,'height':H},has_touch=mob,is_mobile=mob);g=await c.new_page();g.on('pageerror',lambda e:print('ERR',s,j,str(e)[:300]))
        await g.add_init_script("window.__raf=requestAnimationFrame.bind(window);window.__stop=false;window.requestAnimationFrame=f=>window.__stop?0:window.__raf(f)")
        await g.goto('http://localhost:8150/'+('#'+page if page!='home' else ''));await g.wait_for_function("window.__home&&!document.querySelector('#load')&&!document.documentElement.classList.contains('loading')",timeout=150000)
        if page not in('conduct','privacy'):await g.wait_for_function("__home.films.filter(f=>!f.m.hidden).every(f=>__home.sets[f.n]&&__home.sets[f.n].lived)",timeout=200000)
        if any(x==page+':foot' for x in J):await g.wait_for_function('__home.sets.foot&&__home.sets.foot.lived',timeout=200000)
        await g.evaluate("window.__stop=true");await g.wait_for_timeout(200);await g.evaluate("q=>{__home.q=q;__home.intro=1}",1)
      await g.evaluate('''([wh,H])=>{const P=__home,D=document.documentElement;let y;if(wh=='foot')y=D.scrollHeight;else if(wh=='menu')y=scrollY;else if(wh.startsWith('y='))y=+wh.slice(2)*H;else{const[n,i]=wh.includes('.')?wh.split('.'):[null,wh],f=P.films.find(f=>!f.m.hidden&&(!n||f.n==n)),w=f.x[i].w,a=Math.max(0,w[1]),z=Math.min(1,w[2]);y=f.top+f.len*f.from((a+z)/2)}
        scrollTo({top:y,behavior:'instant'});P.scroll();P.speak();if(P.at=='conduct'||P.at=='privacy')return;const f=P.pick();if(f&&P.sets[f.n]){const S=P.sets[f.n];document.querySelector('#c').classList.add('on');f.p=f.t;S.now&&S.now(Math.max(0,f.t-.02));for(let i=6;i>=0;i--)S.update(f.p,3-i*.05,.05);P.draw(f,.016);P.live=f;P.words(f)}P.close()}''',[wh,H])
      if 0:pass
      if wh=='menu':await g.evaluate("window.__stop=false");await g.click('#mb');await g.wait_for_timeout(2500)
      await g.wait_for_timeout(350);I.append(Image.open(io.BytesIO(await g.screenshot(type='jpeg',quality=90,timeout=180000))))
      if wh=='menu':await g.click('#mb');await g.wait_for_timeout(600);await g.evaluate("window.__stop=true")
    k=min(1,1900/(6*W)) if H>W else min(1,950/W);w,h=int(W*k),int(H*k);n=min(6,len(I)) if H>W else 2;R=-(-len(I)//n);S=Image.new('RGB',(n*(w+6),R*(h+6)),(90,90,90))
    for i,m in enumerate(I):S.paste(m.resize((w,h),Image.LANCZOS),(i%n*(w+6),i//n*(h+6)))
    S.save(f'{out}/{s}.jpg',quality=88);print(s,S.size,flush=True);await b.close()
asyncio.run(main())
