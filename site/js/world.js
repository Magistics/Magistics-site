// One black world: air, light, mist and still water. Every scene is built from these.
import {THREE,V2,V3,rng} from './util.js';
const A=(n,f)=>({value:Array.from({length:n},f)}),V4=(...a)=>new THREE.Vector4(...a);
// Tileable noise: R soft clouds, G finer clouds, B grain
export const noiseTex=()=>{const N=256,d=new Uint8Array(N*N*4),r=rng(7),lat=n=>{const a=new Float32Array(n*n).map(()=>r());return(x,y)=>{x*=n;y*=n;const i=Math.floor(x),j=Math.floor(y),u=x-i,v=y-j,s=u*u*(3-2*u),t=v*v*(3-2*v),q=(a0,b0)=>a[(a0%n+n)%n+((b0%n+n)%n)*n];return(q(i,j)*(1-s)+q(i+1,j)*s)*(1-t)+(q(i,j+1)*(1-s)+q(i+1,j+1)*s)*t}},L=[4,8,16,32,64,128].map(lat);
  for(let y=0;y<N;y++)for(let x=0;x<N;x++){const u=x/N,v=y/N,o=(x+y*N)*4;d[o]=(L[0](u,v)*.5+L[1](u,v)*.27+L[2](u,v)*.15+L[3](u,v)*.08)*255;d[o+1]=(L[2](u,v)*.4+L[3](u,v)*.3+L[4](u,v)*.2+L[5](u,v)*.1)*255;d[o+2]=r()*255;d[o+3]=255}
  const t=new THREE.DataTexture(d,N,N);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.magFilter=THREE.LinearFilter;t.minFilter=THREE.LinearMipmapLinearFilter;t.generateMipmaps=true;t.anisotropy=4;t.needsUpdate=true;return t};
// ---------------------------------------------------------------- everything that is the same for the whole picture
export const U={tN:{value:null},tG:{value:null},tR:{value:null},tW:{value:null},uT:{value:0},uPix:{value:.001},uOnly:{value:0}, // uPix: how wide one pixel is, one metre away. uOnly: draw only the depth, for the shadows
  uBd:A(4,()=>V3(0,1,0)),uBu:A(4,()=>V3(1,0,0)),uBv:A(4,()=>V3(0,0,1)),uBh:A(4,()=>V2(.2,.2)),uBc:A(4,()=>V3()), // four soft boxes in the sky
  uPl:A(2,()=>V3(0,-90,0)),uPc:A(2,()=>V3()),uHg:{value:V2(1,1)}, // two lamps in the world, and how much each one glows in the mist
  uLd:{value:V3(0,0,-1)},uFa:{value:V3()},uFb:{value:V3()},uFc:{value:V3()},uHor:{value:V3()},uFk:{value:V4(.003,6,60,9)},uAmb:{value:V3()},uBm:{value:V3()},uBq:{value:V4(.2,.1,1,0)},
  uHf:{value:V4(.0,.3,.6,.02)},uMi:{value:V3()}, // mist: thickness at the ground, how fast it ends upwards, how patchy, how much lamps glow in it. And its own colour
  uSt:{value:V3(1,1,1)}, // how bright the sky is that steel sees
  uSunD:{value:V3(0,1,0)},uSunC:{value:V3()},tS:{value:null},tGt:{value:null},uGt:{value:V4(0,0,1,1)},uGr:{value:V3(0,1,0)},uSm:{value:new THREE.Matrix4()},uSk:{value:V4(0,.12,.012,.0016)},tDay:{value:null},uDw:{value:V4(0,0,1,1)}}; // uSk: which light throws shadows. 0 none, 1 the far one, 2 and 3 the lamps
