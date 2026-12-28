# how long one picture takes, next to Home and Partners. Software drawing, so only the ratio counts
import asyncio,re,sys
from playwright.async_api import async_playwright
NM='/home/claude/work/plan/node_modules/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    async def cdn(r):
      f=NM+re.sub(r'(?<=.)@[\d.]+(?=/)','',r.request.url.split('/npm/')[1].split('?')[0]);await r.fulfill(path=f,headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    for u,P in(('dev.html',[0,.4,.97]),('dev2.html',[.2,.6]),('dev5.html',[0,.12,.25,.36,.46,.57,.61,.66,.73,.85,1]),('dev6.html',[0,.10,.19,.34,.54,.60,.70,.80,.9,1])):
      c=await b.new_context(viewport={'width':412,'height':760},device_scale_factor=1);pg=await c.new_page();pg.on('console',lambda m:print('   ',m.text[:200]) if m.type in('log','error') else None);await pg.route('https://cdn.jsdelivr.net/**',cdn);await pg.goto('http://localhost:8150/'+u);await pg.wait_for_function('window.ready',timeout=90000)
      r=await pg.evaluate('''P=>{size(1);const g=st.r.getContext(),px=new Uint8Array(4),one=p=>{f.update(p,3,.016);const a=performance.now();f.update(p,3.02,.016);const u=performance.now()-a;st.draw(f,3);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px);return[performance.now()-a,u]};for(const p of P)one(p);return P.map(p=>{const a=[one(p),one(p),one(p)].sort((x,y)=>x[0]-y[0])[1];return p+': '+Math.round(a[0])+' ms (js '+a[1].toFixed(1)+')'})}''',P);print(u,' | '.join(r));await c.close()
    await b.close()
asyncio.run(main())
