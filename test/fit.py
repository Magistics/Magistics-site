# fit.py out.json [WxH ...] : opens every page on every screen size and measures all words and links: cut off, on top of each other, too small to read or to tap. The scenes are not drawn here, so it is quick (fit pictures: test/fitlook.py)
import asyncio,json,sys
from playwright.async_api import async_playwright
ALL='320x568 344x882 360x640 390x844 430x932 667x375 844x390 600x960 768x1024 820x1180 1024x768 1180x820 1280x720 1366x650 1536x730 1920x970 2560x1300 3440x1300'.split()
PAGES=['home','events','community','spotlight','partners','about','conduct','privacy','evnts']
QUIET="for(const n of['drawArrays','drawElements','drawArraysInstanced','drawElementsInstanced','drawRangeElements'])WebGL2RenderingContext.prototype[n]=()=>{};"
SEE='''()=>{const W=document.documentElement.clientWidth,H=innerHeight,out=[],vis=e=>{const s=getComputedStyle(e);if(s.visibility=='hidden'||s.display=='none')return 0;let o=1;for(let n=e;n&&n.nodeType==1;n=n.parentElement)o*=+getComputedStyle(n).opacity;return o>.4};
 const roots=[...document.querySelectorAll('header,main:not([hidden]) .t.on,main:not([hidden]) .sheet,main:not([hidden]) .txt,#foot.on nav,#foot.on .legal,#menu:not([hidden])')],L=[],T=[];
 const seen=new Set;for(const r of roots){const w=document.createTreeWalker(r,4);while(w.nextNode()){const n=w.currentNode,e=n.parentElement;if(seen.has(n)||!n.textContent.trim()||!vis(e)||e.closest('.vh,script,style'))continue;seen.add(n);const c=getComputedStyle(e);if(c.clipPath.startsWith('inset(50%')||[...function*(){for(let x=e;x&&x!=r;x=x.parentElement)yield x}()].some(x=>getComputedStyle(x).clipPath=='inset(50%)'))continue;const g=document.createRange();g.selectNodeContents(n);let fs=parseFloat(c.fontSize);const svg=e.closest('svg');if(svg&&e.getScreenCTM){const m=e.getScreenCTM();fs*=Math.hypot(m.a,m.b)};const ln=e.closest('.ln')?.getBoundingClientRect()/* a title slides in inside a box that hides the rest */;for(const q0 of g.getClientRects()){const q=ln?{left:q0.left,right:q0.right,width:q0.width,top:Math.max(q0.top,ln.top),bottom:Math.min(q0.bottom,ln.bottom)}:q0;if(q.width>1&&q.bottom>q.top&&q.bottom>0&&q.top<H)L.push({s:n.textContent.trim().slice(0,34),x:q.left,y:q.top,r:q.right,b:q.bottom,fs,box:r.className||r.id||r.tagName,k:e.closest('.t,.sheet,nav,.legal,header,#menu'),e})}}}
 for(const a of L){if(a.r>W+1||a.x<-1)out.push(['SIDE',a.s,Math.round(Math.max(a.r-W,-a.x))]);if(a.k?.matches('.t,nav,.legal')){if(a.b>H+1)out.push(['BOTTOM',a.s,Math.round(a.b-H)]);if(a.y<0)out.push(['TOP',a.s,Math.round(-a.y)])}if(a.fs<11.9)out.push(['SMALL TEXT',a.s,+a.fs.toFixed(1)])}
 for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],b=L[j];if(a.k===b.k&&a.e.closest('p,h1,h2,li,a,button')===b.e.closest('p,h1,h2,li,a,button'))continue;if((a.k?.matches('.sheet')||b.k?.matches('.sheet'))&&(a.k?.matches('header')||b.k?.matches('header')))continue;if(a.k!==b.k&&(a.k?.matches('#menu,.sheet')||b.k?.matches('#menu,.sheet')))continue;const lap=(p)=>p.fs*.18,x=Math.min(a.r,b.r)-Math.max(a.x,b.x),y=Math.min(a.b-lap(a),b.b-lap(b))-Math.max(a.y+lap(a),b.y+lap(b));if(x>3&&y>3)out.push(['OVERLAP',a.s+' / '+b.s,Math.round(y)])}
 for(const e of document.querySelectorAll('header a,header button,main:not([hidden]) .t.on a,main:not([hidden]) .t.on button,main:not([hidden]) .sheet a,#foot.on a,#foot.on button,#menu:not([hidden]) a')){if(!vis(e))continue;const q=e.getBoundingClientRect();if(!q.width||q.bottom<0||q.top>H)continue;const af=getComputedStyle(e,'::after'),mx=af.content!='none'&&af.position=='absolute'?-parseFloat(af.left)||0:0,my=af.content!='none'&&af.position=='absolute'?-parseFloat(af.top)||0:0;if(q.width+2*mx<24||q.height+2*my<24)out.push(['HARD TO TAP',(e.innerText||e.getAttribute('aria-label')||e.id||'').trim().slice(0,30),Math.round(q.width)+'x'+Math.round(q.height)])}
 const low=Math.max(0,...L.filter(a=>a.k?.matches('.t')).map(a=>a.b));return{out,low:low?Math.round(H-low):null,sw:document.documentElement.scrollWidth-W}}'''
