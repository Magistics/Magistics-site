# space.py dir [WxH ...] : the short version, every page on every size. Measures gaps, line lengths, small text, small tap areas, overlaps, things cut off. Long pictures of each page go to dir
import asyncio,io,sys,json
from playwright.async_api import async_playwright
from PIL import Image
SIZES=sys.argv[2:] or '320x568 360x780 412x915 600x960 740x360 768x1024 844x390 1024x768 1024x1366 1280x720 1440x900 1920x1080 2560x1440'.split()
PAGES=('','events','community','spotlight','partners','about','lost','conduct','privacy')
JS=r"""()=>{const vis=e=>{const c=getComputedStyle(e);if(c.visibility=='hidden'||c.display=='none'||+c.opacity<.05)return 0;const b=e.getBoundingClientRect();return b.width>1&&b.height>1};
const root=[...document.querySelectorAll('main:not([hidden]),#foot')],Y=scrollY,W=document.documentElement.clientWidth,H=innerHeight,T=[],out=[];
for(const r of root){const w=document.createTreeWalker(r,NodeFilter.SHOW_TEXT);const seen=new Set();while(w.nextNode()){const n=w.currentNode;if(!n.data.trim())continue;let e=n.parentElement;if(e.closest('[hidden],script,style,svg,[aria-hidden=true]')||!vis(e))continue;while(e!==r&&getComputedStyle(e).display.startsWith('inline')&&!/^(A|BUTTON)$/.test(e.tagName))e=e.parentElement;if(seen.has(e))continue;seen.add(e);
 const g=document.createRange();g.selectNodeContents(e);const R=[...g.getClientRects()].filter(b=>b.width>1);if(!R.length)continue;const b={x:Math.min(...R.map(q=>q.left)),r:Math.max(...R.map(q=>q.right)),y:Math.min(...R.map(q=>q.top))+Y,b:Math.max(...R.map(q=>q.bottom))+Y},fs=parseFloat(getComputedStyle(e).fontSize),t=e.textContent.trim().replace(/\s+/g,' '),lh=parseFloat(getComputedStyle(e).lineHeight)||fs*1.4,lines=Math.max(1,Math.round((b.b-b.y)/lh));T.push({...b,fs,t,lines,ch:Math.round(t.length/lines),tag:e.tagName+(e.className&&typeof e.className=='string'?'.'+e.className.split(' ')[0]:''),e})}}
const q=t=>t.t.slice(0,34);
if(document.documentElement.scrollWidth>W)out.push('SIDEWAYS '+document.documentElement.scrollWidth);
for(const t of T){if(t.r>W+1||t.x<-1)out.push(`CUT ${q(t)} ${Math.round(t.x)}..${Math.round(t.r)}`);if(t.fs<12)out.push(`SMALL ${t.fs}px ${q(t)}`);if(t.lines>1&&t.ch>78)out.push(`LONG LINE ${t.ch} ${q(t)}`);
 for(const u of T)if(u!==t&&T.indexOf(u)>T.indexOf(t)&&!t.e.contains(u.e)&&!u.e.contains(t.e)){const ox=Math.min(t.r,u.r)-Math.max(t.x,u.x),oy=Math.min(t.b,u.b)-Math.max(t.y,u.y);if(ox>4&&oy>Math.min(t.fs,u.fs)*.42)out.push(`OVER ${q(t)} | ${q(u)} ${Math.round(oy)}`)}}
for(const a of document.querySelectorAll('main:not([hidden]) a,main:not([hidden]) button,#foot a,header a,header button')){if(a.closest('[hidden]')||!vis(a)||a.closest('p:not(.acts):not(.quick):not(.legal)'))continue;const b=a.getBoundingClientRect();if(b.height<43.5&&a.id!='act')out.push(`TAP ${Math.round(b.width)}x${Math.round(b.height)} ${a.textContent.trim().slice(0,24)}`)}
// empty stretches: between everything that can be seen, text and pictures
const I=[...document.querySelectorAll('main:not([hidden]) img,main:not([hidden]) .still,#foot img,#foot .night')].filter(vis).map(e=>{const b=e.getBoundingClientRect();return{y:b.top+Y,b:b.bottom+Y,t:'[picture]'}}),A=[...T.filter(t=>t.e.tagName!='LI'||1),...I].sort((a,b)=>a.y-b.y);let end=0,last='';const gaps=[];for(const a of A){if(a.y-end>1)gaps.push([Math.round(a.y-end),(last+' > '+a.t).slice(0,70),Math.round(end)]);if(a.b>end){end=a.b;last=a.t.slice(0,30)}}
return{out,gaps:gaps.filter(g=>g[0]>Math.max(110,H*.2)),tall:document.documentElement.scrollHeight,H,cols:T.map(t=>[Math.round(t.x),Math.round(t.y),Math.round(t.r),Math.round(t.b),t.fs,t.tag,t.t.slice(0,40)])}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();A={}
    for s in SIZES:
      W,H=map(int,s.split('x'));c=await b.new_context(viewport={'width':W,'height':H},has_touch=W<900,is_mobile=W<900);await c.add_init_script("try{sessionStorage.short=1}catch(e){}")
      for pg in PAGES:
        g=await c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:200]));await g.goto('http://localhost:8150/'+(pg and '#'+pg));await g.wait_for_function("!document.querySelector('#load')&&!document.documentElement.classList.contains('loading')");await g.wait_for_timeout(1700)
        await g.evaluate("async()=>{for(let y=0;y<document.documentElement.scrollHeight;y+=innerHeight*.8){scrollTo({top:y,behavior:'instant'});await new Promise(r=>setTimeout(r,90))}scrollTo({top:0,behavior:'instant'})}");await g.wait_for_timeout(700)
        r=await g.evaluate(JS);A[f'{s} {pg or "home"}']=r;print(f'== {s} {pg or "home"} {r["tall"]/H:.1f} screens');[print('  ',o) for o in r['out'][:14]];[print('   GAP',*x) for x in r['gaps'][:12]]
        a=Image.open(io.BytesIO(await g.screenshot(type='jpeg',quality=84,full_page=True,timeout=90000)));a.save(f'{sys.argv[1]}/{pg or "home"}-{s}.jpg',quality=86);await g.close()
      await c.close()
    json.dump(A,open(sys.argv[1]+'/all.json','w'));await b.close()
asyncio.run(main())
