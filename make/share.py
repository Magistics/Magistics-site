# The picture that WhatsApp, LinkedIn, Discord and X show when someone sends the link: the end of the Home film, seen from a little further back.
# python3 make/share.py out.jpg [none|top|low]   Needs the site served on port 8150 with dev.html next to index.html, and playwright.
import asyncio,io,os,re,sys
from playwright.async_api import async_playwright
from PIL import Image
OUT=sys.argv[1] if len(sys.argv)>1 else 'site/share.jpg';NAME=sys.argv[2] if len(sys.argv)>2 else 'low' # low: with the name at the bottom, the one in use
HERE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site')
WM=open(os.path.join(HERE,'..','make','wm.svg')).read();D=re.search(r' d="([^"]+)"',WM).group(1)
CSS={'none':None,'top':('top:44px','linear-gradient(180deg,rgba(5,5,6,.55),transparent 26%)'),'low':('bottom:38px','linear-gradient(0deg,rgba(5,5,6,.92),rgba(5,5,6,.62) 14%,transparent 34%)')}[NAME]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=await b.new_context(viewport={'width':1200,'height':630},device_scale_factor=2);g=await c.new_page()
        await g.goto('http://localhost:8150/dev.html');await g.wait_for_function('window.ready',timeout=90000)
        await g.evaluate("([p,c])=>{st.dx=0;size(2);for(let i=20;i>0;i--)f.update(p,4-i*.033,.033);look(p,4,c)}",[1,[0,1.25,150,0,CAM[0],0,CAM[1]]])
        if CSS:await g.evaluate("([d,at,bg])=>{document.body.insertAdjacentHTML('beforeend',`<div style=\"position:fixed;inset:0;background:${bg}\"></div><svg viewBox=\"212 684 658 98\" style=\"position:fixed;left:50%;${at};width:372px;transform:translateX(-50%)\"><path fill=\"#f4f4f2\" d=\"${d}\"/></svg>`)}",[D,*CSS])
        im=Image.open(io.BytesIO(await g.screenshot(type='png',timeout=120000))).convert('RGB').resize((1200,630),Image.LANCZOS);await b.close()
    for q in(88,84,80,76):
        im.save(OUT,quality=q,progressive=True,subsampling=0 if q>84 else 2)
        if os.path.getsize(OUT)<290000:break
    print(OUT,im.size,os.path.getsize(OUT),'bytes, quality',q)
CAM=(15.2,28) if NAME!='low' else (12.6,28.4)
asyncio.run(main())
