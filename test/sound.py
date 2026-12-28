# sound.py out.wav: records what the page plays while someone scrolls from the top to the light, then checks the levels
import asyncio,base64,re,sys,wave
import numpy as np
from playwright.async_api import async_playwright
NM='/home/claude/work/plan/node_modules/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context();pg=await c.new_page();pg.on('pageerror',lambda e:print('ERR',str(e)[:900]));pg.on('console',lambda m:print(m.type,m.text[:200]))
    await pg.goto('http://localhost:8150/dev.html',wait_until='commit')
    r=await pg.evaluate('''async()=>{const con=AudioNode.prototype.connect,L=[],R=[];let sr=0;AudioNode.prototype.connect=function(d,...a){const o=con.call(this,d,...a);if(d instanceof AudioDestinationNode&&!this.__tap){const c=this.context;sr=c.sampleRate;const s=c.createScriptProcessor(4096,2,2);s.__tap=true;s.onaudioprocess=e=>{L.push(new Float32Array(e.inputBuffer.getChannelData(0)));R.push(new Float32Array(e.inputBuffer.getChannelData(1)))};con.call(this,s);con.call(s,c.destination)}return o};
      const{sound}=await import('./js/sound.js'),s=sound(),w=ms=>new Promise(r=>setTimeout(r,ms));const log=[];log.push(await s.toggle());
      const T0=performance.now(),mark=n=>log.push([n,((performance.now()-T0)/1000).toFixed(1)]);mark('still');for(let i=0;i<30;i++){s.set(0,0,true);await w(100)}
      mark('scroll');for(let i=0;i<30;i++){s.set(.6,0,true);await w(100)}mark('drops');for(let i=0;i<12;i++){s.set(0,0,true);s.drop();await w(260)}mark('steps');for(let i=0;i<6;i++){s.set(.1,0,true);s.step();await w(520)}
      mark('metal');for(let i=0;i<30;i++){s.set(.5,0,true,1);await w(100)}mark('metal, still');for(let i=0;i<15;i++){s.set(0,0,true,1);await w(100)}mark('names');for(let i=0;i<6;i++){s.set(.1,0,true,.3);s.note(i);await w(900)}mark('chord');for(let i=0;i<45;i++){s.set(.1,Math.min(1,i/25),true);await w(100)}mark('page');s.page();await w(1500);mark('click');s.click();await w(700);log.push(await s.toggle());mark('off');await w(900);
      const cat=a=>{const n=a.reduce((x,y)=>x+y.length,0),o=new Int16Array(n);let k=0;for(const f of a)for(const v of f)o[k++]=Math.max(-32767,Math.min(32767,v*32767));return o};const l=cat(L),q=cat(R),z=new Int16Array(l.length*2);for(let i=0;i<l.length;i++){z[i*2]=l[i];z[i*2+1]=q[i]}const u=new Uint8Array(z.buffer);let str='';for(let i=0;i<u.length;i+=32768)str+=String.fromCharCode(...u.subarray(i,i+32768));return[sr,log,btoa(str)]}''')
    sr,log,d=r;a=np.frombuffer(base64.b64decode(d),dtype=np.int16).reshape(-1,2);w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(int(sr));w.writeframes(a.tobytes());w.close();print(sr,log,'%.1f s'%(len(a)/sr))
    f=a.astype(np.float32)/32768;m=[x for x in log if isinstance(x,list)]
    for i,(n,t) in enumerate(m):
      s0=int(float(t)*sr);s1=int(float(m[i+1][1])*sr) if i+1<len(m) else len(f);x=f[s0:s1];print('%-13s loudness %.1f dB  peak %.2f'%(n,20*np.log10(np.sqrt((x**2).mean())+1e-9),np.abs(x).max() if len(x) else 0))
    await b.close()
asyncio.run(main())
