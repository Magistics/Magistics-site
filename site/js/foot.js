// The end of every page: our name as nine giant stones in still black water, a line of light set into each one, people with lamps at their feet, and the last red light behind them.
// The scene itself (stones split by a program, granite, thousands of real shadows and reflections) is worked out once by a film renderer, make/night/scene.py, and saved as layers: what is always there, and the light of every letter and of the lamps on its own.
// Here the layers are put together again, sharp on any phone, and everything that moves is live: which letter is lit, the water, sparks, mist, dust, the glow, the colours, and a camera that leans a little.
import {THREE,V2,V3,ss,lerp,clamp} from './util.js';
import {U,dust,mist,lamp,dark} from './world.js';
import {bits} from './people.js';
const picture=(src,grey)=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>{const t=new THREE.Texture(i);t.format=grey?THREE.RedFormat:THREE.RGBAFormat;t.colorSpace=THREE.NoColorSpace;t.generateMipmaps=false;t.minFilter=t.magFilter=THREE.LinearFilter;t.needsUpdate=true;t.unpackAlignment=1;ok(t)};i.onerror=no;i.src=src});
const plate=async n=>{const[J,...T]=await Promise.all([fetch(`img/night/${n}.json`).then(r=>r.json()),picture(`img/night/${n}.webp`),...[1,2,3,4].map(k=>picture(`img/night/${n}-${k}.webp`,1))]);return{J,T}};
export const foot=async(stage,d)=>{const scene=new THREE.Scene(),haze=dust(160,40,1),spray=bits(120,{w:.022,c:[1.5,.95,.80],d:[1.2,.16,.10],tail:.05}),spit=bits(40,{w:.012,c:[.80,.84,.9],tail:.03}),on=new Float32Array(9),hot=new Float32Array(9),rings=Array.from({length:8},()=>new THREE.Vector4(0,0,-1,0));
  const u={tB:{value:null},tL:{value:[null,null,null,null]},uMax:{value:V3(3,36,60)},uTop:{value:0},uHy:{value:.6},uAs:{value:V2(1,1)},uF:{value:1},uEye:{value:1.75},uYaw:{value:V2(0,1)},uCam:{value:V3()},uOn:{value:on},uHot:{value:hot},uLamp:{value:1},uLean:{value:0},uRing:{value:rings},uNear:{value:.08},uFar:{value:4000},uUp:{value:0}};
  const sheet=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({uniforms:{...u,uT:U.uT,tW:U.tW,tN:U.tN},vertexShader:`varying vec2 vQ;void main(){vQ=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`varying vec2 vQ;uniform sampler2D tB,tL[4],tW,tN;uniform vec3 uMax,uCam;uniform vec2 uAs,uYaw;uniform float uUp,uTop,uHy,uF,uEye,uOn[9],uHot[9],uLamp,uLean,uNear,uFar,uT;uniform vec4 uRing[8];
    // q: a place in the picture, 0 to 1 from the top left corner
    vec3 low(int k,vec2 q){float y=(q.y-uTop)/(1.-uTop);if(y<=0.)return vec3(0.);float fade=smoothstep(0.,.03,y);y=clamp(y,.0025,.9975);vec3 s;
      #define PART(t) s=vec3(texture2D(t,vec2(q.x,1.-y/3.)).r,texture2D(t,vec2(q.x,1.-(y+1.)/3.)).r,texture2D(t,vec2(q.x,1.-(y+2.)/3.)).r);
      if(k==0){PART(tL[0])}else if(k==1){PART(tL[1])}else if(k==2){PART(tL[2])}else{PART(tL[3])}return s*fade;}
    vec3 lin(vec3 v){return pow(v,vec3(2.4));}
    vec3 sum(vec2 q){vec3 c=lin(texture2D(tB,vec2(q.x,1.-q.y)).rgb)*uMax.x*smoothstep(0.,.10,q.y);
      vec3 a=lin(low(0,q))*uMax.y,b=lin(low(1,q))*uMax.y,e=lin(low(2,q))*uMax.y;float w=dot(a,vec3(uOn[0],uOn[1],uOn[2]))+dot(b,vec3(uOn[3],uOn[4],uOn[5]))+dot(e,vec3(uOn[6],uOn[7],uOn[8])),h=dot(a,vec3(uHot[0],uHot[1],uHot[2]))+dot(b,vec3(uHot[3],uHot[4],uHot[5]))+dot(e,vec3(uHot[6],uHot[7],uHot[8]));
      c+=w*vec3(1.,.955,.91)+h*vec3(1.,.085,.075);return c+pow(low(3,q).x,2.4)*uMax.z*uLamp*vec3(1.,.76,.52);}
    void main(){vec2 q=vec2(vQ.x,1.-vQ.y*uAs.y+uUp);if(q.y<0.){gl_FragColor=vec4(0.,0.,0.,9000.);gl_FragDepth=.99999;return;} // uAs.y: how many picture heights the screen is tall
      vec3 m=low(3,q);float z=m.y>.004?4./(m.y*m.y):9000.;q.x+=uLean*.5*uF/z;m=low(3,q);z=m.y>.004?4./(m.y*m.y):9000.;float wa=m.z;vec2 s=q;
      if(wa>.02){float r=uEye*uF*.5/max((q.y-uHy)*uAs.x,1e-4),x=(q.x-.5)*2.*r/uF;vec2 p=uCam.xz+vec2(uYaw.x*x+uYaw.y*r,-uYaw.x*r+uYaw.y*x); // where on the water this is
        vec2 a=texture2D(tW,p/37.+uT*vec2(.0042,.0031)).rg-.5,b=texture2D(tW,mat2(.8,.6,-.6,.8)*p/13.+uT*vec2(-.011,.013)).rg-.5,e=texture2D(tW,mat2(.36,-.93,.93,.36)*p/4.1+uT*vec2(.031,-.022)).rg-.5;float calm=.35+1.3*texture2D(tN,p*.0061+uT*.0009).r;vec2 n=(a*1.1+b*1.0+e*.35*smoothstep(60.,8.,r))*.012*calm;
        for(int i=0;i<8;i++){vec4 g=uRing[i];if(g.z<0.)continue;vec2 d=p-g.xy;float l=length(d),w=g.z*(1.7+.6*g.w),k=exp(-pow((l-w)*(1.9/(.35+.25*g.w)),2.))*exp(-g.z*.75)/(1.+l*.22)*g.w;n+=d/max(l,.01)*sin((l-w)*(9./(.35+.5*g.w)))*k*.05;}
        float side=dot(n,vec2(uYaw.y,uYaw.x)),deep=dot(n,vec2(uYaw.x,-uYaw.y));vec2 o=vec2(side*.55,abs(deep)*1.1+deep*1.1)*(.30+7./(r+7.))*wa;s=q+vec2(o.x,o.y*uAs.x);if(low(3,s).z<.5)s=q+vec2(o.x,o.y*uAs.x)*.25;s.y=max(s.y,uHy+.0015);}
      vec3 c=sum(s);if(wa>.02){float dn=clamp((q.y-uHy)/(1.-uHy),0.,1.),bl=(.0007+.0020*dn);c=c*.36+(sum(s+vec2(0.,bl))+sum(s-vec2(0.,bl)))*.22+(sum(s+vec2(0.,bl*2.))+sum(s-vec2(0.,bl*2.)))*.10;c*=.88*(1.-.90*smoothstep(.08,.50,dn));}
      gl_FragColor=vec4(c,z);gl_FragDepth=clamp((uFar+uNear)/(uFar-uNear)*.5+.5-uFar*uNear/((uFar-uNear)*z),0.,.99999);}`}));sheet.frustumCulled=false;sheet.renderOrder=-9;scene.add(sheet,haze,spray,spit);
  const fog=mist([[-8,-92,80,9],[46,-84,80,8],[88,-60,80,9]].map(([x,z,w,h])=>({x,z,w,h})))/* all of it behind the letters */;scene.add(fog);
  // the edge of every letter, for the light that runs along it
  const have={},CAP=10,S=CAP/1000,RUN=Array.from({length:9},()=>[]);for(const[l,p]of d.p)for(let i=0;i<p.length;i+=3)RUN[l].push(V3((p[i]*.0876-325)*CAP/87.6,p[i+1]*S,.12));const mid=RUN.map(r=>r.reduce((s,q)=>s+q.x,0)/r.length);
  let now=null,x=0,busy='';const me={scene,haze,on,level:1,intro:1,finger:{x:0,y:0,on:0},prep:[0,1],heard:{step:0,drop:0,name:0},rumble:0,rings,
    // rings where a finger touches the water. Not a real sheet of water, so no mirror picture is drawn for it
    water:{flat:true,ring(X,Z,w=1){const v=rings,i=v.findIndex(q=>q.z<0);v[i<0?0:i].set(X,Z,0,w)}},
    async need(n){if(!have[n]){have[n]=await plate(n)}return have[n]},people(){},
    // the scroll says how many letters are lit, 0 to 1. now: at once
    now(p){x=p*9;for(let i=0;i<9;i++){on[i]=ss(i+.15,i+.95,x);hot[i]=0}},
    update(p,time,dt){dark();const n=stage.asp>1.05?'w':'p',P=have[n]||have[n=='w'?'p':'w'];if(!have[n]&&busy!==n){busy=n;me.need(n).catch(()=>{})}
      const go=p*9-x;x+=clamp(go*(1-Math.exp(-dt*3)),-7*dt,4.2*dt);
      if(P!==now){now=P;const J=P.J;u.tB.value=P.T[0];u.tL.value=P.T.slice(1);u.uMax.value.set(...J.max);u.uTop.value=J.top;u.uHy.value=J.hy;u.uF.value=1/Math.tan(J.fov/2);u.uEye.value=J.pos[1];u.uYaw.value.set(-Math.sin(J.yaw),Math.cos(J.yaw));u.uCam.value.set(...J.pos)}
      // the camera of the picture. Its picture is as wide as the screen and stands on its lower edge
      const J=P.J,c=stage.cam,A=J.w/J.h,k=stage.asp,F=u.uF.value,h=A/k,sh=A*(k<1?Math.max(0,1.72-1/k)*.5:Math.max(0,k-1.95)*.2)/* on a short screen the picture sinks a little, so it stays clear of the links */,low=Math.min(sh,h-J.hy-.14)/* on a very wide screen the letters keep their feet: the sky is cut, never the water */,lean=(stage.sway.x*.5+Math.sin(time*.23)*.35)*.32;u.uAs.value.set(A,h);u.uUp.value=-low;u.uLean.value=lean;
      const sx=Math.cos(J.yaw),sz=-Math.sin(J.yaw);c.position.set(J.pos[0]+sx*lean,J.pos[1],J.pos[2]+sz*lean);c.up.set(0,1,0);c.lookAt(c.position.x-Math.sin(J.yaw),c.position.y,c.position.z-Math.cos(J.yaw));c.near=.08;c.far=4000;c.fov=2*Math.atan(1/(F*k))*180/Math.PI;c.aspect=k;c.updateProjectionMatrix();const m=c.projectionMatrix.elements;m[8]=0;m[9]=-(2*(1-J.hy-low)/h-1);c.projectionMatrixInverse.copy(c.projectionMatrix).invert();c.updateMatrixWorld();U.uPix.value=2/(F*k)/stage.res.y;
      // letters: each one catches red first, then turns white. A finger on a letter makes it flare
      let lit=0;const f=me.finger;for(let i=0;i<9;i++){const a=ss(i+.15,i+.95,x),b=ss(i+.05,i+.45,x)*(1-ss(i+.6,i+2.1,x)),q=V3(mid[i],CAP*.45,0).project(c),near=f.on*Math.exp(-((f.x-q.x)**2*26+(f.y-q.y)**2*7)),fl=1+.05*Math.sin(time*2.1+i*1.7)*Math.sin(time*1.3+i);on[i]=(.050*a+.075*near)*fl;hot[i]=.20*b+.05*near;if(a>.5)lit=i+1}
      if(lit>me.heard.name)me.heard.name=lit;else if(x<.2)me.heard.name=0;
      // sparks where the light runs along the edge
      const i=Math.min(8,Math.floor(x)),fr=x-i;if(go>.02&&x<8.98&&dt>0){const r=RUN[i],n=Math.max(1,Math.round(dt*120));for(let j=0;j<n;j++){const a=r[Math.floor(((fr*.9+Math.random()*.12)%1)*r.length)],v=1.5+Math.random()*4.5,t=Math.random()*6.283;spray.toss(a.x,a.y,a.z,Math.cos(t)*v*.7,Math.sin(t)*v*.7+1.4,1+Math.random()*3,.35+Math.random()*.7,2.4)}}
      if(Math.random()<dt*.9){const q=Math.random()*46-30;me.water.ring(q,3+Math.random()*14,.25+Math.random()*.3)}
      for(const q of rings)if(q.z>=0){q.z+=dt;if(q.z>6)q.z=-1}spray.tick(dt);spit.tick(dt);
      u.uLamp.value=.085*(1+.06*Math.sin(time*7.3)*Math.sin(time*4.1));
      // what mist and dust see: the red light behind the first letters
      const W=stage.glass.g;U.uLd.value.set(-Math.sin(J.yaw)*1-.10,.03,-Math.cos(J.yaw)).normalize();U.uFa.value.set(.001,.001,.0012);U.uFb.value.set(.10,.0024,.0038);U.uFc.value.set(.9,.18,.13);U.uFk.value.set(0,18,300,20);U.uHor.value.set(0,0,0);U.uHf.value.set(0,.5,.8,0);U.uMi.value.set(.0020,.0012,.0014);
      fog.u.uK.value=.62;haze.u.uK.value=1.1;W.uRay.value=0;W.uBloom.value=.34;W.uExp.value=1.15;W.uGrain.value=.016;W.uShadow.value.set(1.03,.97,.98);W.uHigh.value.set(1.01,1,.985);stage.glass.dof=[40,0]}};
  await me.need((stage.asp||innerWidth/innerHeight)>1.05?'w':'p');return me};
