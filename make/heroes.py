# The big pictures behind the first screen of the short version, taken from the live scenes. Needs the server on port 8150.
# python make/heroes.py            all of them into site/img/hero-*.webp
# python make/heroes.py try out name=page@place[@x,y,z,tx,ty,tz,fov] ...   small tries: a place in the story, and a camera of its own if wanted
import asyncio,io,os,re,sys
from playwright.async_api import async_playwright
from PIL import Image
NM='/home/claude/work/plan/node_modules/';PAGE={'home':'dev.html','events':'dev4.html','community':'dev5.html','spotlight':'dev6.html?w=dev-t0.json','works':'dev6.html?w=dev-t1.json','partners':'dev3.html','about':'dev7.html'}
async def take(b,url,at,cam,vp,q):
  c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=q);g=await c.new_page()
  async def cdn(r):
    f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
  await g.route('https://cdn.jsdelivr.net/**',cdn);await g.goto('http://localhost:8150/'+url);await g.wait_for_function('window.ready',timeout=90000)
  await g.evaluate('size(%s)'%q);await g.evaluate('([p,c])=>{look(p,4,c)}',[at,cam]);pose=await g.evaluate("[...st.cam?.position??[],st.cam?.fov??0].map(x=>+(+x).toFixed(2))")
  im=Image.open(io.BytesIO(await g.screenshot(type='png',timeout=120000))).convert('RGB');await c.close();return im,pose
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    if sys.argv[1:2]==['try']:
      A,B=[],[]
      for s in sys.argv[3:]:
        n,r=s.split('=');pg,at,*cam=r.split('@');cam=[float(x) for x in cam[0].split(',')] if cam else None
        for L,vp in((A,(400,860)),(B,(1366,700))):
          im,pose=await take(b,PAGE[pg],float(at),cam,vp,1);L.append(im.resize((230,495) if L is A else (683,350)))
        print(n,pose,flush=True)
      k=min(8,len(A));S=Image.new('RGB',(k*234,-(-len(A)//k)*499));[S.paste(m,(i%k*234,i//k*499)) for i,m in enumerate(A)];S.save(sys.argv[2]+'-p.jpg',quality=88)
      S=Image.new('RGB',(3*687,-(-len(B)//3)*354));[S.paste(m,(i%3*687,i//3*354)) for i,m in enumerate(B)];S.save(sys.argv[2]+'-w.jpg',quality=88)
    else:
      # page, place in the story, camera; phone and laptop; what to cut out of the picture (left, top, width as parts) to bring it closer
      H={'film':('home',1,None,None),'day':('events',.512,None,None),'lift':('community',(.53,.50),None,(.20,.02,.80)),'spot':('spotlight',.15,None,(.04,0,.92)),'wall':('partners',.985,None,None),'first':('about',24.95,None,None)}
      for n,(pg,at,cp,cw) in H.items():
        if sys.argv[1:] and n not in sys.argv[1:]:continue
        for k,(vp,cut,w) in enumerate((((430,932),cp,800),((1600,840),cw,1800))):
          a=at[k] if isinstance(at,tuple) else at;q=w/vp[0]/(cut[2] if cut else 1);im,_=await take(b,PAGE[pg],a,None,vp,q)
          if cut:W,H2=im.size;im=im.crop((int(W*cut[0]),int(H2*cut[1]),int(W*(cut[0]+cut[2])),int(H2*(cut[1]+cut[2]))))
          im=im.resize((w,round(w*vp[1]/vp[0])),Image.LANCZOS);o=f'site/img/hero-{n}{"-w" if k else ""}.webp'
          for Q in(80,74,68,62,56):
            im.save(o,quality=Q,method=6)
            if os.path.getsize(o)<(150000 if not k else 190000):break
          print(o,im.size,os.path.getsize(o)//1024,'KB',Q,flush=True)
    await b.close()
asyncio.run(main())
