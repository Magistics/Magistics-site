# visit.py out.jpg page swipe : like a visitor on a phone in the browser inside WhatsApp (360 x 660). One swipe at a time, a look after each. Writes a strip of pictures and what can be read and tapped after each swipe
import asyncio,io,sys,json
from playwright.async_api import async_playwright
from PIL import Image
async def main():
  out,page,sw=sys.argv[1],sys.argv[2],float(sys.argv[3]);W,H=360,660
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=await b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=True);g=await c.new_page()
    await g.goto('http://localhost:8150/'+('#'+page if page!='home' else ''));await g.wait_for_function("window.__home&&!document.querySelector('#load')&&!document.documentElement.classList.contains('loading')",timeout=90000);await g.wait_for_timeout(1500);I=[];R=[]
    SEE='''()=>{const v=e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect();if(s.visibility=='hidden'||!r.width||r.bottom<60||r.top>innerHeight)return 0;let o=1;for(let n=e;n&&n!=document.body;n=n.parentElement)o*=+getComputedStyle(n).opacity;return o>.5};const m=document.querySelector('main:not([hidden])'),T=[...m.querySelectorAll('.t.on,.sheet .say,.sheet .p,.sheet h2,.sheet li'),...document.querySelectorAll('#foot.on nav')].filter(v).map(e=>e.innerText.replace(/\\s+/g,' ').trim()).filter(Boolean),L=[...document.querySelectorAll('main:not([hidden]) a,main:not([hidden]) .t button:not(.dots button),#foot.on a')].filter(v).map(a=>a.innerText.trim());return{t:T.join(' | ').slice(0,170),l:L.slice(0,6)}}'''
    n=0
    while True:
      I.append(Image.open(io.BytesIO(await g.screenshot(type='jpeg',quality=80))).resize((180,330)));R.append({'swipe':n,**await g.evaluate(SEE)})
      y,m=await g.evaluate("[scrollY,document.documentElement.scrollHeight-innerHeight]")
      if y>=m-3 or n>46:break
      await g.evaluate("d=>scrollBy({top:d,behavior:'instant'})",sw*H);await g.wait_for_timeout(1500);n+=1
    await b.close()
  C=12;rows=-(-len(I)//C);S=Image.new('RGB',(C*184,rows*334),(90,90,90))
  for i,im in enumerate(I):S.paste(im,(i%C*184,i//C*334))
  S.save(out,quality=85);empty=sum(1 for r in R if not r['t'])
  print(page,'swipes',n,'| looks without a word',empty,'of',len(R))
  for r in R:print(r['swipe'],r['t'] or '-','=>',', '.join(r['l']))
asyncio.run(main())
