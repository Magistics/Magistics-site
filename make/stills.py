# The pictures for the plain version (no 3D, or less motion asked for), taken from the live scenes. Needs the server on port 8150.
import asyncio,io,os,re,sys
from playwright.async_api import async_playwright
from PIL import Image
NM='/home/claude/work/plan/node_modules/';OUT='/home/claude/work/home/site/img/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    HOME=[('film','dev.html',1,(430,796),2),('film-w','dev.html',1,(1280,720),1.25),('doors','dev2.html',0,(430,796),2),('doors-w','dev2.html',0,(1280,720),1.25)]
    WALL=[('wall','dev3.html',.503,(430,796),2),('wall-w','dev3.html',.503,(1280,720),1.25)]+[x for n,at in(('event',.59),('workshop',.684),('merch',.7475),('open',.985)) for x in(('wall-'+n,'dev3.html',at,(430,540),2),('wall-'+n+'-w','dev3.html',at,(1280,640),1.25))]
    DAY=[('day','dev4.html',.012,(430,796),2),('day-w','dev4.html',.012,(1280,720),1.25)]+[x for n,at in(('tech',.205),('design',.40),('culture',.512),('open',.668),('hackinverse',.77),('workshops',.858),('yours',.985)) for x in(('day-'+n,'dev4.html',at,(430,540),2),('day-'+n+'-w','dev4.html',at,(1280,640),1.25))]
    two=lambda k,url,first,L:[(k,url,first,(430,796),2),(k+'-w',url,first,(1280,720),1.25)]+[x for n,at in L for x in((k+'-'+n,url,at,(430,540),2),(k+'-'+n+'-w',url,at,(1280,640),1.25))]
    LIFT=two('lift','dev5.html',.012,(('one',.13),('all',.465),('in',.602),('spotlight',.85),('yours',.985)))
    SPOT=two('spot','dev6.html?w=dev-t0.json',.15,(('open',3.7),('chair',6.4),('send',14.25),('vote',16.2),('yours',19.5))) # screens of scroll, without works
    FIRST=two('first','dev7.html',.012,[(n,u) for n,u in(('2026',2.8),('2025',7.2),('2024',10.8),('2023',13.9),('stone',16.7),('abhirup',19.2),('team',24.95),('2027',34.1))]) # screens of scroll; the last one moves when the team gets longer
    FIRST=[(n,u,a,v,3 if n=='first-abhirup' else q) for n,u,a,v,q in FIRST]
    LOST=two('lost','dev8.html',.0,(('all',.97),))
    FOOT=[('foot','dev9.html',1,(400,800),2),('foot-w','dev9.html',1,(1280,720),1.25)]
    for name,url,at,vp,q in(FOOT if 'foot' in sys.argv else [x for x in FIRST+SPOT if x[0] in sys.argv[2:]] if len(sys.argv)>2 else HOME if 'home' in sys.argv else DAY if 'day' in sys.argv else LIFT if 'lift' in sys.argv else SPOT if 'spot' in sys.argv else FIRST if 'first' in sys.argv else LOST if 'lost' in sys.argv else WALL):
      c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=q);pg=await c.new_page()
      async def cdn(r):
        f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
      await pg.route('https://cdn.jsdelivr.net/**',cdn);await pg.goto('http://localhost:8150/'+url);await pg.wait_for_function('window.ready',timeout=90000);await pg.evaluate('size(%s)'%q);await pg.evaluate('([p,m])=>{if(m)f.mid=true;look(p,4)}',[at,name[:5] in('wall-','day-t','day-d','day-c','day-o','day-h','day-y') and name!='wall-w' or name[:10]=='day-worksh' or name[:5] in('lift-','spot-') and name not in('lift-w','spot-w') or name[:6]=='first-' and name!='first-w' or name[:8]=='lost-all'])
      im=Image.open(io.BytesIO(await pg.screenshot(type='png',timeout=120000))).convert('RGB')
      if name=='first-abhirup':w,h=im.size;im=im.crop((int(w*.14),0,int(w*.80),int(h*.66)))# closer to his face
      im.save(OUT+name+'.webp',quality=78,method=6);print(name,im.size,os.path.getsize(OUT+name+'.webp')//1024,'KB');await c.close()
    await b.close()
asyncio.run(main())
