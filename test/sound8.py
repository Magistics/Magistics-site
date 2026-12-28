# the page for wrong links with the sound on: the rumble while the stone comes up, one heavy knock when it is in place, the chord when the light breaks through
import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    c=await b.new_context(viewport={'width':360,'height':640},has_touch=True,is_mobile=True);pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:600]))
    # listen at the very end of the sound path
    await pg.add_init_script("(()=>{const C=AudioContext.prototype,D=Object.getOwnPropertyDescriptor(BaseAudioContext.prototype,'destination').get,cn=AudioNode.prototype.connect;AudioNode.prototype.connect=function(t,...a){if(t===D.call(this.context)&&!window.__an){const an=window.__an=this.context.createAnalyser();an.fftSize=4096;cn.call(this,an)}return cn.call(this,t,...a)};window.__lv=()=>{if(!window.__an)return 0;const d=new Float32Array(4096);__an.getFloatTimeDomainData(d);let s=0;for(const v of d)s+=v*v;return Math.sqrt(s/4096)}})()")
    await pg.goto('http://localhost:8150/index.html#evnts');await pg.wait_for_function("window.__home&&!document.querySelector('#load')",timeout=60000);await pg.tap('#snd');await pg.wait_for_timeout(1500);print(await pg.evaluate("document.querySelector('#snd').textContent"))
    for i in range(0,61):
      await pg.evaluate("k=>{const f=__home.films.find(f=>f.n=='lost');scrollTo(0,f.top+f.len*k)}",i/60);await pg.wait_for_timeout(170)
      if i%4==0:print(await pg.evaluate("()=>{const s=__home.sets.lost;return[+__home.live.p.toFixed(3),'rumble',+s.rumble.toFixed(2),'knock',s.heard.thud,'loudness',+__lv().toFixed(4)]}"))
    await pg.wait_for_timeout(1500);print('the end, loudness',await pg.evaluate("+__lv().toFixed(4)"))
    for i in range(60,-1,-3):await pg.evaluate("k=>{const f=__home.films.find(f=>f.n=='lost');scrollTo(0,f.top+f.len*k)}",i/60);await pg.wait_for_timeout(120)
    print('back up: knocks',await pg.evaluate("__home.sets.lost.heard.thud"));await b.close()
asyncio.run(main())
