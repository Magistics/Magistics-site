// People. One walks and carries a lamp, the others stand in the dark. Each kind of figure is drawn in one go, its pose is read from a small picture.
import {THREE,V3,rng,clamp} from './util.js';
import {U,mat,SPARK} from './world.js';
const bytes=s=>{const b=atob(s),a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);return a};
const read=p=>{const n=p.n,q=new Int16Array(bytes(p.pos).buffer),idx=new Uint16Array(bytes(p.idx).buffer),d=new Float32Array(n*p.rows*4),N=new Float32Array(n*3);
  for(let r=0;r<p.rows;r++){const o=r*n*3;N.fill(0);for(let t=0;t<idx.length;t+=3){const a=idx[t]*3,b=idx[t+1]*3,c=idx[t+2]*3,ax=q[o+a],ay=q[o+a+1],az=q[o+a+2],ux=q[o+b]-ax,uy=q[o+b+1]-ay,uz=q[o+b+2]-az,vx=q[o+c]-ax,vy=q[o+c+1]-ay,vz=q[o+c+2]-az,x=uy*vz-uz*vy,y=uz*vx-ux*vz,z=ux*vy-uy*vx;for(const k of[a,b,c]){N[k]+=x;N[k+1]+=y;N[k+2]+=z}}
    for(let i=0;i<n;i++){let x=N[i*3],y=N[i*3+1],z=N[i*3+2];const s=Math.abs(x)+Math.abs(y)+Math.abs(z)||1;x/=s;y/=s;if(z<0){const u=x;x=(1-Math.abs(y))*(u>=0?1:-1);y=(1-Math.abs(u))*(y>=0?1:-1)}const k=(r*n+i)*4;d[k]=q[o+i*3]/12000;d[k+1]=q[o+i*3+1]/12000;d[k+2]=q[o+i*3+2]/12000;d[k+3]=Math.round((x*.5+.5)*255)*256+Math.round((y*.5+.5)*255)}}
  const t=new THREE.DataTexture(d,n,p.rows,THREE.RGBAFormat,THREE.FloatType);t.needsUpdate=true;return{n,tex:t,clips:p.clips,idx,part:bytes(p.part),ao:bytes(p.ao),hand:p.hand}};
