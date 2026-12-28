// The page for wrong links. The logo stands there with one stone missing, and one person with a lamp looks at the hole. Scroll, and the stone comes up out of the water and closes the logo. The evening goes out, and lamps go on all around: the page isn't here, but we are.
import {THREE,V3,ss,lerp,clamp,io,rng} from './util.js';
import {U,water,dust,mist,box,lamp,dark} from './world.js';
import {bits,sparks} from './people.js';
import {quarry} from './film.js';
const Z=.35,IN=.66,N=84; // Z: from metres of the logo to metres here. IN: when the stone is back in its place. N: how many people turn out to be there
const MID={events:[-10,18.2],community:[19.6,32],partners:[23.4,18],about:[3.6,6.4]},HIGH={events:36.6,community:36.6,partners:35.1,about:16.3},NAMES=['events','community','partners','about'];
// the lines of light between the stones cross on the floor. That is where the one person stands
const SUN=V3(.090,.196,-1).normalize(),SPOT=[4.1+SUN.x/SUN.y*7.2*-1,7.2*-SUN.z/SUN.y];
export const lost=(stage,letters)=>{const scene=new THREE.Scene(),haze=dust(300,60,1),S=quarry(letters,{events:Z,community:Z,partners:Z,about:Z}),P={},W=water(stage.glass,{u:{uSw:{value:new THREE.Vector4(0,0,0,0)},uHo:{value:new THREE.Vector4(0,0,0,9)}}});W.material.defines={YEAR:1,LOST:1};scene.add(W,haze);
  for(const n of NAMES){const g=new THREE.Group(),m=S[n];m.position.set(-MID[n][0]*Z,-MID[n][1]*Z,0);g.add(m);scene.add(g);P[n]=g;m.u.uLn.value=1.7}
  const spray=bits(320,{w:.013,c:[.80,.74,.76],tail:.055,land:p=>{if(p.b>1.2&&Math.random()<.12)W.ring(p.x,p.z,.4+.5*Math.random())}}),fog=mist([[-30,-44,70,9],[22,-36,66,8],[-4,-26,60,6]].map(([x,z,w,h])=>({x,z,w,h}))),dots=sparks(N+1);scene.add(spray,fog,dots);
  // everyone else: a loose ring around the one person. They look at him, and each of them holds a lamp. on: the near ones light it first
  const r=rng(29),L=[],D0=70;for(let t=0;L.length<N&&t<9000;t++){const narrow=L.length<52,z=6+44*r(),w=narrow?(D0-z)*.168:27,x=SPOT[0]+(r()*2-1)*w,d=Math.hypot(x-SPOT[0],(z-SPOT[1])*.8);if(d<4.6||z>SPOT[1]&&Math.abs(x-SPOT[0])<2.1||!narrow&&Math.abs(x)<(D0-z)*.14||L.some(q=>Math.hypot(q.x-x,q.z-z)<1.15))continue;L.push({x,z,yaw:Math.atan2(SPOT[0]-x,SPOT[1]-z)+(r()-.5)*.5,lamp:true,on:clamp((d-4.6)/25)*.8+.2*r()})}
  let lead=null,crowd=null,born=0,late=false,due=0,surge=0,phase=0,hit=9,was=0,p0=0;const pos=V3(),at=V3(),q=V3();
  // where the outline of the stone cuts a level: from where to where it stands in the water
  const cutAt=(m,y)=>{m.updateWorldMatrix(true,false);const Q=m.geometry.userData.P.map(([a,b])=>V3(a,b,0).applyMatrix4(m.matrixWorld)),X=[];for(let i=0;i<Q.length;i++){const a=Q[i],b=Q[(i+1)%Q.length];if((a.y>y)!==(b.y>y))X.push(a.x+(b.x-a.x)*(y-a.y)/(b.y-a.y))}return X.sort((a,b)=>a-b)};
  const me={scene,haze,water:W,level:1,S,heard:{step:0,drop:0,thud:0,crash:0},rumble:0,intro:1,prep:[.5,.9,0],heavy:[0,.92],miss:'about',mid:false,
    people(folk){lead=folk.walker();crowd=folk.crowd(L);born=late?0:1;scene.add(lead);crowd.group.forEach(m=>{m.layers.disable(1);scene.add(m)})},
    update(p,time,dt){const wide=stage.asp>1,n0=NAMES.includes(me.miss)?me.miss:'about',up=ss(.07,.545,p),back=io(ss(.555,IN,p),2),done=ss(IN-.01,IN+.13,p),eve=1-ss(IN-.16,IN-.01,p);dark();
      // ---------------------------------------------------------------- the four stones. One of them starts under the water, in front of its place
      const H=HIGH[n0]*Z+1.6,y=-H*(1-up),jump=Math.abs(p-p0)>.15,speed=jump?0:(up-was)/Math.max(dt,.004),closes=!jump&&p>=IN-.004&&p0<IN-.004;was=up;p0=p; // a jump is not a movement: nothing splashes
      for(const n of NAMES){const g=P[n],m=S[n],x0=MID[n][0]*Z,y0=MID[n][1]*Z,mine=n===n0,k=mine?1-back:0,sw=k*ss(0,.12,up);g.position.set(x0,y0+(mine?y:0),mine?3.0*k:0);g.rotation.set(sw*.05*Math.sin(up*5+1),sw*(.20-.10*Math.sin(time*.5)),sw*.045*Math.sin(up*7));g.visible=!mine||up>.001;
        const u=m.u;u.uWet.value=mine?1-.6*ss(IN,IN+.2,p):.45;u.uDry.value=n=='community'?1:0;u.uRun.value.set(0,mine?1:ss(IN-.005,IN+.12,p));u.uLine.value.set(3.4,.10,.15).multiplyScalar(mine?.75*ss(.60,IN,p):.75*done);m.word.u.uK.value=lerp(1.25,1.0,done)}
      // ---------------------------------------------------------------- camera
      const fov=wide?31:36,D=wide?58:clamp(12.6/(Math.tan(fov*Math.PI/360)*stage.asp),62,84),low=ss(.05,.9,p),j=(a,b)=>Math.sin(time*a+b)*.6+Math.sin(time*a*1.7+b*2.3)*.4;hit=Math.max(0,hit+dt);const sh=hit<1.6?Math.exp(-hit*4.2)*Math.sin(hit*46)*.10:0;
      pos.set(.35+j(.21,1)*.35,lerp(7.4,5.6,low)+j(.17,4)*.18+sh,D*lerp(1.015,.965,low)+(1-ss(0,1,me.intro))*(1-ss(0,.1,p))*5);at.set(.2,wide?2.6:5.4,0);stage.dy=.10;stage.dy0=wide?0:.33;stage.dyw=wide?.04:0;if(me.mid){stage.dx=stage.dy0=stage.dyw=0}stage.aim(pos,at,fov,1);
      // ---------------------------------------------------------------- light: a low sun right behind the hole. What falls through draws the missing stone on the floor
      const hx=MID[n0][0]*Z,glow=V3(lerp(hx*.42+2.3,4.1,done),7.1,-6),all=lerp(eve,.80*done,done);
      U.uLd.value.copy(glow).sub(pos).normalize();U.uFa.value.set(.0038,.0034,.0039);U.uFb.value.set(.080,.0026,.0042).multiplyScalar(.16+1.05*all);U.uFc.value.set(3.2,.95,.8).multiplyScalar(all*lerp(.62,.9,done));U.uHor.value.set(.0092,.0080,.0082).multiplyScalar(1+.6*all);U.uFk.value.set(.0018,lerp(17,22,done),lerp(2100,1500,done),16);U.uAmb.value.set(.40,.40,.42).multiplyScalar(1-.35*eve);U.uBm.value.set(.030,.0015,.0021).multiplyScalar(1-eve*.6);U.uBq.value.set(.22,.10,1,0);U.uHf.value.set(.0006,.6,.8,.0004);U.uMi.value.set(.0036,.0032,.0034);
      box(0,176,30,41,.06,1.8,[1,.98,.97],4.5);box(1,214,46,41,.15,1.8,[1,.98,.97],.9);box(2,112,16,0,.05,.9,[1,.97,.96],3);box(3,262,20,41,.07,1.2,[1,.98,.97],2.4);
      stage.sun(SUN,V3(0,6.3,-1),14.5,90);const sk=Math.max(eve,.30*done);U.uSunC.value.set(1.1,.30,.27).multiplyScalar(sk*.9);W.u.uHz.value.set(.23,.020,.024).multiplyScalar(sk);W.u.uHo.value.set(hx-1,1,.95*eve,8);W.u.uWa.value.set(.026,1.6,1,.5);
      // ---------------------------------------------------------------- the one person, and everyone
      const[sx,sz]=SPOT;if(!lead&&me.intro>.05&&me.intro<1)late=true;born=Math.min(1,born+dt*2.2); // whoever comes late steps out of the dark
      let l=V3(sx,1.5,sz);if(lead){l=lead.put(sx,sz,Math.PI+.05*Math.sin(time*.4),0,0);lead.u.uSee.value=born;lead.u.uLit.value=.9}
      lamp(0,l,[1,.90,.80],(lead?born:0)*lerp(5,9,done)*(1+.04*Math.sin(time*9)*Math.sin(time*5.3)));dots.P.setXYZ(0,l.x,lead?l.y:-9,l.z);dots.K.setX(0,14*born);
      const T=.635,near=ss(T+.01,T+.16,p);if(crowd){const k=ss(T-.01,T+.035,p);crowd.group.forEach(m=>{m.visible=k>0;m.u.uSee.value=k;m.u.uLit.value=.30;m.u.uRim.value=.8});crowd.hands.forEach((h,i)=>{const a=ss(T+h.on*.20,T+.022+h.on*.20,p);dots.P.setXYZ(i+1,h.x,a>.001?h.y:-9,h.z);dots.K.setX(i+1,(8+7*(i*.618%1))*a*(1+.05*Math.sin(time*7+i*3)))})}dots.P.needsUpdate=dots.K.needsUpdate=true;
      if(near>0)lamp(1,V3(SPOT[0],4.6,SPOT[1]-1),[1,.88,.76],46*near,.25);
      // ---------------------------------------------------------------- water runs off the stone, and the floor feels it
      const mv=clamp(Math.abs(speed)*3.2)*(up>.002&&up<.999?1:0),m0=S[n0],zf=P[n0].position.z;me.rumble+=((mv>.02?.35+.65*mv:0)+(back>.01&&back<.99?.5:0)-me.rumble)*(1-Math.exp(-dt*5));
      if(mv>.02){const X=cutAt(m0,.03);due+=dt*430*mv;while(due>1){due--;const i=Math.floor(Math.random()*(X.length>>1))*2;if(X.length>1){const x=lerp(X[i],X[i+1],Math.random()),s=Math.random();spray.toss(x,.04,zf+.12,(Math.random()-.5)*1.6,.6+5.2*s**4,.3+1.6*Math.random(),1.5,.25+1.5*Math.random()**2);if(Math.random()<.02)W.ring(x,zf+.5,.8+.9*Math.random())}}
        // what has left the water still drips, from its lower edge
        const Q=m0.geometry.userData.P,i=Math.floor(Math.random()*Q.length),a=Q[i],b=Q[(i+1)%Q.length];if(b[0]!==a[0]&&Math.random()<dt*60){q.set(lerp(a[0],b[0],Math.random()),0,0);q.y=lerp(a[1],b[1],(q.x-a[0])/(b[0]-a[0]));q.applyMatrix4(m0.matrixWorld);if(q.y>.3)spray.toss(q.x,q.y,q.z+.05,0,0,0,2,1.6)}}
      if(closes){hit=0;me.heard.thud++;surge=1;const X=cutAt(m0,.05);for(let i=0;i+1<X.length;i+=2)for(let k=0;k<44;k++)spray.toss(lerp(X[i],X[i+1],Math.random()),.05,.15,(Math.random()-.5)*2.4,1.5+3.4*Math.random(),1+3.2*Math.random(),1.4,.8+1.2*Math.random());for(const x of[-6,2,8])W.ring(x,1.2,2.2)}
      surge=Math.max(surge*Math.exp(-dt*.8),.55*mv);phase+=dt*2.6;W.u.uSw.value.set(MID[n0][0]*Z,zf,.10*surge,phase);W.tick(dt);spray.tick(dt);
      // ---------------------------------------------------------------- the picture as a whole
      const g=stage.glass.g;fog.u.uK.value=.75;haze.u.uK.value=.8+.5*all;haze.u.uCo.value.set(1+.4*all,.97-.5*all,.95-.6*all);g.uRay.value=lerp(.16,.30,done)*all;const s=stage.at(glow);stage.light.set(s[0],s[1]);g.uBloom.value=.46;g.uExp.value=1.12;g.uGrain.value=.022;g.uShadow.value.set(lerp(1.10,1.02,done),lerp(.92,.97,done),lerp(.92,1,done));g.uHigh.value.set(1.04,.98,.96);stage.glass.dof=[D,0]}};return me};
