# load.py out.jpg [phone|wide]: what you see while the page opens, and during a page change. Time is slowed down 6 times so a slow machine can follow.
import asyncio,sys,io,re,time
from playwright.async_api import async_playwright
from PIL import Image
NM='/home/claude/work/plan/node_modules/'
SLOW=float(sys.argv[3]) if len(sys.argv)>3 else 6
async def main():
  out=sys.argv[1];vp={'phone':(412,760),'wide':(1280,720)}[sys.argv[2] if len(sys.argv)>2 else 'phone'];mob=vp[0]<800
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=1,has_touch=mob,is_mobile=mob);pg=await c.new_page()
    pg.on('pageerror',lambda e:print('ERR',str(e)[:1500]))
    async def cdn(r):
      f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    await pg.route('https://cdn.jsdelivr.net/**',cdn)
    # slow clock: performance.now and setTimeout run SLOW times slower once window.__slow is set
    await pg.add_init_script("(()=>{const P=performance.now.bind(performance),st=setTimeout.bind(window);let k=1,base=0,t0=0;performance.now=()=>base+(P()-t0)/k;window.__slow=s=>{base=performance.now();t0=P();k=s};window.setTimeout=(f,ms,...a)=>st(f,(ms||0)*k,...a);let was=false;new MutationObserver(()=>{const c=document.documentElement&&document.documentElement.classList;if(!c)return;if(c.contains('loading'))was=true;else if(was&&!window.__one){window.__one=1;window.__slow(%s)}}).observe(document,{subtree:true,childList:true,attributes:true,attributeFilter:['class']})})()"%SLOW)
    I=[];T=[]
    async def snap():I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=88,timeout=60000))))
    await pg.goto('http://localhost:8150/index.html',wait_until='commit');t=time.time()
    for w in(.35,.5,.6):await asyncio.sleep(w);await snap()
    await pg.wait_for_function("!document.documentElement.classList.contains('loading')",timeout=90000,polling=15);t=time.time()
    while time.time()-t<1.95*SLOW:await snap();await asyncio.sleep(.62)
    a=len(I);await pg.evaluate("__slow(1)");await pg.wait_for_function("window.__home.sets.doors&&!document.querySelector('#load')",timeout=60000);await pg.wait_for_timeout(1500)
    # a page change from the menu
    await pg.evaluate("document.querySelector('#mb').click()");await pg.wait_for_timeout(1400);await snap();await pg.evaluate("s=>{__slow(s);document.querySelector('#menu .map a[data-page=partners]').dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true}))}",SLOW);t=time.time()
    while time.time()-t<1.75*SLOW:await snap();await asyncio.sleep(.72)
    n=len(I);cols=10 if mob else 5;w,h=I[0].size;k=min(1,(2000/cols)/w);w2,h2=int(w*k),int(h*k);S=Image.new('RGB',(cols*(w2+6),-(-n//cols)*(h2+6)),(90,90,90))
    for i,im in enumerate(I):S.paste(im.resize((w2,h2),Image.LANCZOS),((i%cols)*(w2+6),(i//cols)*(h2+6)))
    S.save(out,quality=90);print(S.size,'loader frames',a,'page frames',n-a);await b.close()
asyncio.run(main())
