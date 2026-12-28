# page.py out.jpg phone|small|app|wide [-q 2] [-c 5]  film:.03 doors:.2 y:12.5 say footer menu page:events ...
import asyncio,sys,io,re,time
from playwright.async_api import async_playwright
from PIL import Image
NM='/home/claude/work/plan/node_modules/'
async def main():
  a=sys.argv[1:];o={'-q':'1','-c':'0','-a':''}
  for k in list(o):
    if k in a:i=a.index(k);o[k]=a[i+1];del a[i:i+2]
  q=float(o['-q']);out,D,*J=a;vp={'phone':(390,844),'small':(360,640),'app':(412,760),'wide':(1280,720),'big':(1920,1000),'tab':(820,1100),'land':(844,390)}[D];mob=D not in('wide','big')
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=max(1,q),has_touch=mob,is_mobile=mob);pg=await c.new_page()
    pg.on('pageerror',lambda e:print('ERR',str(e)[:1500]));pg.on('console',lambda m:print(m.type,m.text[:1500]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'KHR_par' not in m.text else None)
    async def cdn(r):
      f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    await pg.route('https://cdn.jsdelivr.net/**',cdn)
    import os
    if os.environ.get('WEEK'): # another week file, by its path
      async def wk(r):await r.fulfill(path=os.environ['WEEK'],headers={'content-type':'application/json'})
      await pg.route('**/data/spotlight.json',wk)
    await pg.add_init_script("window.__raf=requestAnimationFrame.bind(window);window.__stop=false;window.__held=[];window.requestAnimationFrame=f=>window.__stop?(window.__held.push(f),0):window.__raf(f);window.__go=()=>{window.__stop=false;const h=window.__held;window.__held=[];h.forEach(f=>window.__raf(f))};")
    t=time.time();await pg.goto('http://localhost:8150/index.html'+('#'+o['-a'] if o['-a'] else ''));await pg.wait_for_function("!document.documentElement.classList.contains('loading')",timeout=90000);print('opened after %.1f s'%(time.time()-t),await pg.evaluate("[document.documentElement.className,JSON.stringify(window.__q)]"))
    await pg.wait_for_function("window.__home&&__home.sets.doors&&!document.querySelector('#load')",timeout=120000);await pg.wait_for_timeout(300)
    await pg.evaluate("window.__stop=true");await pg.wait_for_timeout(200);await pg.evaluate("q=>{__home.q=q;__home.intro=1}",q);I=[]
    for j in J:
      n,_,x=j.partition(':');want='partners' if n in('wall','pfoot') else 'events' if n in('day','efoot') else 'community' if n in('lift','cfoot') else 'spotlight' if n in('spot','sfoot') else 'about' if n in('first','afoot') else 'lost' if n in('lost','lfoot') else ''
      if n not in('menu','page') and await pg.evaluate("__home.at")!=want:
        await pg.evaluate("id=>{__home.q=.7;window.__go();__home.go(id,null)}",want);await pg.wait_for_function("id=>__home.at==id&&document.querySelector('#gate').hasAttribute('hidden')",arg=want,timeout=120000);await pg.wait_for_timeout(400);await pg.evaluate("window.__stop=true");await pg.wait_for_timeout(250);await pg.evaluate("q=>{__home.q=q;__home.intro=1}",q)
      if n in('pfoot','efoot','cfoot','sfoot','afoot','lfoot'):n='footer'
      if n=='menu':await pg.evaluate("document.querySelector('#mb').click()");await pg.wait_for_timeout(1100)
      elif n=='page':
        await pg.evaluate("id=>{__home.q=.7;window.__go();__home.go(id,null)}",x);await pg.wait_for_timeout(5200);await pg.evaluate("window.__stop=true");await pg.wait_for_timeout(300);await pg.evaluate("q=>{__home.q=q;const b=__home.films[1];b.p=b.t;for(let i=0;i<3;i++)__home.draw(b,.05)}",q);await pg.wait_for_timeout(200)
      else:
        await pg.evaluate('''([n,x])=>{const P=__home,H=document.querySelector('#lvh').offsetHeight,cv=document.querySelector('#c'),S=y=>{scrollTo({top:y,behavior:'instant'});P.scroll();P.speak()};const f=P.films.find(f=>f.n==n);if(f)S(f.top+f.len*Math.min(1,+x>1?+x/parseFloat(f.e.style.getPropertyValue('--n')):+x));else if(n=='y')S(+x*H);else{const e=document.getElementById(n)||document.querySelector(n);S(e.offsetTop+(+x||0)*H)}
          let b=null,v=.02;const F=P.films.filter(g=>!g.m.hidden);for(const g of F){const s=Math.min(scrollY+H,g.top+g.len+H)-Math.max(scrollY,g.top);if(s/H>v){v=s/H;b=g}}cv.classList.toggle('on',!!b);if(b){for(let i=6;i>=0;i--){b.p=Math.max(0,b.t-i*.0022);if(i)P.sets[b.n].update(b.p,2-i*.05,.05,null)}P.draw(b,.016);P.words(b)}for(const g of F)if(g!==b)P.words(g)}''',[n,x])
      await pg.wait_for_timeout(150);I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=92,timeout=180000))))
      if n=='menu':await pg.evaluate("document.querySelector('#mb').click()");await pg.wait_for_timeout(500)
      if n=='page':
        await pg.evaluate("window.__go();__home.go('',null)");await pg.wait_for_timeout(3200);await pg.evaluate("window.__stop=true");await pg.wait_for_timeout(200)
    n=len(I);cols=int(o['-c']) or min(n,5 if mob else 2);rows=-(-n//cols);w,h=I[0].size;k=min(1,(2000/cols)/w);w2,h2=int(w*k),int(h*k);S=Image.new('RGB',(cols*w2+(cols-1)*8,rows*h2+(rows-1)*8),(90,90,90))
    for i,im in enumerate(I):S.paste(im.resize((w2,h2),Image.LANCZOS),((i%cols)*(w2+8),(i//cols)*(h2+8)))
    S.save(out,quality=91);print(S.size,await pg.evaluate("[document.documentElement.scrollWidth,innerWidth,(document.documentElement.scrollHeight/innerHeight).toFixed(1)]"));await b.close()
asyncio.run(main())
