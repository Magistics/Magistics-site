// Sound, made here and off until someone taps for it: a low hum, water, steps, drops, stone, and one chord when the four stones become the mark.
export const sound=()=>{let c,out,rev,hum,air,stone,fire,hiss,chord,on=false,noise;const T=()=>c.currentTime,G=(v,to)=>{const g=c.createGain();g.gain.value=v;g.connect(to);return g},F=(type,f,q,to)=>{const b=c.createBiquadFilter();b.type=type;b.frequency.value=f;b.Q.value=q;b.connect(to);return b};
  const make=()=>{c=new(window.AudioContext||window.webkitAudioContext)();const lim=c.createDynamicsCompressor();lim.threshold.value=-14;lim.ratio.value=8;lim.connect(c.destination);out=G(0,lim);
    noise=c.createBuffer(1,c.sampleRate*4,c.sampleRate);const n=noise.getChannelData(0);let b=0;for(let i=0;i<n.length;i++){b=.985*b+.17*(Math.random()*2-1);n[i]=b}
    // a big empty place
    const ir=c.createBuffer(2,c.sampleRate*4.2,c.sampleRate);for(let k=0;k<2;k++){const d=ir.getChannelData(k);let l=0;for(let i=0;i<d.length;i++){const t=i/c.sampleRate;l+=(.55*Math.exp(-t*.9)+.04)*((Math.random()*2-1)-l);d[i]=l*Math.exp(-t*1.25)}}rev=c.createConvolver();rev.buffer=ir;rev.connect(G(.8,out));
    const wind=(f,q,v,rate)=>{const s=c.createBufferSource();s.buffer=noise;s.loop=true;s.playbackRate.value=rate;const g=G(v,out);s.connect(F('bandpass',f,q,g));s.start();return g};
    // hum: a chord of A with the partials a phone can play
    hum=G(.0,F('lowpass',420,.4,out));for(const[f,v,d]of[[55,.30,0],[55.3,.24,0],[110,.20,3],[110.4,.14,-4],[164.8,.075,2],[220.5,.05,-3],[329.6,.022,4]]){const o=c.createOscillator();o.type=f<100?'sine':'triangle';o.frequency.value=f;o.detune.value=d;o.connect(G(v,hum));o.start()}const lfo=c.createOscillator();lfo.frequency.value=.07;lfo.connect(G(.03,hum.gain));lfo.start();
    air=wind(520,.7,.03,1);wind(1900,.8,.006,1.3);stone=wind(95,1.1,0,.55);fire=wind(330,.7,0,.8);hiss=wind(4200,.6,0,2.1);
    // the chord waits behind a closed filter
    const lp=F('lowpass',180,.7,out);chord={g:G(0,lp),f:lp.frequency};chord.g.connect(rev);for(const f of[110,164.81,220,277.18,329.63,440,554.37])for(const d of[-6,5]){const o=c.createOscillator();o.type='sawtooth';o.frequency.value=f;o.detune.value=d;o.connect(G(.028,chord.g));o.start()}};
  const ping=(f,v,len,wet=.8,type='sine',drop=.6)=>{const o=c.createOscillator(),g=G(0,out),t=T();o.type=type;o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(f*drop,t+len*.5);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.004);g.gain.exponentialRampToValueAtTime(.0001,t+len);o.connect(g);g.connect(G(wet,rev));o.start(t);o.stop(t+len+.05)};
  const splash=(v,f=900,len=.28)=>{const s=c.createBufferSource(),g=G(0,out),t=T();s.buffer=noise;s.playbackRate.value=1.4+Math.random()*.5;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.012);g.gain.exponentialRampToValueAtTime(.0001,t+len);s.connect(F('bandpass',f*(.85+.3*Math.random()),.9,g));g.connect(G(.55,rev));s.start(t,Math.random()*3,len+.1)};
  return{get on(){return on},
    async toggle(){if(!c)make();on=!on;if(on){await c.resume()}out.gain.cancelScheduledValues(T());out.gain.setTargetAtTime(on?.85:0,T(),on?.5:.12);if(!on)setTimeout(()=>on||c.suspend(),900);return on},
    hide(h){if(c&&on)h?c.suspend():c.resume()},
    step(){on&&splash(.62)},drop(){if(on){ping(1150+Math.random()*500,.13,.5,1.2,'sine',.72);splash(.16,1700,.12)}},
    // a name is full: a struck bar of steel. Six names, six notes of the chord. The last one is still missing
    note(k){if(!on)return;const f=[110,164.81,220,277.18,329.63,440][k%6];for(const[m,v,l]of[[1,.20,4.2],[2.76,.055,1.9],[5.4,.028,.9],[8.9,.012,.45]])ping(f*m,v,l,1.1,'sine',.995);splash(.12,2600,.09)},
    // a finger in a line of light: a short string, low on the right where the lines are long, high on the left
    pluck(k){if(!on)return;const i=Math.max(0,17-k),f=110*2**(Math.floor(i/5)+[0,2,4,7,9][i%5]/12);for(const[m,v,l]of[[1,.17,1.9],[2,.05,1.1],[3.01,.022,.6]])ping(f*m,v,l,.9,'triangle',.998)},
    // a layer lets go of the stone, or lands on it: something very heavy, far away
    thud(){if(!on)return;ping(118,.34,1.5,1.4,'sine',.36);ping(214,.09,.5,1.2,'triangle',.5);splash(.55,170,.5)},
    // tons of stone go into the water
    crash(){if(!on)return;splash(.85,420,2.6);splash(.42,1500,1.7);splash(.5,190,3.2)},
    // speed: how fast the camera flies past the stones. all: how far the mark has closed, 0 to 1
    set(speed,all,film,heat=0){if(!on)return;const t=T();hum.gain.setTargetAtTime(film?.20:.13,t,.6);air.gain.setTargetAtTime(.028+Math.min(speed,1)*.10,t,.25);stone.gain.setTargetAtTime(Math.min(speed,1)*.55,t,.3);fire.gain.setTargetAtTime(heat*(.10+Math.min(speed,1)*.30),t,.18);hiss.gain.setTargetAtTime(heat*(.010+Math.min(speed,1)*.060),t,.10);chord.g.gain.setTargetAtTime(all*1.5,t,.5);chord.f.setTargetAtTime(180+all*all*3400,t,.35)},
    page(){if(on){ping(82,.5,1.1,.5,'triangle',.55);splash(.3,240,.7)}},click(){on&&ping(196,.10,.6,1)}}};
