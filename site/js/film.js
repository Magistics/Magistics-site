// Home, the film. One person with a lamp walks among four black stones that seem to have nothing to do with each other. From one spot they are the mark.
import {THREE,V3,PIECES,metres,SLOPE,path,ss,seg,lerp,clamp,rng} from './util.js';
import {U,water,dust,mist,box,lamp,dark} from './world.js';
import {cut,stone,steelWord,shade,inkAt,rubble} from './stone.js';
import {sparks,bits} from './people.js';
export const SPOT=V3(0,1.25,150); // the one spot, at eye level
export const K={events:1.9,community:1.35,partners:.9,about:.5};
// where each name sits on its stone: the same space to every edge next to it (events 1.76 m, community 1.16, partners 2.81, about 2.02)
export const WORDS={events:{x:-13.43,y:11.3,h:3.58,turn:SLOPE},community:{x:19.64,y:34.98,h:.924,turn:0},partners:{x:25.9,y:14.05,h:2.3,turn:Math.PI/2},about:{x:3.44,y:2.77,h:1.5,turn:0}};
// the four stones, at any size
export const quarry=(letters,ks=K,under=2.5)=>{const S={};for(const n in ks){const k=ks[n],P=metres(PIECES[n]).map(([x,y],i,a)=>{if(y>.01||!under)return[x,y];const slant=[a[(i+1)%a.length],a[(i+a.length-1)%a.length]].some(b=>b[1]>.01&&Math.abs(b[0]-x)>.1);return[slant?x-under/Math.tan(SLOPE):x,-under]}),T=n=='about'?7:6,w=WORDS[n],m=stone(cut(P,T,k),{ink:shade(letters[n]),inkAt:inkAt(letters[n],w)}),s=steelWord(letters[n],{...w,z:Math.min(.42/k,w.h*.13),k});m.add(s);m.scale.setScalar(k);m.word=s;m.layers.enable(1);s.layers.enable(2);S[n]=m}return S};
// a spot on a word: u along it, v up (1000 is the height of a capital), off metres in front of the stone
const on=(letters,n,u,v,off)=>{const w=WORDS[n],k=K[n],s=w.h/1000,c=Math.cos(w.turn),q=Math.sin(w.turn),a=(u-letters[n].w/2)*s,b=(v-500)*s;return[(w.x+a*c-b*q)*k,SPOT.y*(1-k)+(w.y+a*q+b*c)*k,150*(1-k)+off]};
export const film=(stage,letters)=>{const scene=new THREE.Scene(),haze=dust(320,64,1),S=quarry(letters),W=water(stage.glass),spots=(n,u,v,o)=>on(letters,n,u,v,o);
  for(const n in S){const k=K[n];S[n].position.copy(SPOT).multiplyScalar(1-k);scene.add(S[n])}S.community.u.uDry.value=1;scene.add(W,haze);
  // broken pieces at the foot of the stones
  const r=rng(9),R=[],foot=(x0,x1,z,n,s)=>{for(let i=0;i<n;i++){const q=r(),d=(r()**1.7)*7*s;R.push({x:lerp(x0,x1,q),y:(r()-.62)*.35*s,z:z+.3+d,s:s*(.18+.95*r()**3)*(1-d/(9*s)*.6)})}};foot(-61,-39,-135,46,1.35);foot(20.6,28.8,15,26,.8);foot(-4.6,5.2,75,24,.42);const rub=rubble(R);rub.layers.enable(1);rub.layers.enable(2);scene.add(rub);
  const fog=mist([[-52,-126,44,10],[-20,-118,40,8],[10,-106,46,9],[34,-44,54,11],[-6,-22,44,8],[26,6,44,8],[-14,40,46,8],[20,52,40,7],[-17,70,40,8],[12,86,44,8],[-13,101,38,7],[10,113,34,6],[-10,123,28,5],[12,129,24,4.4]].map(([x,z,w,h])=>({x,z,w,h}))),spray=bits(96,{w:.006,c:[.80,.86,.92],tail:.022}),fling=(x,z,n,v)=>{for(let i=0;i<n;i++){const a=i/n*6.283+Math.random(),q=v*(.35+.65*Math.random());spray.toss(x,.03,z,Math.cos(a)*q*.45,q,Math.sin(a)*q*.45,1.1,3.4)}};scene.add(fog,spray);
  // everyone: they stand left and right of the way to the light, some of them hold a lamp
  const lamps=sparks(170),L=[],g=rng(41);scene.add(lamps);
  for(const[d,a,lp]of[[6.4,-.335,1],[7.6,.33,0],[8.8,-.27,0],[10.2,.285,1],[12.4,-.235,1],[13.5,.245,0],[15,-.29,0],[16.5,.20,1]])L.push({x:a*d,z:150-d,yaw:Math.PI+(g()-.5)*.35,lamp:!!lp,on:g()*.5});
  for(let i=0;i<96;i++){const d=17+64*Math.pow(g(),1.5),s=g()<.5?-1:1,a=s*(.105+(i<62?.24:1.05)*Math.pow(g(),.9));L.push({x:a*d,z:150-d,yaw:Math.PI+(g()-.5)*.7,lamp:g()<.66,on:g()})}
  let lead=null,crowd=null;
  // water that drips from the stone in the air: ten drops, one after another, each makes a ring where it lands
  const TIP=V3(...[13.35,22.95].map((v,i)=>v*1.35+(i?SPOT.y*-.35:0)),-52.7),drip=bits(12,{w:.020,c:[.80,.85,.92],tail:.030});scene.add(drip);const fall=Math.sqrt(TIP.y/4.9),was=Array(12).fill(0);
  // the way: [scroll, x, y, z, look x, look y, look z, angle]
  const A=spots('events',2470,-560,2.1),B=spots('events',2900,720,0),A2=spots('events',2380,-760,3.4),B2=spots('events',2950,640,0);
  const WAY=[[0,...A,...B,50],[.06,...A2,...B2,51],[.17,-26,2.3,-73,-25.5,19,-135,60],[.245,-19,2.4,-52,-20,19,-135,60],[.335,7,2.2,-5,20.5,18,-52,62],[.405,9.6,2.6,1,20.5,17.5,-52,62],[.49,7,2.6,48,19.6,13.4,15,62],[.565,5.4,2.6,56,18.6,13,15,60],[.64,-7.0,2.0,91.5,.8,4.0,75,60],[.71,-5.2,1.7,97,1,4.2,75,60],[.79,8.4,1.7,158.5,3.4,6,90,60],[.90,0,SPOT.y,150,0,8.6,0,58.6],[1,0,SPOT.y,150,0,8.6,0,58.6]];
  const MOOD=[[0,1,1,1.03,1,1,1],[.10,.97,.99,1.05,1,1,1.01],[.20,.96,.99,1.05,.99,1,1.02],[.36,.82,1,1.08,.96,1,1.04],[.52,1.02,.99,.98,1.03,1,.97],[.67,1.03,.99,.95,1.03,1,.95],[.80,.97,.99,1.03,.99,1,1.01],[.90,1.05,.95,.94,1.01,.99,.97],[1,1.14,.90,.90,1.05,.97,.94]],mood=[1,2,3,4,5,6].map(i=>MOOD.map(q=>[q[0],q[i]]));
  const tr=[1,2,3,4,5,6,7].map(i=>WAY.map(q=>[q[0],q[i]])),pos=V3(),at=V3();let lastStep=0;
  const me={scene,haze,water:W,S,rub,lamps,WAY,heard:{step:0,drop:0},finger:{x:0,y:0,on:0},intro:1,
    // the people arrive a moment later than the stones
    people(folk){lead=folk.lead;crowd=folk.crowd(L);scene.add(lead);crowd.group.forEach(m=>scene.add(m))},
    update(p,time,dt){const v=tr.map(k=>path(k,p)),wide=stage.asp>1,all=ss(.885,.965,p),mac=1-ss(.05,.14,p),live=1-ss(.80,.89,p);
      // a hand held camera is never quite still
      const j=(a,b)=>Math.sin(time*a+b)*.6+Math.sin(time*a*1.7+b*2.3)*.4,h=live*lerp(.10,.03,mac);const gone=(1-ss(0,1,me.intro))*mac;pos.set(v[0]+j(.31,1)*h,v[1]+j(.27,4)*h*.6,v[2]+j(.23,7)*h);at.set(v[3],v[4],v[5]);if(gone>0)pos.addScaledVector(V3().subVectors(at,pos).normalize(),-3.2*gone);let fov=v[6];if(wide)fov=lerp(lerp(40,46,1-mac),2*Math.atan(63.6/.5/2/150/stage.asp)*180/Math.PI,ss(.6,.9,p));stage.dy=.12;stage.dy0=.30*mac;stage.aim(pos,at,fov,live);dark();
      const SUN=V3(11.7*4.6,SPOT.y+20.6*4.6,-540),win=(a,b,c,d)=>ss(a,b,p)*(1-ss(c,d,p));
      box(0,168,36,41,.045,2.2,[1,.98,.97],5*(1-all));box(1,206,52,41,.16,1.9,[1,.98,.97],.9*(1-all*.8)*(1-.85*win(.29,.33,.73,.78)));box(2,112,16,0,.05,.9,[1,.97,.96],4*(1-all*.7));box(3,lerp(250,282,ss(.24,.4,p)),24,41,.06,1.3,[1,.98,.97],2.2+3*win(.27,.33,.42,.48));
      U.uLd.value.copy(SUN).sub(pos).normalize();U.uFa.value.set(.0040,.0038,.0043);U.uFb.value.set(.080,.0026,.0042).multiplyScalar(.07+all*1.35);U.uFc.value.set(3.2,.95,.8).multiplyScalar(all*.95);U.uHor.value.set(.0092,.0084,.0086).multiplyScalar(1+all*.9);U.uFk.value.set(lerp(.0022,.0005,all),lerp(9,15,all),lerp(1100,1700,all),18);U.uAmb.value.set(.5,.5,.52).multiplyScalar(1-all*.55);
      U.uBm.value.set(.040,.0020,.0028).multiplyScalar(1-all*.75);U.uBq.value.set(.30,.085,1,0);U.uHf.value.set(lerp(.0050,.0016,all),.5,.8,.00055);U.uMi.value.set(.0036,.0035,.0037).multiplyScalar(1-all*.6);
      const G=stage.glass.g;G.uRay.value=all*.36;G.uBloom.value=.42+.16*all;G.uExp.value=1.12;G.uGrain.value=.022;const s=stage.at(SUN);stage.light.set(s[0],s[1]);stage.glass.dof=[lerp(30,6.3,mac),mac*.075];
      S.events.u.uWet.value=1;S.events.u.uBead.value=1-ss(.10,.17,p);S.community.u.uWet.value=.7;S.about.u.uWet.value=0;S.about.u.uHone.value=1;
      for(const n in S){S[n].word.u.uK.value=lerp(1-.72*mac,.04,all);S[n].u.uLine.value.set(3.4,.10,.15).multiplyScalar(all*.7);S[n].u.uLn.value=3/K[n]}
      // the walker: [from, to, x, z, x, z] and what he does between the places is hidden by the dark
      let x=-30.5,z=-103,yaw=Math.PI-.15,mv=0,step=0,k=1-ss(.255,.285,p),pw=60;
      if(p>.29&&p<.43){x=16.2;z=-46;yaw=Math.PI-.5;k=win(.30,.33,.405,.425);pw=30}
      else if(p>=.43&&p<.585){x=15.6;z=24;yaw=Math.PI+.35;k=win(.432,.46,.565,.583);pw=70}
      else if(p>=.585&&p<.745){const t=seg(.60,.745,p);x=lerp(-7.4,-1.6,t);z=lerp(80.4,82.6,t);step=t*6.2;mv=win(.602,.612,.735,.745);yaw=Math.PI/2-.35;k=win(.59,.615,.72,.742);pw=7}
      else if(p>=.745){const t=ss(.755,.905,p);x=lerp(5.3,1.85,t);z=lerp(143.5,132,t);step=t*12;mv=ss(.757,.772,p)*(1-ss(.885,.905,p));yaw=Math.atan2(1.85-5.3,132-143.5);yaw=lerp(yaw,Math.PI+.02,ss(.88,.91,p));k=ss(.752,.775,p);pw=lerp(22,12,all)}
      const l=lead?lead.put(x,z,yaw,step,mv):V3(x,1.5,z);lamp(0,l,[1,.90,.80],pw*k*(1+.04*Math.sin(time*9)*Math.sin(time*5.3)));
      // his steps ring on the water
      const f=Math.floor(step/.68);if(f!==lastStep){lastStep=f;if(mv>.3&&lead){me.heard.step++;W.ring(x+Math.cos(yaw)*(f&1?.13:-.13),z-Math.sin(yaw)*(f&1?.13:-.13),.55);fling(x+Math.cos(yaw)*(f&1?.13:-.13)+Math.sin(yaw)*.2,z-Math.sin(yaw)*(f&1?.13:-.13)+Math.cos(yaw)*.2,5,1.5)}}
      const P=lamps.P,Q=lamps.K;P.setXYZ(0,l.x,k>.01?l.y:-9,l.z);Q.setX(0,lead?lerp(26,14,all)*k:0);if(crowd)crowd.hands.forEach((q,i)=>{if(i>168)return;const a=ss(.915+q.on*.05,.935+q.on*.05,p);P.setXYZ(i+1,q.x,a>.001?q.y:-9,q.z);Q.setX(i+1,(7+18*q.on)*a)});P.needsUpdate=Q.needsUpdate=true;if(crowd)crowd.group.forEach(m=>{m.visible=all>0;m.u.uSee.value=ss(0,.08,all);m.u.uLit.value=.25});
      // the second light. First it follows the finger, then it reads the words: along the first stone, under the second, up the third. It throws real shadows
      const look=(q,fov,big)=>stage.flame(1,q,V3(q.x,q.y,q.z-1),fov,big);
      if(p<.115){const F=me.finger,a=1-F.on,d=V3(F.x*F.on+(1.12+.16*Math.sin(time*.31))*a,F.y*F.on+(.30+.42*Math.sin(time*.23+1))*a,.5).unproject(stage.cam).sub(stage.cam.position).normalize(),q=V3().copy(stage.cam.position).addScaledVector(d,clamp((-133.75-stage.cam.position.z)/d.z,.5,14));q.z=-133.75;lamp(1,q,[1,.94,.88],lerp(8,3,F.on)*(1-ss(.07,.112,p)),0);look(q,140,.05)}
      else if(p<.275){const q=V3(...spots('events',lerp(-300,7600,ss(.12,.25,p)),470,3.0));lamp(1,q,[.95,.97,1],78*win(.115,.145,.24,.272),.05);look(q,140,.10)}
      else if(p<.445){const q=V3(8,17,-34);lamp(1,q,[.90,.95,1],1500*win(.28,.315,.415,.44),0);stage.flame(1,q,V3(24,40,-52),80,.5)}
      else if(p<.63){const q=V3(23.3,lerp(-1,34,ss(.455,.60,p)),15+2.0);lamp(1,q,[1,.95,.90],34*win(.445,.47,.60,.63),.12);look(q,142,.07)}
      // a low light behind the walker throws him on the stone, twice his size
      if(p>=.63&&p<.745){const q=V3(-7.2,.26,88.2);lamp(1,q,[1,.96,.91],520*win(.625,.655,.72,.744),0);stage.flame(1,q,V3(-.4,2.6,75),84,.05)}
      else if(p>=.745&&all<=.01)stage.flame(0,l,V3(l.x-Math.sin(yaw)*1.2,.25,l.z-Math.cos(yaw)*1.2),140,.05);
      // the drip
      const dr=win(.25,.29,.44,.47);drip.visible=dr>0;if(dr>0){for(let i=0;i<12;i++){const u=((time*.42+i*.382)%1+1)%1,t=u*fall*1.55;const y=TIP.y-4.9*t*t;drip.put(i,TIP.x+Math.sin(i*7)*.12,Math.max(y,.02),TIP.z+Math.cos(i*5)*.12,-9.8*t,y>0?5*dr:0);const dn=y<=0?1:0;if(dn&&!was[i]){me.heard.drop++;W.ring(TIP.x+Math.sin(i*7)*.12,TIP.z,1.5);fling(TIP.x,TIP.z,12,5.5)}was[i]=dn}}
      // the light that comes through the mark lands on the one spot, and people throw their shadows in it
      if(all>.01){const d=V3().copy(SUN).sub(SPOT).normalize();stage.sun(d,V3(3,0,124),46,330);U.uSunC.value.set(1.1,.30,.27).multiplyScalar(all*.45);W.u.uHz.value.set(.15,.012,.013).multiplyScalar(all)}else W.u.uHz.value.set(0,0,0);
      W.u.uWa.value.set(lerp(.030,.022,all),1.6,1,.8*win(.60,.65,.72,.76));if(lead)lead.u.uLit.value=1-.88*win(.62,.655,.72,.745);W.tick(dt);
      spray.tick(dt);fog.u.uK.value=lerp(.9,.75,all)*(1-mac);haze.u.uK.value=lerp(1,7,all);haze.u.uCo.value.set(lerp(1,1.5,all),lerp(.97,.40,all),lerp(.95,.30,all));
      const m=mood.map(k=>path(k,p));G.uShadow.value.set(m[0],m[1],m[2]);G.uHigh.value.set(m[3],m[4],m[5]);
      // some of the lamps in the crowd light the people and the water around them
      if(all>.05&&crowd){const h=crowd.hands[0];lamp(1,V3(h.x,h.y,h.z),[1,.90,.80],5*ss(.93,.97,p),.4)}
    }};return me};