async def one(b,s,R):
  W,H=map(int,s.split('x'));t=W<1100 and not s in('1024x768',) or H<450
  for page in PAGES:
    c=await b.new_context(viewport={'width':W,'height':H},has_touch=bool(t),is_mobile=bool(t));g=await c.new_page();err=[];g.on('pageerror',lambda e:err.append(str(e)[:120]));await g.add_init_script(QUIET)
    try:
      await g.goto('http://localhost:8150/'+('#'+page if page!='home' else ''));await g.wait_for_function("window.__home&&!document.querySelector('#load')&&!document.documentElement.classList.contains('loading')",timeout=90000);await g.wait_for_timeout(700)
      stops=await g.evaluate("()=>{const H=__home,S=[['top',0]];for(const f of H.films)if(!f.m.hidden)f.x.forEach(({w},i)=>{const a=Math.max(0,w[1]),z=Math.min(1,w[2]);S.push([f.n+' '+i,f.top+f.len*f.from(Math.max(0,Math.min(1,(a+z)/2)))])});return S}")
      M=await g.evaluate("document.documentElement.scrollHeight-innerHeight");last=stops[-1][1] if len(stops)>1 else 0
      y=last+H if len(stops)>1 else 0
      while y<M:stops.append(['below %d'%(y//H),y]);y+=H*.9
      stops.append(['foot',M]);stops.append(['menu',0])
      for n,y in stops:
        await g.evaluate("y=>{scrollTo({top:y,behavior:'instant'});__home.scroll();const f=__home.films.find(f=>!f.m.hidden&&y>=f.top-2&&y<=f.top+f.len+2);if(f)f.p=f.t}",y)
        if n=='menu':await g.click('#mb')
        await g.wait_for_timeout(1500 if n in('menu','foot') else 420);r=await g.evaluate(SEE)
        for k in r['out']:R.append([s,page,n,*k])
        if r['sw']>1:R.append([s,page,n,'PAGE TOO WIDE','',r['sw']])
        if n=='top' or n.endswith(' 0'):R.append([s,page,n,'info low','',r['low']])
    except Exception as e:R.append([s,page,'','FAILED',str(e)[:140],0])
    for e in err:R.append([s,page,'','ERROR',e,0])
    await c.close()
  print(s,'done',flush=True)
async def main():
  V=sys.argv[2:] or ALL;R=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for s in V:await one(b,s,R);json.dump(R,open(sys.argv[1],'w'))
    await b.close()
asyncio.run(main())
