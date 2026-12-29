# the top bar on every page and size: does everything fit, can the sound button be tapped
import asyncio,io,sys
from playwright.async_api import async_playwright
from PIL import Image
SIZES=((320,568),(360,780),(412,915),(844,390),(820,1180),(1366,650));PAGES=('','events','community','spotlight','partners','about','lost','conduct','privacy')
JS="""()=>{const r=e=>{const b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.right),Math.round(b.top),Math.round(b.bottom)]},s=document.querySelector('#snd'),vis=s.offsetParent!==null,b=s.getBoundingClientRect(),h=vis&&document.elementFromPoint(b.left+b.width/2,b.top+b.height/2);return{logo:r(document.querySelector('#logo')),snd:vis?r(s):null,act:r(document.querySelector('#act')),menu:r(document.querySelector('#mb')),tap:!!(h&&h.closest('#snd')),wide:document.documentElement.scrollWidth>innerWidth}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);pics=[]
    for W,H in SIZES:
      for h in PAGES if W in(320,360) else('','spotlight','partners'):
        g=await b.new_page(viewport={'width':W,'height':H});g.on('pageerror',lambda e:print('ERR',e))
        await g.goto('http://localhost:8150/'+('#'+h if h else ''));await g.wait_for_function("!document.querySelector('#load')&&!document.documentElement.classList.contains('loading')",timeout=90000);await g.wait_for_timeout(1000)
        r=await g.evaluate(JS);ok=not r['wide'] and(r['snd'] is None or r['tap'] and r['snd'][0]-r['logo'][1]>=8 and r['snd'][1]<=r['act'][0])
        print('ok ' if ok else 'BAD',W,h or 'home',r['snd'],'logo to',r['logo'][1],'act',r['act'][:2],'menu',r['menu'][:2])
        if h in('','partners'):
          a=Image.open(io.BytesIO(await g.screenshot(type='jpeg',quality=90,timeout=90000)));pics.append(a)
          if h=='':
            await g.click('#snd');await g.wait_for_timeout(500);print('   on:',await g.evaluate("[document.querySelector('#snd').getAttribute('aria-pressed'),document.querySelector('#snd').title]"))
            if W==360:
              pics.append(Image.open(io.BytesIO(await g.screenshot(type='jpeg',quality=90,timeout=90000))));await g.click('#mb');await g.wait_for_timeout(1200);pics.append(Image.open(io.BytesIO(await g.screenshot(type='jpeg',quality=90,timeout=90000))))
            else:await g.click('#snd');print('   off:',await g.get_attribute('#snd','aria-pressed'))
        await g.close()
    K=620;I=[x.resize((round(x.width*K/x.height),K)) for x in pics if x.height>500 and x.width<900];S=Image.new('RGB',(sum(i.width+6 for i in I),K));x=0
    for i in I:S.paste(i,(x,0));x+=i.width+6
    S.save(sys.argv[1],quality=90);[p.save(sys.argv[1][:-4]+f'-{n}.jpg') for n,p in enumerate(q for q in pics if q.width>=1300)];await b.close()
asyncio.run(main())
