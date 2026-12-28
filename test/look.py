# look.py out.jpg phone|app|wide -q 2 -c 4  p[@x,y,z,lx,ly,lz,fov] ...   [-j "js to run after every update is not possible, runs once before"]
import asyncio,sys,io,re,time
from playwright.async_api import async_playwright
from PIL import Image
NM='/home/claude/work/plan/node_modules/'
async def main():
  a=sys.argv[1:];o={'-q':'1.5','-c':'0','-j':'','-t':'3','-u':'dev.html'}
  for k in list(o):
    if k in a:i=a.index(k);o[k]=a[i+1];del a[i:i+2]
  out,D,*J=a;vp={'phone':(390,844),'small':(360,640),'app':(412,760),'wide':(1280,720)}[D]
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=float(o['-q']));pg=await c.new_page()
    pg.on('pageerror',lambda e:print('ERR',str(e)[:2500]));pg.on('console',lambda m:print(m.type,m.text[:3000]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'KHR_parallel' not in m.text else None)
    async def cdn(r):
      f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    await pg.route('https://cdn.jsdelivr.net/**',cdn);await pg.goto('http://localhost:8150/'+o['-u']);await pg.wait_for_function('window.ready',timeout=90000);await pg.evaluate('size(%s)'%o['-q']);I=[]
    if o['-j']:await pg.evaluate(o['-j'])
    for j in J:
      s,_,cam=j.partition('@');cam=[float(x) for x in cam.split(',')] if cam else None;t=time.time();n=await pg.evaluate('([p,t,c])=>look(p,t,c)',[float(s),float(o['-t']),cam]);print(j,n,'%.2f s'%(time.time()-t));I.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=93,timeout=120000))))
    n=len(I);cols=int(o['-c']) or min(n,5 if D!='wide' else 2);w,h=I[0].size;k=min(1,(2000/cols)/w);w2,h2=int(w*k),int(h*k);S=Image.new('RGB',(cols*w2+(cols-1)*8,(-(-n//cols))*h2+((-(-n//cols))-1)*8),(80,80,80))
    for i,im in enumerate(I):S.paste(im.resize((w2,h2),Image.LANCZOS),((i%cols)*(w2+8),(i//cols)*(h2+8)))
    S.save(out,quality=91);print(S.size);await b.close()
asyncio.run(main())
