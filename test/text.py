# text.py out.jpg phone|small|app|wide|big|tab|land conduct|privacy [-q 2] [-c 5] 0 1.2 2.4 ... foot: the text pages, at places counted in screens. "all": one picture every .9 of a screen
import asyncio,sys,io,time
from playwright.async_api import async_playwright
from PIL import Image
async def main():
  a=sys.argv[1:];o={'-q':'1.6','-c':'0'}
  for k in list(o):
    if k in a:i=a.index(k);o[k]=a[i+1];del a[i:i+2]
  q=float(o['-q']);out,D,P,*J=a;vp={'phone':(390,844),'small':(360,640),'app':(412,760),'s23':(360,780),'wide':(1280,720),'big':(1920,1000),'tab':(820,1100),'land':(844,390)}[D];mob=D not in('wide','big')
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=max(1,q),has_touch=mob,is_mobile=mob);pg=await c.new_page();R=[]
    pg.on('pageerror',lambda e:print('ERR',str(e)[:1500]));pg.on('console',lambda m:print(m.type,m.text[:900]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'KHR_par' not in m.text else None);pg.on('request',lambda r:R.append(r.url))
    t=time.time();await pg.goto('http://localhost:8150/index.html#'+P);await pg.wait_for_function("window.__home&&!document.querySelector('#load')",timeout=90000);print('open after %.1f s'%(time.time()-t));await pg.wait_for_timeout(2300);I=[]
    n=await pg.evaluate("document.documentElement.scrollHeight/document.querySelector('#lvh').offsetHeight");print('screens long: %.1f'%n)
    if J==['all']:J=[str(round(i*.9,2)) for i in range(int((n-1)/.9)+2)]
    for j in J:
      await pg.evaluate("j=>{const H=document.querySelector('#lvh').offsetHeight;scrollTo({top:j=='foot'?1e6:+j*H,behavior:'instant'})}",j);await pg.wait_for_timeout(220);I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=92,timeout=90000))))
    print('asked for:',len(R),'files,',sorted({u.split('/')[2] for u in R if '//' in u}),'width',await pg.evaluate("[document.documentElement.scrollWidth,innerWidth]"),[u.split('8150/')[1] for u in R if '8150/' in u])
    n=len(I);cols=int(o['-c']) or min(n,5 if mob else 2);rows=-(-n//cols);w,h=I[0].size;k=min(1,(2000/cols)/w);w2,h2=int(w*k),int(h*k);S=Image.new('RGB',(cols*w2+(cols-1)*8,rows*h2+(rows-1)*8),(90,90,90))
    for i,im in enumerate(I):S.paste(im.resize((w2,h2),Image.LANCZOS),((i%cols)*(w2+8),(i//cols)*(h2+8)))
    S.save(out,quality=91);print(S.size);await b.close()
asyncio.run(main())
