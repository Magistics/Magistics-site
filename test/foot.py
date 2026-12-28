# foot.py out.jpg device [-q 1.5] [-c 5]  page:s[:walk] ...   the end of a page, s screens into it; walk: where he is, 0 to 1 (else where the scroll wants him)
import asyncio,sys,io,time
from playwright.async_api import async_playwright
from PIL import Image
async def main():
  a=sys.argv[1:];o={'-q':'1','-c':'0'}
  for k in list(o):
    if k in a:i=a.index(k);o[k]=a[i+1];del a[i:i+2]
  q=float(o['-q']);out,D,*J=a;vp={'phone':(390,844),'small':(360,640),'tiny':(360,560),'app':(412,760),'s':(360,700),'wide':(1280,720),'lap':(1366,720),'big':(1920,1000),'tab':(820,1100),'land':(844,390)}[D];mob=D not in('wide','big','lap')
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);I=[];pg=None;at0=None
    for j in J:
      P=j.split(':');page=P[0] if P[0]!='home' else '';s=float(P[1]);w=float(P[2]) if len(P)>2 else -1
      if page!=at0:
        if pg:await c.close()
        c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=max(1,q),has_touch=mob,is_mobile=mob);pg=await c.new_page();at0=page
        pg.on('pageerror',lambda e:print('ERR',str(e)[:1500]));pg.on('console',lambda m:print(m.type,m.text[:900]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'KHR_par' not in m.text else None)
        await pg.add_init_script("window.__raf=requestAnimationFrame.bind(window);window.__stop=false;window.requestAnimationFrame=f=>window.__stop?0:window.__raf(f)")
        await pg.goto('http://localhost:8150/index.html#'+page);await pg.wait_for_function("!document.documentElement.classList.contains('loading')",timeout=90000)
        if page not in('conduct','privacy'):await pg.wait_for_function("window.__home&&__home.sets.foot&&__home.sets.foot.lived&&!document.querySelector('#load')",timeout=120000)
        await pg.wait_for_function("!document.querySelector('#load')",timeout=60000)
        await pg.evaluate("window.__stop=true");await pg.wait_for_timeout(200)
        if page not in('conduct','privacy'):await pg.evaluate("q=>{__home.q=q;__home.intro=1}",q)
      if page in('conduct','privacy'):await pg.evaluate("s=>{const H=document.querySelector('#lvh').offsetHeight;scrollTo({top:document.documentElement.scrollHeight-H-(1-s)*H,behavior:'instant'})}",s)
      else:await pg.evaluate('''([s,w])=>{const P=__home,H=document.querySelector('#lvh').offsetHeight,E=P.end;scrollTo({top:E.top+s*H,behavior:'instant'});P.scroll();const f=P.pick(),S=P.sets[f.n];document.querySelector('#c').classList.add('on');f.p=f.t;if(f===E){const g=w<0?f.t:w;S.now(Math.max(0,g-.02));for(let i=14;i>=0;i--)S.update(g,3-i*.05,.05);f.p=g}else for(let i=6;i>=0;i--)S.update(f.p,3-i*.05,.05);P.draw(f,.016);P.live=f;P.words(f);P.close()}''',[s,w])
      await pg.wait_for_timeout(250);I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=92,timeout=180000))))
    n=len(I);cols=int(o['-c']) or min(n,5 if mob and D!='land' else 2);rows=-(-n//cols);w,h=I[0].size;k=min(1,(2000/cols)/w);w2,h2=int(w*k),int(h*k);S=Image.new('RGB',(cols*w2+(cols-1)*8,rows*h2+(rows-1)*8),(90,90,90))
    for i,im in enumerate(I):S.paste(im.resize((w2,h2),Image.LANCZOS),((i%cols)*(w2+8),(i//cols)*(h2+8)))
    S.save(out,quality=91);print(S.size);await b.close()
asyncio.run(main())