// a soft box: where it hangs (degrees), how it is turned, how big, what colour
export const box=(i,az,el,roll,w,h,c,k=1)=>{const D=Math.PI/180,d=U.uBd.value[i].set(Math.sin(az*D)*Math.cos(el*D),Math.sin(el*D),-Math.cos(az*D)*Math.cos(el*D)),u=V3(Math.cos(az*D),0,Math.sin(az*D)),v=V3().crossVectors(u,d).negate(),s=Math.sin(roll*D),q=Math.cos(roll*D);U.uBu.value[i].copy(u).multiplyScalar(q).addScaledVector(v,s);U.uBv.value[i].copy(v).multiplyScalar(q).addScaledVector(u,-s);U.uBh.value[i].set(w,h);U.uBc.value[i].set(...c).multiplyScalar(k)};
export const lamp=(i,p,c,k=1,mist=1)=>{U.uPl.value[i].copy(p);U.uPc.value[i].set(...c).multiplyScalar(k);U.uHg.value.setComponent(i,mist)};
export const dark=()=>{for(let i=0;i<4;i++)U.uBc.value[i].set(0,0,0);for(let i=0;i<2;i++)U.uPc.value[i].set(0,0,0);U.uSunC.value.set(0,0,0);U.uSk.value.x=0;U.uBm.value.set(0,0,0);U.uMi.value.set(0,0,0)};
export const G=/* glsl */`
uniform sampler2D tN,tG,tR,tW;uniform float uT,uPix,uOnly;uniform vec3 uBd[4],uBu[4],uBv[4],uBc[4];uniform vec2 uBh[4];uniform vec3 uPl[2],uPc[2];uniform vec2 uHg;uniform vec3 uLd,uFa,uFb,uFc,uHor,uAmb,uBm,uMi,uSt;uniform vec4 uFk,uBq,uHf;
// what you see where there is nothing: black, a glow around the light, a thin band at the horizon, slanted beams along the angle of the mark
vec3 air(vec3 d){float a=max(dot(d,uLd),0.);vec3 c=uFa*(.3+.7*exp(-max(d.y,0.)*3.))+uFb*pow(a,uFk.y)+uFc*pow(a,uFk.z)+uHor*exp(-abs(d.y)*uFk.w);
  if(uBm.r>0.&&d.z<-.05){vec2 q=vec2(d.x,abs(d.y))/-d.z;float s=dot(q,vec2(-.6570,.7539))-uBq.x,l=dot(q,vec2(.7539,.6570)),w=uBq.y;s+=.02*sin(l*2.+uT*.05);float b=exp(-s*s/(w*w))+.5*exp(-pow((s-w*2.7)/(w*.42),2.))+.3*exp(-pow((s+w*2.2)/(w*.6),2.))+.16*exp(-pow((s-w*4.6)/(w*.9),2.));c+=uBm*b*(.55+.9*texture2D(tN,vec2(l*.11-uT*.004,s*.35)).r)*smoothstep(-1.1,1.5,l)*exp(-max(l-1.1,0.)*.7)*smoothstep(.12,.5,-d.z);}
  return c;}
// what a shiny surface sees: the same air, and the soft boxes. r is how rough the surface is
vec3 studio(vec3 d,float r){
#ifdef YEAR
  float k0=mix(.05,1.,smoothstep(-.08-r*.5,.08+r*.5,d.y));
#else
  float k0=mix(.28,1.,smoothstep(-.08-r*.5,.08+r*.5,d.y));
#endif
  d.y=abs(d.y);
  vec3 c=uFa*.7+uHor*exp(-d.y*mix(uFk.w,2.2,min(r*1.6,1.)))*.7+uFb*pow(max(dot(d,uLd),0.),mix(uFk.y,2.,min(r*1.6,1.)))*.6+uFc*pow(max(dot(d,uLd),0.),mix(uFk.z*.35,3.,min(r*2.2,1.)))*mix(.6,.03,min(r*2.2,1.));float b=.010+r*r*2.;
  for(int i=0;i<4;i++){float k=dot(d,uBd[i]);if(k>.04){vec2 p=abs(vec2(dot(d,uBu[i]),dot(d,uBv[i]))/k),h=uBh[i],s=1.-smoothstep(max(h-b,vec2(0.)),h+b,p);c+=uBc[i]*s.x*s.y*(h.x/(h.x+b*.6))*(h.y/(h.y+b*.6));}}return c*k0;}
// the same boxes as plain light on a rough surface
vec3 soft(vec3 n){vec3 c=uAmb*(.6+.4*n.y);for(int i=0;i<4;i++)c+=uBc[i]*min(uBh[i].x*uBh[i].y*4.,1.6)*max(dot(n,uBd[i])*.86+.14,0.)*.32;return c;}
float grit(){return fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));}
uniform highp sampler2D tS;uniform mat4 uSm;uniform vec4 uSk;uniform vec3 uSunD,uSunC;
// real shadow of the far light: sharp close to what throws it, soft further away
float sun(vec3 w,vec3 n){if(uSk.x<.5||uSk.x>1.5)return 1.;vec4 h=uSm*vec4(w+n*.05,1.);vec3 q=h.xyz/h.w*.5+.5;if(q.x<.01||q.y<.01||q.x>.99||q.y>.99||q.z>1.)return 1.;float j=grit()*6.283,bd=0.,bn=0.;
  for(int i=0;i<6;i++){float a=float(i)*2.4+j,r=sqrt((float(i)+.5)/6.)*uSk.z;float d=texture2D(tS,q.xy+vec2(cos(a),sin(a))*r).r;if(d<q.z-uSk.w){bd+=d;bn+=1.;}}if(bn<.5)return 1.;float pw=clamp((q.z-bd/bn)*uSk.y,.0007,uSk.z),s=0.;
  for(int i=0;i<20;i++){float a=float(i)*2.4+j,r=sqrt((float(i)+.5)/20.)*pw;s+=step(q.z-uSk.w,texture2D(tS,q.xy+vec2(cos(a),sin(a))*r).r);}return s/20.;}
// and of a lamp close by. uSk: 2 or 3 for the first or second lamp, how wide it looks, how big the flame is, where its view begins
float deep(vec2 u){return uSk.w*60./(60.-texture2D(tS,u).r*(60.-uSk.w));}
float nearby(vec3 w,vec3 n,vec3 l){vec3 e=l-w;float dr=length(e);vec4 h=uSm*vec4(w+n*.025+e/dr*.035,1.);if(h.w<.05)return 1.;vec2 q=h.xy/h.w*.5+.5;if(q.x<.004||q.y<.004||q.x>.996||q.y>.996)return 1.;float j=grit()*6.283,z=h.w,k=uSk.z/(2.*uSk.y*z),bd=0.,bn=0.;
  for(int i=0;i<6;i++){float a=float(i)*2.4+j,r=sqrt((float(i)+.5)/6.)*k*1.6;float d=deep(q+vec2(cos(a),sin(a))*r);if(d<z){bd+=d;bn+=1.;}}if(bn<.5)return 1.;bd/=bn;float pw=clamp(k*(z-bd)/bd,.0008,.05),s=0.;
  for(int i=0;i<10;i++){float a=float(i)*2.4+j,r=sqrt((float(i)+.5)/10.)*pw;s+=step(z,deep(q+vec2(cos(a),sin(a))*r));}return s/10.;}
#ifdef GATE
// the second lamp can be a projector: it throws a picture. uGt: middle and half size of the picture in the view of the lamp. uGr: on or off, how much of it is drawn, light that spills around it
uniform sampler2D tGt;uniform vec4 uGt;uniform vec3 uGr;
float gate(vec3 P){vec4 h=uSm*vec4(P,1.);if(h.w<.05)return 0.;vec2 q=(h.xy/h.w-uGt.xy)/uGt.zw,a=abs(q);float m=max(a.x,a.y),k=smoothstep(1.012,.992,m);return k*mix(1.,texture2D(tGt,q*.5+.5).r,smoothstep(uGr.y+.04,uGr.y-.04,q.x*.5+.5))+uGr.z*exp(-max(m-1.,0.)*5.)*(1.-k);}
#endif
#ifdef DAY
// sun that comes through the cuts of a stone. A picture of it on the floor is worked out once per frame; any point in the air is followed down to that floor. uDw: middle and half size of the picture, in metres
uniform sampler2D tDay;uniform vec4 uDw;
float day(vec3 w){vec2 q=(w.xz-uSunD.xz*(w.y/max(uSunD.y,.02))-uDw.xy)/uDw.zw*.5+.5,e=min(q,1.-q);float m=min(e.x,e.y);return m<=0.?0.:texture2D(tDay,q).r*smoothstep(0.,.03,m);}
#endif
// a lamp: light on the surface and its reflection
void lamps(vec3 P,vec3 N,vec3 V,float ro,vec3 F0,inout vec3 dif,inout vec3 spe){for(int i=0;i<2;i++){if(uPc[i].r<=0.)continue;vec3 L=uPl[i]-P;float d2=dot(L,L),d=sqrt(d2);L/=d;float nl=max(dot(N,L),0.),at=1./(d2+.06);
#ifdef GATE
  if(i==1&&uGr.x>.5)at*=gate(P);
#endif
  if(abs(uSk.x-2.-float(i))<.5&&at*uPc[i].r>.004)at*=nearby(P,N,uPl[i]);vec3 H=normalize(L+V);float nh=clamp(dot(N,H),0.,1.),vh=clamp(dot(V,H),0.,1.),a=max(ro*ro,.003),q=nh*nh*(a*a-1.)+1.;
  dif+=uPc[i]*at*mix(nl,max(dot(N,L)*.6+.4,0.),.25);
#ifdef LIFT
  if(i>0) // the first lamp stands for a thousand lines of light: it lights, but it is no point that could be mirrored
#endif
  spe+=uPc[i]*at*nl*min(a*a/(3.1416*q*q),40.)*(F0+(1.-F0)*pow(1.-vh,5.))*.25/max(.25*(nl+max(dot(N,V),.1)),.08);}}
// how much a lamp lights the mist between you and what you look at
float halo(vec3 o,vec3 d,float t,vec3 l){vec3 q=o-l;float b=dot(d,q),s=1./sqrt(max(dot(q,q)-b*b,.0025));return s*(atan((t+b)*s)-atan(b*s));}
vec3 glow(vec3 d,float r){vec3 c=vec3(0.);for(int i=0;i<2;i++)if(uPc[i].r>0.)c+=uPc[i]*halo(cameraPosition,d,r,uPl[i])*uHf.w*(i==0?uHg.x:uHg.y);return c;}
vec3 veil(vec3 c,vec3 w){vec3 e=w-cameraPosition;float r=length(e);vec3 d=e/r;float y0=max(cameraPosition.y,0.),y1=max(w.y,0.),dy=y1-y0,q=abs(dy)>.02?(exp(-uHf.y*y0)-exp(-uHf.y*y1))/(uHf.y*dy):exp(-uHf.y*y0);
  vec3 s=air(d);
#ifdef DAY
  s-=uFc*pow(max(dot(d,uLd),0.),uFk.z); // whatever stands in front of the sun hides it
#endif
  c=mix(s,c,exp(-pow(r*uFk.x,1.6)));float p=max(1.+uHf.z*(texture2D(tN,w.xz*.0045+uT*vec2(.0035,.0016)).r-.5)*3.2,.05),m=1.-exp(-uHf.x*r*q*p);
  c=mix(c,uMi*(.6+.8*p)+s*.55+uFb*pow(max(dot(d,uLd),0.),uFk.y*.5)*.5,m);return c+glow(d,r);}
`;
// light that only adds, and leaves the distance in the picture alone
export const ADD={transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendEquation:THREE.AddEquation,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,blendSrcAlpha:THREE.ZeroFactor,blendDstAlpha:THREE.OneFactor};
export const SPARK={...ADD,blendEquationAlpha:THREE.MinEquation,blendSrcAlpha:THREE.OneFactor,blendDstAlpha:THREE.OneFactor};
export const mat=(vs,fs,uniforms={},o={})=>new THREE.ShaderMaterial({vertexShader:vs,fragmentShader:G+fs,uniforms:{...U,...uniforms},...o});
// ---------------------------------------------------------------- air: a shell around the camera
export const shell=()=>{const m=new THREE.Mesh(new THREE.SphereGeometry(3000,48,32),mat(`varying vec3 vD;void main(){vD=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=p.xyww;}`,`varying vec3 vD;void main(){vec3 d=normalize(vD),c=air(d);vec4 n=texture2D(tN,d.xy*vec2(.9,2.2)/(abs(d.z)+.6)+uT*vec2(.002,.0004));c*=.86+.28*n.r;float lo=1.-exp(-uHf.x*60.*exp(-max(d.y,0.)*14.)*(.6+.9*n.g));c=mix(c,uMi+c*.8,clamp(lo,0.,1.));gl_FragColor=vec4(c+glow(d,900.),9000.);}`,{},{side:THREE.BackSide,depthWrite:false,depthFunc:THREE.LessEqualDepth}));m.frustumCulled=false;m.renderOrder=9;return m}; // drawn after everything solid, so nothing is painted twice
// ---------------------------------------------------------------- a thin sheet of water on black stone
export const water=(glass,o={})=>{const u={tM:{value:glass.mir.texture},uMm:{value:new THREE.Matrix4()},uWa:{value:V4(.030,1.7,1,.0)},uRing:A(8,()=>V4(0,0,-1,0)),uHz:{value:V3()},...(o.u||{})}; // uWa: height of the waves, softness of the mirror, strength, how little the floor shows of a lamp. uHz: the haze that sun and shadow draw on
  const m=mat(`varying vec3 vW;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,
  `varying vec3 vW;uniform sampler2D tM;uniform mat4 uMm;uniform vec4 uWa;uniform vec4 uRing[8];uniform vec3 uHz;
#ifdef GATE
  uniform float uGl; // how much a lamp glints on the water: 0 while a lamp that nobody should see hangs over it
#endif
#ifdef YEAR
  uniform vec4 uSw; // big waves that run away from where something heavy goes into the water: x, z, how high, how far they have run
#endif
#ifdef LOST
  uniform vec4 uHo; // where the light comes in: x, z, how strong, how far it stays white
#endif
  void main(){vec3 D=vW-cameraPosition;float r=length(D);if(uWa.z<.002){gl_FragColor=vec4(veil(vec3(0.),vW),r);return;}vec3 V=-D/r;vec2 p=vW.xz;
    vec2 a=texture2D(tW,p/37.+uT*vec2(.0042,.0031)).rg-.5,b=texture2D(tW,mat2(.8,.6,-.6,.8)*p/13.+uT*vec2(-.011,.013)).rg-.5,c3=texture2D(tW,mat2(.36,-.93,.93,.36)*p/4.1+uT*vec2(.031,-.022)).rg-.5;float calm=.45+1.1*texture2D(tN,p*.0031+uT*.0007).r;
    vec2 n=(a*.9+b*1.1+c3*1.0*smoothstep(90.,8.,r))*uWa.x*calm*2.;float sp=0.;
    for(int i=0;i<8;i++){vec4 q=uRing[i];if(q.z<0.)continue;vec2 e=p-q.xy;float l=length(e),w=q.z*(1.7+.6*q.w);float g=exp(-pow((l-w)*(1.9/(.35+.25*q.w)),2.))*exp(-q.z*.75)/(1.+l*.22)*q.w;float k=sin((l-w)*(9./(.35+.5*q.w)))*g;n+=e/max(l,.01)*k*.16;sp+=abs(k);}
#ifdef YEAR
    if(uSw.z>.0005){vec2 e=p-uSw.xy;float l=length(e),t=texture2D(tN,p*.013).r*5.;n+=e/max(l,1.)*uSw.z*exp(-l*.013)*(.55*sin(l*.62-uSw.w+t)+.35*sin(l*1.31-uSw.w*1.45+t*1.7)+.22*sin(l*2.7-uSw.w*2.1+t*3.1));}
#endif
    vec3 N=normalize(vec3(-n.x,1.,-n.y));float nv=clamp(dot(N,V),0.,1.),F=.022+.978*pow(1.-nv,5.);
    vec4 h=uMm*vec4(vW,1.);vec2 uv=h.xy/h.w+vec2(-n.x*.55,-n.y*1.9-n.x*.2)*(.28+9./(r+9.));float lod=uWa.y*(.5+.5*smoothstep(6.,90.,r));float s=.0030*exp2(lod*.6);
    vec3 m=textureLod(tM,uv,lod).rgb*.34+(textureLod(tM,uv+vec2(0.,s),lod).rgb+textureLod(tM,uv-vec2(0.,s),lod).rgb)*.21+(textureLod(tM,uv+vec2(0.,s*2.3),lod+.4).rgb+textureLod(tM,uv-vec2(0.,s*2.3),lod+.4).rgb)*.12;
    // the black floor under it, seen where you look straight down: large slabs with thin joints
    vec2 j=abs(fract(p/vec2(6.,3.)+vec2(.5*mod(floor(p.y/3.),2.),0.)+n*.03)-.5)*vec2(6.,3.);float jo=smoothstep(.02+r*uPix,.0,3.-j.x-.0)+smoothstep(.02+r*uPix,.0,1.5-j.y);vec3 g=vec3(.004+.007*texture2D(tN,p*.21+n*.2).g+.16*pow(texture2D(tG,p*.9+n*.1).r,4.4));
    vec3 dif=vec3(0.),spe=vec3(0.);lamps(vW,N,V,.10,vec3(.022),dif,spe);
#ifdef GATE
    spe*=uGl;
#endif
    dif=dif*(1.-uWa.w)+soft(vec3(0.,1.,0.));float sh=1.;if(uSunC.r>0.)sh=sun(vW,vec3(0.,1.,0.));
    vec3 c=g*.8*dif*(1.-.85*clamp(jo,0.,1.))*(1.-F)*exp(-r*.02)+min(m,vec3(14.))*F*uWa.z+spe;
#ifdef LOST
    // light that falls through a hole in the logo: almost white where it comes in, red further out
    {float d=length((p-uHo.xy)*vec2(1.,.62));sh*=mix(1.,.28,smoothstep(12.,46.,d))*(1.-.85*smoothstep(54.,66.,p.y));c+=vec3(1.,.40,.34)*sh*uHo.z*exp(-d/uHo.w)*(.35+1.1*texture2D(tN,p*.03+uT*.003).r)*max(1.+(n.x+n.y*1.6)*7.,.2);}
#endif
c+=uHz*sh*(.25+1.3*texture2D(tN,p*.018+uT*.002).r)*max(1.+(n.x+n.y*1.6)*9.,.15);c*=min(uWa.z,1.);gl_FragColor=vec4(veil(c,vW),r);}`,u);
  const me=new THREE.Mesh(new THREE.CircleGeometry(2600,64).rotateX(-Math.PI/2),m);me.u=u;me.isWater=true;me.renderOrder=5;let k=0;me.ring=(x,z,w=1)=>{let v=u.uRing.value,i=v.findIndex(q=>q.z<0);if(i<0)i=k++%8;v[i].set(x,z,0,w)};me.tick=dt=>{for(const q of u.uRing.value)if(q.z>=0){q.z+=dt;if(q.z>6)q.z=-1}};return me};
// ---------------------------------------------------------------- dust in the air: always around the camera, only seen where there is light
export const dust=(n=260,size=60,k=1)=>{const r=rng(11),P=new Float32Array(n*3),S=new Float32Array(n);for(let i=0;i<n;i++){P.set([r(),r(),r()],i*3);S[i]=r()}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(P,3));g.setAttribute('aS',new THREE.BufferAttribute(S,1));
  const u={uT:U.uT,uPix:U.uPix,uSz:{value:size},uK:{value:k},uCo:{value:V3(1,.97,.95)}},m=new THREE.Points(g,new THREE.ShaderMaterial({uniforms:u,...ADD,vertexShader:`attribute float aS;uniform float uT,uSz,uPix;varying float vK;void main(){vec3 p=position*uSz+vec3(sin(uT*.11+aS*30.)*1.4,uT*.10*(aS-.3),cos(uT*.09+aS*50.)*1.4);p=mod(p-cameraPosition+uSz*.5,uSz)-uSz*.5+cameraPosition;vec4 v=viewMatrix*vec4(p,1.);gl_Position=projectionMatrix*v;float d=-v.z,s=(.018+.03*aS*aS)/(uPix*max(d,.1));vK=(.35+.65*sin(uT*(.5+aS)+aS*60.)*sin(uT*.3+aS*20.))*smoothstep(uSz*.02,uSz*.08,d)*(1.-smoothstep(uSz*.3,uSz*.5,d))*step(.05,p.y)*min(1.,s*s*.5+.15);gl_PointSize=clamp(s*3.,2.,18.);}`,fragmentShader:`uniform vec3 uCo;uniform float uK;varying float vK;void main(){vec2 q=(gl_PointCoord-.5)*2.;float r=dot(q,q);gl_FragColor=vec4(uCo*max(vK,0.)*uK*exp(-r*5.)*(1.-r)*.55,0.);}`}));m.frustumCulled=false;m.renderOrder=6;m.u=u;return m};

// ---------------------------------------------------------------- mist: a few soft sheets that drift low over the water and take the colour of the light behind them
export const mist=list=>{const g=new THREE.InstancedBufferGeometry(),b=new THREE.PlaneGeometry(1,1);g.setIndex(b.index);g.setAttribute('position',b.attributes.position);g.setAttribute('uv',b.attributes.uv);const n=list.length,P=new Float32Array(n*4),Q=new Float32Array(n*3);list.forEach((o,i)=>{P.set([o.x,o.y||0,o.z,i*1.7],i*4);Q.set([o.w,o.h,o.k||1],i*3)});g.setAttribute('iP',new THREE.InstancedBufferAttribute(P,4));g.setAttribute('iQ',new THREE.InstancedBufferAttribute(Q,3));g.instanceCount=n;
  const u={uK:{value:1}},m=new THREE.Mesh(g,mat(`attribute vec4 iP;attribute vec3 iQ;varying vec3 vW;varying vec2 vQ;varying vec2 vS;uniform float uT;void main(){vec3 c=vec3(iP.x+sin(uT*.021+iP.w)*iQ.x*.22,iP.y,iP.z),r=vec3(viewMatrix[0][0],0.,viewMatrix[2][0]);r/=max(length(r),1e-3);vec3 p=c+r*position.x*iQ.x+vec3(0.,(position.y+.42)*iQ.y,0.);vW=p;vQ=uv;vS=vec2(iP.w,iQ.z);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
  `varying vec3 vW;varying vec2 vQ,vS;uniform float uK;void main(){vec3 e=vW-cameraPosition;float r=length(e);vec3 d=e/r;vec2 q=vQ*2.-1.;float s=max(1.-dot(q,q),0.);vec2 f=vQ*vec2(1.3,.55)+vS.x*.37;float n=texture2D(tN,f*.42+uT*vec2(.006,.002)).r*.6+texture2D(tN,f*1.4-uT*vec2(.011,-.003)).g*.4,a=s*s*smoothstep(.40,.74,n)*smoothstep(-.02,.8,vW.y)*smoothstep(2.5,14.,r)*vS.y*uK;if(a<.002)discard;
    vec3 c=uMi*7.+uFb*(.06+2.8*pow(max(dot(d,uLd),0.),5.))+uFc*.05*pow(max(dot(d,uLd),0.),60.);for(int i=0;i<2;i++){vec3 L=uPl[i]-vW;c+=uPc[i]*.012/(dot(L,L)+1.2)*(i==0?uHg.x:uHg.y);}gl_FragColor=vec4(c*a,0.);}`,u,{...ADD,side:THREE.DoubleSide}));m.frustumCulled=false;m.renderOrder=4;m.u=u;return m};
