// The mark taken apart. One stone at a time comes to you, turns and shows its name. In the end they close again.
import {THREE,V3,ss,lerp,clamp,io} from './util.js';
import {bits,sparks} from './people.js';
import {U,dust,box,lamp,dark} from './world.js';
import {quarry} from './film.js';
export const ORDER=['events','community','partners','about'];
const MID={events:[-10,18.2],community:[19.6,32],partners:[23.4,18],about:[3.6,6.4]};
// how each stone stands when it is its turn: size, turn, tilt, roll, shift
const HERO={events:[.84,.36,.05,0,[0,0]],community:[1.84,.46,-.10,.02,[-.6,0]],partners:[.96,.56,.04,0,[1,-1]],about:[1.62,.46,-.06,0,[1,0]]};
// where the others wait meanwhile
const AWAY={events:[-34,14,-52,.7,.2,-.3],community:[30,40,-60,-.6,.5,.5],partners:[42,-6,-46,-.9,-.2,.25],about:[-30,-22,-40,.8,-.5,.4]};
const Z=.35; // everything below is in metres of the mark; in the world the stones are this much smaller, so their grain and their broken sides read larger
export const START=.115,EACH=.185,END=START+EACH*4; // which part of the scroll belongs to which stone
// the colour of the dark and of the light for each stone, the same as on its place in the film, and red in the end
const MOOD={none:[.98,.99,1.03,1,1,1.01],events:[.95,.99,1.06,.99,1,1.02],community:[.88,.98,1.11,.95,1,1.05],partners:[1.03,.99,.97,1.04,1,.96],about:[1.05,.99,.93,1.05,1,.93],end:[1.12,.92,.92,1.04,.98,.96]},LIGHT={events:[.95,.97,1],community:[.86,.94,1],partners:[1,.95,.88],about:[1,.92,.82]};
export const mark=(stage,letters)=>{const scene=new THREE.Scene(),haze=dust(420,44,1),S=quarry(letters,{events:Z,community:Z,partners:Z,about:Z},0),P={},root=new THREE.Group();root.scale.setScalar(Z);scene.add(haze,root);
  for(const n in S){const g=new THREE.Group();S[n].scale.setScalar(1);S[n].position.set(-MID[n][0],-MID[n][1],3);g.add(S[n]);root.add(g);P[n]=g;S[n].u.uDry.value=1;S[n].u.uCut.value=-1e4;S[n].word.u.uCut.value=-1e4;S[n].u.uLn.value=.55;S[n].u.uWet.value=.35}
  // the head of the red line: where it is right now on the edge of a stone
  const RIM={},ran={};for(const n in S){const Q=S[n].geometry.userData.P,L=Q.map((a,i)=>{const b=Q[(i+1)%Q.length];return Math.hypot(b[0]-a[0],b[1]-a[1])});RIM[n]={Q,L,all:L.reduce((a,b)=>a+b)};ran[n]=0}
  const head=(n,u)=>{const{Q,L,all}=RIM[n];let d=clamp(u,0,.9999)*all,i=0;while(d>L[i])d-=L[i++];const a=Q[i],b=Q[(i+1)%Q.length],tx=(b[0]-a[0])/L[i],ty=(b[1]-a[1])/L[i];return[S[n].localToWorld(V3(a[0]+tx*d-ty*.11,a[1]+ty*d+tx*.11,.10)),V3(tx,ty,0).applyQuaternion(P[n].quaternion)]};
  const hot=bits(180,{w:.006,c:[1,.60,.50],d:[1,.09,.08],tail:.042,drag:2.8}),tip=sparks(1);tip.material.uniforms.uC.value.set(1,.55,.5);tip.material.uniforms.uSize.value=.03;scene.add(hot,tip);let due=0;const was=V3();
  const q0=new THREE.Quaternion(),q1=new THREE.Quaternion(),e=new THREE.Euler(),pos=V3(),at=V3();let who=null;
  let host=null;const hand=sparks(1);hand.P.setY(0,-9);scene.add(hand);
  return{scene,haze,S,P,get who(){return who},
    // someone stands in the open door in the end, and leaves room beside him
    people(folk){host=folk.crowd([{x:4.72,z:2.1,yaw:.12,s:1.5,lamp:true,on:0}]);host.group.forEach(m=>{m.visible=false;scene.add(m)})},
    update(p,time,dt){const wide=stage.asp>1,C=V3(0,18,0);dark();const w={};let sum=0;who=null;
      ORDER.forEach((n,i)=>{const a=START+EACH*i;w[n]=io(ss(a-.035,a+.045,p),2)*(1-io(ss(a+EACH-.035,a+EACH+.045,p),2));if(w[n]>.5)who=n;sum=Math.max(sum,w[n])});
      const apart=ss(START-.07,START+.03,p)*(1-ss(END-.02,END+.085,p)),end=ss(END-.01,END+.10,p),spin=lerp(-.62,-.10,ss(0,START,p))*(1-apart)*(1-end)+end*lerp(.0,-.10,1);
      const D=lerp(wide?150:212,wide?96:112,apart);pos.set(Math.sin(time*.13)*2.2,C.y+3+Math.sin(time*.17)*1.2,D).multiplyScalar(Z);at.copy(C).multiplyScalar(Z);stage.dy=.10;stage.dy0=wide?0:.34;stage.dyw=0;stage.aim(pos,at,wide?34:36,1);
      ORDER.forEach((n,i)=>{const h=HERO[n],a=AWAY[n],m=P[n],k=w[n],o=apart*(1-k);
        // closed: its own place in the mark, the whole mark turned a little. apart: waiting in the dark. its turn: in front
        const cx=Math.cos(spin),sx=Math.sin(spin),x0=MID[n][0]*cx,z0=-MID[n][0]*sx,y0=MID[n][1],hx=h[4][0]+(wide?(n=='events'?8:3.5):0),hy=C.y+h[4][1],hz=14;
        m.position.set(lerp(lerp(x0,a[0],o),hx,k),lerp(lerp(y0,a[1]+Math.sin(time*.3+i)*1.2,o),hy+Math.sin(time*.55)*.5,k),lerp(lerp(z0,a[2],o),hz,k));
        e.set(0,spin,0);q0.setFromEuler(e);e.set(a[4],a[3]+time*.02,a[5]);q1.setFromEuler(e);q0.slerp(q1,o);e.set(h[2]+Math.sin(time*.37)*.02,h[1]+Math.sin(time*.31+i)*.09-(1-k)*.8,h[3]);q1.setFromEuler(e);q0.slerp(q1,k);m.quaternion.copy(q0);m.scale.setScalar(lerp(1,h[0]*(wide?.92:1),k));
        const u=S[n].u,run=Math.max(ss(START+EACH*i-.01,START+EACH*i+.075,p)*k,end);u.uRun.value.set(0,run);u.uLine.value.set(3.4,.10,.15).multiplyScalar(run>.001?(.62*k+.6*end):0);S[n].word.u.uK.value=lerp(lerp(1.5,.2,o),1.9,k)*(1-end*.5)});
      const z=p*7;box(0,176+Math.sin(z)*10,22+8*Math.cos(z*.7),41,.05,1.5,[1,.98,.97],7);box(1,212+Math.sin(z*.8+1)*14,44,41,.15,1.7,[1,.98,.97],1.2);box(2,112,18,0,.06,.9,[1,.97,.96],6);box(3,262,20,41,.08,1.2,[1,.98,.97],5);
      const door=V3(15.1*Math.cos(spin),6.2,-15.1*Math.sin(spin)-3).multiplyScalar(Z);U.uLd.value.set(.14,.06,-1).normalize().lerp(V3().copy(door).sub(pos).normalize(),ss(END-.12,END-.02,p)).normalize();U.uFa.value.set(.0036,.0034,.0040);U.uFb.value.set(.080,.0026,.0042).multiplyScalar(.10+.62*end);U.uFc.value.set(3.2,.95,.8).multiplyScalar(end*end*.42);U.uHor.value.set(.004,.0032,.0036);U.uFk.value.set(.0032,lerp(14,22,end),2600,10);U.uAmb.value.set(.32,.32,.34);U.uBm.value.set(.030,.0015,.0021);U.uBq.value.set(.12,.10,1,0);U.uHf.value.set(0,.5,.6,.0002);
      let tone=[0,0,0],m=[0,0,0,0,0,0],k0=1-clamp(sum);for(const n of ORDER){LIGHT[n].forEach((v,i)=>tone[i]+=v*w[n]);MOOD[n].forEach((v,i)=>m[i]+=v*w[n])}tone=tone.map((v,i)=>(v+[1,.97,.94][i]*k0));m=m.map((v,i)=>lerp(v+MOOD.none[i]*k0,MOOD.end[i],end));const nl=clamp(sum)+k0;
      lamp(0,V3(Math.sin(time*.4+z)*22,C.y+12+Math.cos(time*.3)*9,44).multiplyScalar(Z),tone.map(v=>v/nl),950*Z*Z*(1-.94*end),0);
      // while the red line runs, its head throws sparks and lights the stone around it
      hot.tick(dt,5,-1e3);tip.P.setY(0,-9);tip.P.needsUpdate=true;for(const n of ORDER){const u=S[n].u.uRun.value.y,du=u-ran[n];ran[n]=u;if(w[n]<.35||u<=.001||u>=.999)continue;const[h,t]=head(n,u),go=Math.min(1,Math.abs(du)/Math.max(dt,.004)*2.2),out=V3(0,0,1).applyQuaternion(P[n].quaternion);
        lamp(1,V3().copy(h).addScaledVector(out,.35),[1,.10,.12],(3+8*go)*w[n],.5);tip.P.setXYZ(0,h.x,h.y,h.z);tip.K.setX(0,10*w[n]);if(was.distanceTo(h)>2.5)was.copy(h);
        due+=dt*(16+420*go);const side=V3(t.y,-t.x,0).normalize();while(due>1){due--;const r=Math.random(),v=2+13*r*r,f=(Math.random()-.5)*2.4,b=-Math.sign(du||1)*(.25+.75*Math.random()),q=V3().copy(was).lerp(h,Math.random()),d=V3().addScaledVector(side,Math.cos(f)).addScaledVector(out,Math.sin(f)*.8+.25).addScaledVector(t,b*1.1).normalize().multiplyScalar(v);hot.toss(q.x,q.y,q.z,d.x,d.y+1.2,d.z,.16+.6*Math.random()**1.6,5+13*Math.random())}was.copy(h)}
      if(host){const k=ss(.35,.75,end),h=host.hands[0];host.group.forEach(m=>{m.visible=k>0;m.u.uSee.value=k;m.u.uLit.value=.15;m.u.uRim.value=.12});hand.P.setXYZ(0,h.x,k>0?h.y:-9,h.z);hand.K.setX(0,12*k);hand.P.needsUpdate=hand.K.needsUpdate=true;if(k>0)lamp(1,V3(h.x,h.y,h.z+.1),[1,.90,.80],4*k,.15)}
      const g=stage.glass.g;g.uShadow.value.set(...m.slice(0,3).map(v=>v/lerp(nl,1,end)));g.uHigh.value.set(...m.slice(3).map(v=>v/lerp(nl,1,end)));g.uRay.value=.17*end;const sp=stage.at(door);stage.light.set(sp[0],sp[1]);haze.u.uK.value=1+5*end;haze.u.uCo.value.set(1+.5*end,.97-.57*end,.95-.65*end);g.uBloom.value=.42;g.uExp.value=1.12;g.uGrain.value=.022;stage.glass.dof=[(D-14)*Z,.16*sum*apart]}}};