const POSE=/* glsl */`uniform highp sampler2D tPose;
void pose(float id,float row,out vec3 p,out vec3 n){vec4 a=texelFetch(tPose,ivec2(int(id),int(row)),0);p=a.xyz;vec2 e=vec2(floor(a.w/256.),mod(a.w,256.))/255.*2.-1.;n=vec3(e,1.-abs(e.x)-abs(e.y));if(n.z<0.)n.xy=(1.-abs(n.yx))*vec2(n.x>=0.?1.:-1.,n.y>=0.?1.:-1.);n=normalize(n);}
void loopPose(float id,vec2 c,float u,out vec3 p,out vec3 n){float f=fract(u)*c.y;float a=floor(f),b=mod(a+1.,c.y);vec3 p1,n1;pose(id,c.x+a,p,n);pose(id,c.x+b,p1,n1);p=mix(p,p1,f-a);n=normalize(mix(n,n1,f-a));}
`;
const FIG=(walk,o={})=>mat(POSE+`uniform float uT;
#ifdef PRINT
  varying vec4 vL;
#endif
  attribute float aId,aPart,aAo;attribute vec4 iA,iB;uniform vec4 uRows;uniform float uStep,uMv;varying vec3 vW,vN;varying float vP,vAo,vTint;void main(){vec3 p,n;loopPose(aId,uRows.xy,uT*.11+iB.y,p,n);${walk?'vec3 p2,n2;loopPose(aId,uRows.zw,uStep+iB.z,p2,n2);p=mix(p,p2,uMv);n=normalize(mix(n,n2,uMv));':''}

#ifdef PRINT
  vL=vec4(p,n.z);
#endif
  p*=iA.w;float c=cos(iA.z),s=sin(iA.z);p=vec3(p.x*c+p.z*s,p.y,p.z*c-p.x*s);n=vec3(n.x*c+n.z*s,n.y,n.z*c-n.x*s);p.xz+=iA.xy;vW=p;vN=n;vP=aPart;vAo=aAo;vTint=iB.x;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
  `varying vec3 vW,vN;varying float vP,vAo,vTint;uniform float uSee,uLit,uRim;
#ifdef DAY
  uniform float uBack; // how much the lit floor gives back to the people around it
#endif
#ifdef LIFT
  uniform vec3 uTop; // the light that comes back from the stone above
#endif
#ifdef PRINT
  // the mark, printed on the back in ink that sends light straight back to the lamp
  varying vec4 vL;uniform sampler2D tPr;uniform float uPrint;
#endif
  void main(){if(uOnly>.5){gl_FragColor=vec4(0.);return;}if(vW.y<0.||texture2D(tN,gl_FragCoord.xy/256.).b>uSee*1.02)discard;vec3 E=cameraPosition-vW;float R=length(E);vec3 V=E/R,N=normalize(vN),al=vP<.5?vec3(.17,.10,.07):vP<1.5?vec3(.008):vP<2.5?(vTint<.6?vec3(.016,.016,.018):vec3(.034,.033,.035)):vP<3.5?vec3(.014,.014,.018):vP<4.5?vec3(.03):vec3(.018);
  float pr=0.;
#ifdef PRINT
  if(vP>1.5&&vP<2.5&&vL.w<0.){vec2 q=vec2(.5-vL.x/.34,(vL.y-1.10)/.214);if(q.x>0.&&q.y>0.&&q.x<1.&&q.y<1.)pr=texture2D(tPr,q).r*smoothstep(-.05,-.4,vL.w);al=mix(al,vec3(.34),pr);}
#endif
#ifdef KURTA
  // light cloth, so he is easy to find in a crowd
  if(vP>1.5&&vP<2.5)al=vec3(.034,.0345,.038);
#endif
  vec3 dif=soft(N),spe=vec3(0.);lamps(vW,N,V,.7,vec3(.03),dif,spe);
#ifdef LIFT
  dif+=uTop*max(N.y*.7+.3,0.)*smoothstep(.1,1.7,vW.y);
#endif
#ifdef PRINT
  if(pr>0.)for(int i=0;i<2;i++){vec3 L=uPl[i]-vW;float d2=dot(L,L);spe+=uPc[i]/(d2+.2)*pr*uPrint*pow(max(dot(L/sqrt(d2),V),0.),7.)*max(dot(N,V),0.);}
#endif
float rim=pow(1.-clamp(dot(N,V),0.,1.),2.6),back=pow(max(dot(-V,uLd),0.),3.);vec3 c=(al*dif+spe*.4)*vAo*uLit+(uFb*2.2+uFc*.05)*rim*(.25+.75*back)*vAo*uRim;if(uSunC.r>0.)
#ifdef DAY
  {float k=day(vW);c+=(al*1.5*max(dot(N,uSunD)*.85+.15,0.)+(.035+al*.5)*pow(1.-clamp(dot(N,V),0.,1.),2.)*max(dot(N,uSunD),0.)*2.)*uSunC*k*vAo+al*uSunC*uBack*max(.5-.5*N.y,0.)*vAo;}
#else
  c+=(al*1.4+.02*rim)*uSunC*max(dot(N,uSunD)*.8+.2,0.)*vAo;
#endif
gl_FragColor=vec4(veil(c,vW),R);}`,{tPose:{value:null},uRows:{value:new THREE.Vector4()},uStep:{value:0},uMv:{value:0},uSee:{value:1},uLit:{value:1},uRim:{value:1},...(o.u||{})},{defines:o.defines||{}});
const body=(f,list,walk,o)=>{const g=new THREE.InstancedBufferGeometry(),F=Float32Array,n=f.n;g.setIndex(new THREE.BufferAttribute(f.idx,1));g.setAttribute('position',new THREE.BufferAttribute(new F(n*3),3));g.setAttribute('aId',new THREE.BufferAttribute(F.from({length:n},(_,i)=>i),1));g.setAttribute('aPart',new THREE.BufferAttribute(F.from(f.part),1));g.setAttribute('aAo',new THREE.BufferAttribute(F.from(f.ao,x=>x/255),1));
  const A=new THREE.InstancedBufferAttribute(new F(list.length*4),4),B=new THREE.InstancedBufferAttribute(new F(list.length*4),4);list.forEach((p,i)=>{A.setXYZW(i,p.x,p.z,p.yaw,p.s);B.setXYZW(i,p.tint,p.ph,0,0)});g.setAttribute('iA',A);g.setAttribute('iB',B);g.instanceCount=list.length;
  const m=new THREE.Mesh(g,FIG(walk,o));m.u=m.material.uniforms;m.u.tPose.value=f.tex;const st=f.clips.standU||f.clips.stand,w=f.clips.walkU||[0,1];m.u.uRows.value.set(st[0],st[1],w[0],w[1]);m.frustumCulled=false;m.layers.enable(1);if(walk)m.layers.enable(2);m.at=A;m.bt=B;return m};
// lamps as points of light: never smaller than a pixel or two, so they do not flicker far away
export const sparks=n=>{const g=new THREE.BufferGeometry(),P=new THREE.BufferAttribute(new Float32Array(n*3),3),K=new THREE.BufferAttribute(new Float32Array(n),1);g.setAttribute('position',P);g.setAttribute('aK',K);
  const m=new THREE.Points(g,new THREE.ShaderMaterial({uniforms:{uPix:U.uPix,uC:{value:V3(1,.93,.86)},uSize:{value:.06}},...SPARK,vertexShader:`attribute float aK;uniform float uPix,uSize;varying float vK,vD;void main(){vec4 v=viewMatrix*vec4(position,1.);vD=-v.z;gl_Position=projectionMatrix*v;float s=uSize*2./(uPix*max(-v.z,.2)),t=max(s,2.2);vK=aK*min(1.,s*s/(t*t)*1.4+.12);gl_PointSize=t*2.;if(position.y<0.)gl_Position=vec4(2.,2.,2.,1.);}`,fragmentShader:`uniform vec3 uC;varying float vK,vD;void main(){float r=length(gl_PointCoord-.5)*2.;if(r>1.)discard;gl_FragColor=vec4(uC*vK*(smoothstep(.56,.40,r)+.10*pow(1.-r,2.)),vD);}`}));m.frustumCulled=false;m.renderOrder=5;m.P=P;m.K=K;return m};
export const LIGHT=SPARK; // how light is added to the picture
export const people=async src=>{const J=await(typeof src=='string'?(await fetch(src)).json():src),F={};for(const k in J){F[k]=read(J[k]);await new Promise(r=>setTimeout(r,12))}/* one at a time, so nothing on the screen stops */
  // j: another figure than the usual one, o: its own look
  const walker=(j,o)=>{const f=j?read(j):F.lead,H=f.hand,[r0,rn]=f.clips.walkU,lead=body(f,[{x:0,z:0,yaw:0,s:1,tint:0,ph:0}],true,o);
  // where the walker is, which way he looks, how many metres he has walked, how much he walks (0 stands, 1 walks). Returns where his lamp is
  lead.put=(x,z,yaw,step,mv)=>{lead.at.setXYZW(0,x,z,yaw,1);lead.at.needsUpdate=true;const u=step/1.36;lead.u.uStep.value=u;lead.u.uMv.value=mv;const w=(((u%1)+1)%1)*rn,a=Math.floor(w),b=(a+1)%rn,k=w-a,h=[0,1,2].map(i=>H[0][i]*(1-mv)+(H[r0+a][i]*(1-k)+H[r0+b][i]*k)*mv),c=Math.cos(yaw),s=Math.sin(yaw),hx=h[0],hz=h[2]+.10;return V3(x+hx*c+hz*s,h[1]+.10,z+hz*c-hx*s)};return lead};
  // several who walk, each at his own step: put(i, x, z, which way, how many metres so far)
  const walkers=(list,o)=>{const r=rng(33),m=body(F.lead,list.map(p=>({x:0,z:-900,yaw:0,s:.93+.12*r(),tint:r(),ph:r(),...p})),true,o),s=list.map((_,i)=>m.at.getW(i));m.u.uMv.value=1;m.put=(i,x,z,yaw,step)=>{m.at.setXYZW(i,x,z,yaw,s[i]);m.bt.setZ(i,step/1.36/s[i]);m.at.needsUpdate=m.bt.needsUpdate=true};return m};
  const kinds=['m_shirt','f_long','f_bun','m_kurta','m_hood','f_kurta','m_cap','f_bob'];
  // list: {x,z,yaw}. The first four kinds hold a lamp up
  const crowd=(list,o)=>{const r=rng(21),by={},hands=[];list.forEach((p,i)=>{const k=p.kind||kinds[p.lamp?Math.floor(r()*4):4+Math.floor(r()*4)],q={...p,s:(p.s||1)*(.94+.11*r()),tint:r(),ph:r()};(by[k]??=[]).push(q);if(p.lamp){const h=F[k].hand[0],c=Math.cos(q.yaw)*q.s,s=Math.sin(q.yaw)*q.s,hz=h[2]+.08;hands.push({x:q.x+h[0]*c+hz*s,y:(h[1]+.10)*q.s,z:q.z+hz*c-h[0]*s,on:p.on??r()})}});return{group:Object.keys(by).map(k=>body(F[k],by[k],false,o)),hands}};
  // a few full figures that stand in for the ones close to the camera: start(), put(kind, x, z, which way, size, tint, phase), done()
  const pool=(names,n,o)=>{const c=names.map(()=>0),group=names.map(k=>{const m=body(F[k],Array.from({length:n},()=>({x:0,z:-900,yaw:0,s:1,tint:0,ph:0})),false,o);m.at.setUsage(THREE.DynamicDrawUsage);m.bt.setUsage(THREE.DynamicDrawUsage);return m});return{group,start(){c.fill(0)},put(k,x,z,yaw,s,t,ph){if(c[k]>=n)return false;const i=c[k]++,m=group[k];m.at.setXYZW(i,x,z,yaw,s);m.bt.setXYZW(i,t,ph,0,0);return true},done(){group.forEach((m,k)=>{m.geometry.instanceCount=c[k];m.visible=c[k]>0;m.at.needsUpdate=m.bt.needsUpdate=true})}}};
  return{lead:walker(),walker,walkers,crowd,pool}};
// loose bits that fly: splashes of water and sparks. Each one is a short streak along its way, as a camera would see it. A small pool, thrown by hand
export const bits=(n,o)=>{const g=new THREE.InstancedBufferGeometry(),A=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4),B=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4),L=Array.from({length:n},()=>({t:9,l:1}));A.setUsage(THREE.DynamicDrawUsage);B.setUsage(THREE.DynamicDrawUsage);let k=0;
  g.setAttribute('position',new THREE.BufferAttribute(new Float32Array([0,-1,0,1,-1,0,1,1,0,0,1,0]),3));g.setIndex([0,1,2,0,2,3]);g.setAttribute('iA',A);g.setAttribute('iB',B);g.instanceCount=n;
  const m=new THREE.Mesh(g,new THREE.ShaderMaterial({uniforms:{uPix:U.uPix,uW:{value:o.w},uC:{value:V3(...o.c)},uD:{value:V3(...(o.d||o.c))}},...SPARK,side:THREE.DoubleSide,vertexShader:`attribute vec4 iA,iB;uniform float uPix,uW;varying vec2 vQ;varying float vK,vD,vT;void main(){vec3 a=(viewMatrix*vec4(iA.xyz,1.)).xyz,b=(viewMatrix*vec4(iB.xyz,1.)).xyz;vec2 d=a.xy/-a.z-b.xy/-b.z;float l=length(d);d=l>1e-6?d/l:vec2(1.,0.);vec3 p=mix(b,a,position.x);float w=max(uW,uPix*-p.z*1.15);p.xy+=vec2(-d.y,d.x)*position.y*w+d*(position.x*2.-1.)*w;vQ=vec2(position.x,position.y);vK=iA.w*min(1.,.25+uW/w);vT=iB.w;vD=-p.z;gl_Position=iA.w>0.&&a.z<-.1&&b.z<-.1?projectionMatrix*vec4(p,1.):vec4(2.,2.,2.,1.);}`,
    fragmentShader:`uniform vec3 uC,uD;varying vec2 vQ;varying float vK,vD,vT;void main(){float l=(1.-vQ.y*vQ.y)*vQ.x*(.35+.65*vQ.x)*vK;if(l<.015)discard;gl_FragColor=vec4(mix(uC,uD,vT)*l,vD);}`}));m.frustumCulled=false;m.renderOrder=5;const tail=o.tail||.03,drag=o.drag||0;
  // x y z, speed, how long it lives, how bright
  m.toss=(x,y,z,vx,vy,vz,l,b)=>{Object.assign(L[k++%n],{x,y,z,vx,vy,vz,t:0,l,b})};
  m.put=(i,x,y,z,vy,b)=>{A.setXYZW(i,x,y,z,b);B.setXYZW(i,x,y-vy*tail,z,0);A.needsUpdate=B.needsUpdate=true};
  m.tick=(dt,G=9.8,floor=0)=>{let any=false;const f=Math.exp(-drag*dt);for(let i=0;i<n;i++){const p=L[i];if(p.t>=p.l){if(p.l>0){p.l=0;A.setW(i,0);any=true}continue}p.t+=dt;p.vy-=G*dt;p.vx*=f;p.vy*=f;p.vz*=f;p.x+=p.vx*dt;p.y+=p.vy*dt;p.z+=p.vz*dt;const a=p.t/p.l,on=a<1&&p.y>floor;if(!on){p.t=p.l;if(o.land&&p.y<=floor)o.land(p)}A.setXYZW(i,p.x,p.y,p.z,on?p.b*(1-a*a):0);B.setXYZW(i,p.x-p.vx*tail,p.y-p.vy*tail,p.z-p.vz*tail,a);any=true}if(any)A.needsUpdate=B.needsUpdate=true};return m};
