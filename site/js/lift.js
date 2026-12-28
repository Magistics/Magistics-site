// Community. A huge stone lies in black water. One light can't lift it. People come out of the dark, each lamp sends one thin line of light up to the stone, and a thousand of them raise it to the angle of the logo. The stone is one half of a square, the light of the people is the other half.
import {THREE,V2,V3,path,ss,seg,lerp,clamp,rng} from './util.js';
import {U,mist,dust,box,lamp,dark,water} from './world.js';
import {cut,stone,steelWord,shade,inkAt} from './stone.js';
import {sparks,bits} from './people.js';
import {lines,pools,farCrowd} from './rays.js';
const K=2.4,T=12,W0=15.7,H0=13.6,A=Math.atan2(H0,W0),CA=Math.cos(A),HY=Math.hypot(W0,H0)*K,XC=5.0,R=Math.PI/180; // the top piece of the logo with its tip at 0,0. K: how big, T: how thick, A: its slope, HY: how long the slope is
// a new part of the stone: one more outline here, one more name in make/lift.py
const PART={left:[[0,0],[0,H0],[XC,H0],[XC,XC*H0/W0]],spotlight:[[XC,XC*H0/W0],[XC,H0],[W0,H0]]},NAME={spotlight:{x:9.45,y:12.42,h:.86}};
export const HOLD=1000,FRONT=200; // how many hold the stone, how many stand in front of it
const HERE=[27.2,2.6]; // the place that is still free
// the way through the crowd, on the floor: x, z
const LANE=[[33,7],[30.5,1.5],[28,-3.4],[24,-5.6],[19.5,-6.2],[15,-6],[11.6,-5.4]];
const near=(x,z,P)=>{let m=1e9;for(let i=0;i<P.length-1;i++){const[a,b]=P[i],[c,d]=P[i+1],ex=c-a,ez=d-b,t=clamp(((x-a)*ex+(z-b)*ez)/(ex*ex+ez*ez));m=Math.min(m,Math.hypot(x-a-ex*t,z-b-ez*t))}return m};
export const lift=async(stage,L,J)=>{const scene=new THREE.Scene(),haze=dust(320,46,1),r=rng(31);
  // ---------------------------------------------------------------- where everyone stands. rank: who comes first
  const P=[];{const st=.535,all=[],wide=[];for(let i=0,x=3.2;x<37.2;x+=st*.866,i++)for(let z=-11.6+(i%2)*st*.5;z<-.4;z+=st){const X=x+(r()-.5)*.24,Z=z+(r()-.5)*.24,d=near(X,Z,LANE);if(d<1.05)continue;if(d<3.3){if(wide.some(q=>Math.hypot(q[0]-X,q[1]-Z)<.86+.5*r()))continue;wide.push([X,Z,d]);continue}all.push([X,Z,d])}
    const mix=all.map(a=>[...a,r()]).sort((a,b)=>a[3]-b[3]).slice(0,HOLD-wide.length).concat(wide.map(a=>[...a,r()])).map(a=>[...a,-a[0]+(r()-.5)*11]).sort((a,b)=>a[4]-b[4]);mix.forEach(([x,z,d],i)=>P.push({x,z,d,yaw:r()*6.28,s0:x/CA,az:z,rank:i,t:0,b:.30+1.9*r()**2.6}));
    // those who stand in front and watch
    const F0=[];for(;F0.length<FRONT;){const x=-3+48*r(),z=16+21*Math.sqrt(r());if(F0.some(q=>Math.hypot(q.x-x,q.z-z)<.95)||Math.hypot(x-22,z-39)<3.2)continue;F0.push({x,z,d:9,yaw:Math.PI+(r()-.5)*.6+(x-21)*.014,t:1,rank:F0.length,u:clamp((x+3)/48),v:clamp((z-16)/21)})}P.push(...F0)}
  const N=P.length,HN=N-FRONT,far=farCrowd(J,P,{defines:{LIFT:1},mirror:stage.vc}),Hn=far.hands,li=lines(N+3,{w:.030,mirror:stage.vc}),po=pools(HN),pts=sparks(N+2),ember=sparks(1);pts.material.uniforms.uSize.value=.045;ember.material.uniforms.uSize.value=.07;ember.material.uniforms.uC.value.set(1,.10,.09);scene.add(far.group,li,po,pts,ember);
  // ---------------------------------------------------------------- the stone, in the parts it opens into
  const root=new THREE.Group(),S={};scene.add(root);for(const n in PART){const d=L.steel[n],w=NAME[n],m=stone(cut(PART[n],T/K,K),{defines:{LIFT:1},u:{uUp:{value:V3()},uUr:{value:V2(0,1)},uGli:{value:.3}},...(w?{ink:shade(d),inkAt:inkAt(d,w)}:{})});if(w){m.word=steelWord(d,{...w,z:.17,k:K});m.add(m.word);m.word.u.uCut.value=-1e4}m.scale.setScalar(K);m.u.uCut.value=-1e4;m.u.uLn.value=.7;root.add(m);S[n]=m}
  const F=water(stage.glass),drops=bits(260,{w:.010,c:[.80,.80,.82],tail:.05,land:p=>{if(p.b>1.1)F.ring(p.x,p.z,.18+.2*Math.random())}});F.material.defines={LIFT:1};scene.add(F,drops,haze);
  const fog=mist([[6,-34,70,11],[42,-36,70,14],[74,-14,50,10],[-26,8,44,7],[24,36,46,4]].map(([x,z,w,h])=>({x,z,w,h})));scene.add(fog);
  let lead=null,full3=null;
  // ---------------------------------------------------------------- how many have come, and how far the stone is up
  const come=p=>{const u=ss(.165,.415,p);return u<=0?0:Math.min(HOLD,Math.pow(HOLD+6,Math.min(1,.10+.9*u)))},rise=n=>A*Math.pow(clamp(n/HOLD),.56);
  const c=(p,a,b,f,w=.64)=>[p,...a,...b,f,w];
  const WAY=[c(0,[61,1.9,27],[37,10.5,-2],56),c(.055,[59.5,1.9,25],[37.5,9.5,-2],56),c(.105,[46.6,1.45,11.6],[43.2,2.4,4],52),c(.15,[46.2,1.5,11.4],[42.6,3.0,1],52),
    c(.205,[49,1.7,17],[43.5,3.0,-1],56),c(.27,[47,2.2,36],[38,6.4,-4],54),c(.345,[31,5,80],[22,12.4,-5],52),c(.42,[20.4,8.5,98],[19.4,12.2,-5],50),c(.50,[19.4,8.2,96],[19,12.2,-5],50),
    c(.535,[33.5,2.4,20],[27,8,-4],58),c(.565,[29.4,1.72,-.6],[22,8,-7],64),c(.592,[24,1.72,-5.6],[15,6.4,-6.4],66),c(.615,[18.6,1.66,-6.2],[12,9.4,-6.0],68),c(.642,[13.6,1.6,-5.7],[23.5,5.4,-6.8],66),c(.678,[13.0,1.6,-5.5],[24,5.0,-6.4],64),
    c(.708,[-9,2.1,-21],[20,9.6,-10.5],56),c(.745,[-11,2.5,-19],[19,10,-10],55),c(.785,[22.2,2.5,48],[24.4,19.4,0],58),c(.87,[22,2.3,44.5],[24.8,20.2,0],58),
    c(.905,[31,2.9,17],[27,6.4,-3],56),c(.945,[29.0,1.02,10.4],[26.9,5.0,-3],58),c(1,[28.6,.92,9.8],[26.9,5.2,-3],58)];
  const tr=(t,i)=>t.map(q=>[q[0],q[i]]),cam=[1,2,3,4,5,6,7,8].map(i=>tr(WAY,i)),MOOD=[[0,.93,.99,1.10,1.0,1,1.01],[.2,.95,.99,1.06,1,1,1.01],[.42,.97,1,1.04,1,1,1],[.7,.95,.99,1.07,1,1,1.02],[.80,1,.99,1,1.01,1,.99],[.92,1.06,.965,.97,1.02,.995,.99],[1,1.06,.965,.97,1.02,.995,.99]],mood=[1,2,3,4,5,6].map(i=>tr(MOOD,i));
  // how bright the lines are and how fast they end in the distance. Far away a thousand of them add up, close by you see each one
  const LK=[[0,1.6],[.16,1.6],[.22,1.3],[.30,.75],[.40,.42],[.50,.42],[.535,.60],[.565,1.0],[.68,1.0],[.708,.42],[.75,.42],[.79,.13],[.87,.13],[.905,.17],[.945,.20],[1,.20]],LF=[[0,.003],[.50,.003],[.535,.03],[.565,.13],[.68,.13],[.708,.012],[.75,.012],[.79,.003],[.87,.003],[.905,.03],[.945,.05],[1,.05]],LP=[[0,.7],[.50,.5],[.56,.50],[.68,.50],[.708,.4],[.80,.16],[1,.16]],
    LIT=[[0,700],[.50,560],[.56,105],[.68,105],[.708,300],[.78,150],[.87,150],[.92,80],[1,80]],SLOPE=[[0,1.2],[.50,1.1],[.56,.42],[.68,.42],[.708,.8],[.79,.5],[.87,.5],[.92,.45],[1,.45]];
  const pos=V3(),at=V3(),q1=V3(),q2=V3(),touch=V3(),M=new THREE.Matrix4(),cutAt=new Float32Array(N).fill(1),win=(p,a,b,c2,d)=>ss(a,b,p)*(1-ss(c2,d,p)),COLS=18,held=new Uint8Array(COLS),close=[];let due=0,up=0,mineOn=0;
  try{if(localStorage.getItem('magistics-light')==='1')mineOn=1}catch(e){}
  const me={scene,haze,water:F,level:1,S,WAY,root,far,li,po,finger:{x:0,y:0,on:0},intro:1,heard:{step:0,drop:0,name:0,pluck:0,tone:0},heat:0,rumble:0,count:0,prep:[.45,.6,0],heavy:[.45,.60],
    people(folk){lead=folk.walker();scene.add(lead);full3=folk.pool(far.kinds,46,{defines:{LIFT:1},u:{uTop:{value:V3()}}});full3.group.forEach(m=>{m.layers.set(5);scene.add(m)});stage.cam.layers.enable(5)},
    get mine(){return mineOn>0},
    tap(){if(me.p<.93||mineOn>0)return false;mineOn=.001;try{localStorage.setItem('magistics-light','1')}catch(e){}me.heard.drop++;F.ring(HERE[0],HERE[1],1);return true},
    update(p,time,dt){me.p=p;const wide=stage.asp>1,v=cam.map(k=>path(k,p)),n=come(p),ph=rise(n),cp=Math.cos(ph),sp=Math.sin(ph),tp=Math.tan(ph),full=n/HOLD,w4=win(p,.40,.43,.50,.525),wS=win(p,.782,.815,.872,.892),wE=ss(.885,.93,p),night=1-ss(.10,.26,p);dark();me.count=n<1?1:Math.min(HOLD,Math.round(n)+1);
      const vel=Math.abs(ph-up)/Math.max(dt,.004),rising=ph>up+1e-5;up=ph;me.rumble+=((vel>.004?.8:0)-me.rumble)*(1-Math.exp(-dt*4));root.rotation.z=ph-A;root.updateMatrixWorld(true);
      // the camera
      const j=(a,b)=>Math.sin(time*a+b)*.6+Math.sin(time*a*1.7+b*2.3)*.4,hs=.05*(1-.6*w4);pos.set(v[0]+j(.31,1)*hs,v[1]+j(.27,4)*hs*.6,v[2]+j(.23,7)*hs);at.set(v[3],v[4],v[5]);const gone=1-ss(0,1,me.intro);if(gone>0)pos.addScaledVector(q1.subVectors(at,pos).normalize(),-6*gone);const tn=Math.tan(v[6]*R/2),fov=2*Math.atan(wide?tn*v[7]:tn*Math.max(1,.525/stage.asp))/R;
      stage.dy=.10;stage.dy0=.12+.05*win(p,.62,.645,.68,.70)+.20*win(p,.70,.722,.755,.782)+.08*win(p,.785,.815,.875,.895)+.36*ss(.895,.945,p);stage.dyw=.44*wE+.10*win(p,.62,.645,.68,.70);stage.dx=me.mid?0:.26+.14*w4;stage.aim(pos,at,fov,1);
      // light: soft boxes for the polished front, and one from above, because the lit slope of the stone shines back on the people
      const zz=p*20;box(0,150+Math.sin(zz)*10,34+6*Math.cos(zz*.7),41,.05,1.9,[1,.98,.97],2.2*(1-.6*wS));box(1,214+Math.sin(zz*.8+1)*12,44,41,.14,1.6,[1,.98,.97],.62*(1-.5*wS));box(2,20,86,0,.9,.9,[1,.99,.97],.9*full*(1-ss(16,40,pos.z)*.6)*(1-.5*wE));box(3,268,16,41,.06,1.1,[1,.98,.97],1.3+1.4*wS);if(p<.3)box(2,352,60,0,.6,.7,[.90,.95,1],1.25*(1-ss(.18,.30,p)));
      U.uLd.value.set(-.42+.58*ss(.2,.4,p),.10,-1).normalize();U.uFa.value.set(.0034,.0036,.0043);U.uFb.value.set(.012,.0126,.015).multiplyScalar((1+full)*(1-.5*wE)+4.6*night).add(q1.set(.016,.0005,.0008).multiplyScalar(wE));U.uFc.value.set(0,0,0);U.uHor.value.set(.026,.027,.032).multiplyScalar((.8+.5*full)*(1-.7*wE)+3.4*night).add(q1.set(.030,.0010,.0014).multiplyScalar(wE));U.uFk.value.set(.0022,5-2*night,60,26-10*night);U.uAmb.value.set(.10,.103,.115);U.uBm.value.set(.010,.0104,.012).multiplyScalar(1-wE);U.uBq.value.set(.14,.10,1,0);U.uHf.value.set(.0034,.32,.8,.0009+.0006*full);U.uMi.value.set(.0030,.0031,.0036).multiplyScalar(1-.4*wE);
      // ---------------------------------------------------------------- the light of everyone who has come
      const soft=n*.05+1.2,f=me.finger,fing=f.on>.03,V=M.multiplyMatrices(stage.cam.projectionMatrix,stage.cam.matrixWorldInverse).elements,asp=stage.asp,rad=.052*(asp<1?1:.7),fx=f.x,fy=f.y,ec=1-Math.exp(-dt*14);const prj=(x,y,z,o)=>{const w=V[3]*x+V[7]*y+V[11]*z+V[15];o[0]=(V[0]*x+V[4]*y+V[8]*z+V[12])/w;o[1]=(V[1]*x+V[5]*y+V[9]*z+V[13])/w;o[2]=w},a=[0,0,0],b=[0,0,0];const hit=new Uint8Array(COLS);let smin=1e9;close.length=0;q1.subVectors(at,pos).setY(0).normalize();const vx=q1.x,vz=q1.z,X0=pos.x,Z0=pos.z,front=p>.195,cone=Math.tan(fov*R/2)*Math.max(asp,.5)*1.3;
      for(let i=0;i<N;i++){const q=P[i],h=Hn[i],dx=q.x-X0,dz=q.z-Z0,d2=dx*dx+dz*dz;let lit;
        if(q.t==0){const room=q.x*tp,k0=clamp((n-q.rank)/soft),k=k0*ss(2.0,2.7,room);lit=room<1.95?-1:k>0?k:clamp((n*1.45+9-q.rank)/(n*.25+7))-1;let ck=1;if(k>.01){const bx=q.s0*cp,by=q.s0*sp-.05;if(q.s0<smin)smin=q.s0;if(fing){prj(h[0],h[1],h[2],a);prj(bx,by,q.az,b);if(a[2]>.1&&b[2]>.1){const ex=(b[0]-a[0])*asp,ey=b[1]-a[1],l2=ex*ex+ey*ey,tt=clamp((((fx-a[0])*asp)*ex+(fy-a[1])*ey)/l2),ux=(fx-a[0])*asp-ex*tt,uy=(fy-a[1])-ey*tt;if(tt>.01&&tt<.99&&ux*ux+uy*uy<rad*rad){ck=tt;hit[Math.min(COLS-1,Math.floor(q.x/37.5*COLS))]=1}}}
            cutAt[i]+=(ck-cutAt[i])*(ck<cutAt[i]?ec*1.6:ec*.45);const cu=cutAt[i]>.985?1:cutAt[i];li.set(i,h[0],h[1],h[2],bx,by,q.az,k*q.b,0,cu);po.set(i,bx,by,q.az,cu<1?.04:k*(.4+.6*q.b))}else{cutAt[i]=1;li.set(i,0,0,0,0,0,0,0);po.set(i,0,0,0,0)}pts.P.setXYZ(i,h[0],k>.02?h[1]:-9,h[2]);pts.K.setX(i,5.5*k)}
        else{const on=clamp((wS*1.25-q.rank/FRONT*.25)*4)*wS;lit=front?.10+.75*on:-1;if(on>.01){const w=NAME.spotlight;q1.set(w.x+(q.u-.5)*7.6,w.y-.43+(.5-q.v)*.12,.2).applyMatrix4(S.spotlight.matrixWorld);li.set(i,h[0],h[1],h[2],q1.x,q1.y,q1.z,on*(1.1+.7*Math.sin(i*7.1)))}else li.set(i,0,0,0,0,0,0,0);pts.P.setXYZ(i,h[0],on>.02?h[1]:-9,h[2]);pts.K.setX(i,5*on)}
        if(full3&&lit>-.02&&d2<330){const go=dx*vx+dz*vz,side=Math.abs(dx*vz-dz*vx);if(go>-1&&side<go*cone+1.6)close.push([d2,i,lit])}far.show(i,lit)}
      if(full3){close.sort((a,b)=>a[0]-b[0]);full3.start();for(let k=0;k<Math.min(close.length,128);k++){const i=close[k][1],w=far.who[i],q=P[i];if(full3.put(w.k,q.x,q.z,q.yaw,w.s,w.t,i*.37%1))far.show(i,-2-clamp(close[k][2]))}full3.done()}
      for(let i=0;i<COLS;i++){if(hit[i]&&!held[i]){me.heard.pluck++;me.heard.tone=i}held[i]=hit[i]}
      // the first one. He stands there from the start, his line touches the front of the stone and nothing moves
      let l=null;const g1=ss(.075,.105,p)*(1-ss(.40,.44,p)),tl=ss(.15,.21,p);if(lead){lead.visible=p<.47;l=lead.put(44,6.4,Math.PI+.42,0,0);q1.set(40.2,5.0,.02).lerp(q2.set(46.6*cp,46.6*sp,-.2),tl);li.set(N,l.x,l.y,l.z,q1.x,q1.y,q1.z,1.3*g1);pts.P.setXYZ(N,l.x,p<.47?l.y:-9,l.z);pts.K.setX(N,9);pts.P.setXYZ(N+1,q1.x,g1>.02?q1.y:-9,q1.z+.05);pts.K.setX(N+1,7*g1);touch.copy(q1)}else li.set(N,0,0,0,0,0,0,0);
      // the place that is still free: a small red lamp on the floor
      mineOn=mineOn>0?Math.min(1,mineOn+dt*.8):0;const rx=HERE[0],rz=HERE[1];{const s0=(rx-.2)/CA,g2=ss(0,1,mineOn),e=Math.max(.17,g2);li.set(N+1,rx,.16,rz,lerp(rx,s0*cp,e),lerp(.16,s0*sp-.05,e),lerp(rz,-.35,e),wE*(g2>.02?6:3.2+1.2*Math.sin(time*2.2)),1,g2>.98?1:2);ember.P.setXYZ(0,rx,wE>.01?.16:-9,rz);ember.K.setX(0,14*wE);if(wE>.01)lamp(1,q2.set(rx,.5+1.2*g2,rz),[1,.045,.06],(13+20*g2)*wE,.5)}
      li.flush();po.flush();far.flush();pts.P.needsUpdate=pts.K.needsUpdate=ember.P.needsUpdate=ember.K.needsUpdate=true;po.u.uX.value.set(cp,sp,0);li.u.uK.value=path(LK,p);li.u.uFar.value=path(LF,p);po.u.uK.value=1.5*path(LP,p);
      // all those lines together: they light the slope from below, the floor, the mist
      const cx=lerp(37,22,ss(0,1,full)),g=Math.sqrt(full),own=1-ss(0,.012,full);if(own>.02&&l){lamp(1,l,[1,.95,.90],4.6*own,1);lamp(0,q2.set(touch.x,touch.y,touch.z+.55),[1,.98,.96],4.2*g1*(1-tl),0)}else if(full>.002)lamp(0,q2.set(cx,Math.max(1.4,cx*tp*.45),-6),[1,.985,.97],path(LIT,p)*g*full**.35*ss(.008,.05,full),0);far.u.uTop.value.set(2.1,2.08,2.05).multiplyScalar((.35+.65*g)*(1-.4*wE));far.u.uRimC.value.set(.05,.05,.052).multiplyScalar(g*(1-.6*wE));
      const sl=path(SLOPE,p);for(const m of Object.values(S)){m.u.uUp.value.set(1.0,.985,.97).multiplyScalar(sl*g);m.u.uUr.value.set(Math.min(smin,HY),HY);m.u.uWet.value=.75*(1-ss(.30,.60,p))+.25;m.u.uGli.value=.22}
      if(full3)full3.group.forEach(m=>{m.u.uTop.value.set(1,.99,.97).multiplyScalar(1.15*g*(1-.55*wS)*(1-.5*wE));m.u.uLit.value=.8;m.u.uRim.value=.4});
      // the part that opens: it slides out, and its name comes out of it
      const o1=ss(.79,.83,p)*(1-ss(.885,.91,p)),nm=ss(.80,.835,p)*(1-ss(.88,.90,p)),sp1=S.spotlight;sp1.position.set(.35*o1,.15*o1,1.6*o1);sp1.u.uRun.value.set(0,ss(.79,.84,p));sp1.u.uLine.value.set(3.4,.10,.15).multiplyScalar(.62*wS);sp1.u.uIn.value=nm;sp1.word.visible=nm>.002;sp1.word.position.z=-.36*(1-nm);sp1.word.u.uK.value=lerp(.05,2.3,ss(.81,.845,p)*(1-ss(.88,.90,p)));
      // water runs off the slope while it rises
      if(rising&&ph>.01&&ph<A-.004){due+=dt*170*clamp(vel*7);while(due>1){due--;const s=lerp(4,HY,Math.random()**.7);drops.toss(s*cp,s*sp-.05,-T*Math.random(),(Math.random()-.5)*.3,-.2,(Math.random()-.5)*.3,1.2+Math.random(),.35+Math.random()*.9)}}drops.tick(dt);
      F.u.uWa.value.set(lerp(.020,.013,full),1.6,1,.35);F.tick(dt);haze.u.uK.value=(.5+.7*full)*(1-.5*wE);fog.u.uK.value=.9+1.3*night;
      const G=stage.glass.g,m=mood.map(k=>path(k,p));G.uShadow.value.set(m[0],m[1],m[2]);G.uHigh.value.set(m[3],m[4],m[5]);G.uRay.value=0;G.uBloom.value=.55;G.uExp.value=1.08;G.uGrain.value=.022;stage.glass.dof=[path([[.05,24],[.105,8],[.15,8],[.21,24],[.53,24],[.57,9],[.68,9],[.71,30],[.78,40],[.89,34],[.94,9],[1,9]],p),win(p,.09,.11,.15,.18)*.04+win(p,.555,.575,.675,.70)*.05+win(p,.80,.82,.87,.89)*.02+win(p,.93,.95,2,3)*.05];
    }};return me};
