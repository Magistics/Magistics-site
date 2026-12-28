# team.py out.jpg phone|small|app|wide|land|big [-q 1.5] [-c 5]  s s s ...   pictures of the About film at a time written in screens, or e+1.2 (counted from the last face). After every jump the portraits get time to load
import asyncio,sys,io,time
from playwright.async_api import async_playwright
from PIL import Image
async def main():
  a=sys.argv[1:];o={'-q':'1','-c':'0','-a':'about'}
  for k in list(o):
    if k in a:i=a.index(k);o[k]=a[i+1];del a[i:i+2]
  q=float(o['-q']);out,D,*J=a;vp={'phone':(390,844),'small':(360,640),'app':(412,760),'s':(360,700),'wide':(1280,720),'lap':(1366,720),'big':(1920,1000),'tab':(820,1100),'land':(844,390)}[D];mob=D not in('wide','big','lap')
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=max(1,q),has_touch=mob,is_mobile=mob);pg=await c.new_page()
    pg.on('pageerror',lambda e:print('ERR',str(e)[:1500]));pg.on('console',lambda m:print(m.type,m.text[:1500]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'KHR_par' not in m.text else None)
    await pg.add_init_script("window.__raf=requestAnimationFrame.bind(window);window.__stop=false;window.__held=[];window.requestAnimationFrame=f=>window.__stop?(window.__held.push(f),0):window.__raf(f);window.__go=()=>{window.__stop=false;const h=window.__held;window.__held=[];h.forEach(f=>window.__raf(f))};")
    t=time.time();await pg.goto('http://localhost:8150/index.html#'+o['-a']);await pg.wait_for_function("!document.documentElement.classList.contains('loading')",timeout=90000);print('opened after %.1f s'%(time.time()-t))
    await pg.wait_for_function("window.__home&&__home.sets.first&&__home.sets.first.S&&__home.sets.first.lived&&!document.querySelector('#load')",timeout=120000);await pg.evaluate("window.__stop=true");await pg.wait_for_timeout(200);await pg.evaluate("q=>{__home.q=q;__home.intro=1}",q);I=[]
    for j in J:
      for k in range(2):
        await pg.evaluate('''([x,k])=>{const P=__home,f=P.films.find(f=>f.n=='first'),N=parseFloat(f.e.style.getPropertyValue('--n')),s=x[0]=='e'?N-3.5+ +x.slice(1):x[0]=='n'?N+ +x.slice(1):+x;scrollTo({top:f.top+f.len*s/N,behavior:'instant'});P.scroll();document.querySelector('#c').classList.add('on');f.p=f.t;const S=P.sets.first;if(!k){for(let i=0;i<4;i++)S.update(f.p,2,.05);return}for(let i=16;i>=0;i--)S.update(Math.max(0,f.p-Math.min(i,6)*.0009),2+(16-i)*.05,.05);P.draw(f,.016);P.words(f)}''',[j,k])
        if not k:await pg.wait_for_timeout(700)
      await pg.wait_for_timeout(120);I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=92,timeout=180000))))
    n=len(I);cols=int(o['-c']) or min(n,5 if mob and D!='land' else 2);rows=-(-n//cols);w,h=I[0].size;k=min(1,(2000/cols)/w);w2,h2=int(w*k),int(h*k);S=Image.new('RGB',(cols*w2+(cols-1)*8,rows*h2+(rows-1)*8),(90,90,90))
    for i,im in enumerate(I):S.paste(im.resize((w2,h2),Image.LANCZOS),((i%cols)*(w2+8),(i//cols)*(h2+8)))
    S.save(out,quality=91);print(S.size);await b.close()
asyncio.run(main())
