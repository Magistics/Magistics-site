// The four stones. Polished in front, split raw on the sides with the marks of the drill, words in raised steel.
import {THREE,V2,V3,rng} from './util.js';
import {U,mat} from './world.js';
const STEP=.6,RING=.9; // metres: how fine the raw sides are, how wide the border of the front is
// poly: metres of the mark, front at z=0. T: thickness. k: how much bigger this stone is in the world
export const cut=(poly,T,k)=>{const area=poly.reduce((s,p,i)=>{const q=poly[(i+1)%poly.length];return s+p[0]*q[1]-q[0]*p[1]},0),P=area<0?[...poly].reverse():poly,n=P.length,pos=[],nor=[],aT=[],aU=[],aP=[],I=[];let c=0;
  const v=(p,nn,t,u,q)=>{pos.push(...p);nor.push(...nn);aT.push(...t);aU.push(...u);aP.push(...q);return c++},E=P.map((a,i)=>{const b=P[(i+1)%n],L=Math.hypot(b[0]-a[0],b[1]-a[1]);return{a,b,L,t:[(b[0]-a[0])/L,(b[1]-a[1])/L]}}),tot=E.reduce((s,e)=>s+e.L,0);let run=0;for(const e of E){e.at=run;run+=e.L}
  // the front: a border that knows how far the edge is, and the middle
  const d=RING/k,inner=P.map((p,i)=>{const e0=E[(i+n-1)%n],e1=E[i],n0=[-e0.t[1],e0.t[0]],n1=[-e1.t[1],e1.t[0]],s=d/(1+n0[0]*n1[0]+n0[1]*n1[1]);return[p[0]+(n0[0]+n1[0])*s,p[1]+(n0[1]+n1[1])*s]});
  E.forEach((e,i)=>{const t=[e.t[0],e.t[1],0],q=inner[i],r=inner[(i+1)%n],al=p=>((p[0]-e.a[0])*e.t[0]+(p[1]-e.a[1])*e.t[1]),pt=(p,dd)=>v([...p,0],[0,0,1],t,[(e.at+al(p))*k,0,dd*k,1],[(e.at+al(p))/tot,0]);const a=pt(e.a,0),b=pt(e.b,0),c1=pt(r,d),d1=pt(q,d);I.push(a,b,c1,a,c1,d1)});
  const mid=THREE.ShapeUtils.triangulateShape(inner.map(p=>V2(...p)),[]),m0=inner.map(p=>v([...p,0],[0,0,1],[1,0,0],[0,0,RING,1],[0,0]));for(const t of mid)I.push(m0[t[0]],m0[t[1]],m0[t[2]]);
  const b0=P.map(p=>v([...p,-T],[0,0,-1],[1,0,0],[0,T*k,9,2],[0,0]));for(const t of THREE.ShapeUtils.triangulateShape(P.map(p=>V2(...p)),[]))I.push(b0[t[0]],b0[t[2]],b0[t[1]]);
  // the sides: fine enough to be broken for real
  E.forEach(e=>{if(e.a[1]<-.01&&e.b[1]<-.01)return;const nu=Math.max(2,Math.ceil(e.L*k/STEP)),nw=Math.max(2,Math.ceil(T*k/STEP)),t=[e.t[0],e.t[1],0],nn=[e.t[1],-e.t[0],0],row=[];for(let i=0;i<=nu;i++){const u=i/nu,r=[];for(let j=0;j<=nw;j++){const w=(j/nw)**1.25;r.push(v([e.a[0]+(e.b[0]-e.a[0])*u,e.a[1]+(e.b[1]-e.a[1])*u,-T*w],nn,t,[(e.at+e.L*u)*k,T*k*w,9,0],[(e.at+e.L*u)/tot,Math.min(u,1-u)*e.L*k]))}row.push(r)}
    for(let i=0;i<nu;i++)for(let j=0;j<nw;j++){const a=row[i][j],b=row[i+1][j],c1=row[i+1][j+1],d1=row[i][j+1];I.push(a,d1,c1,a,c1,b)}});
  const g=new THREE.BufferGeometry(),F=(a,s)=>new THREE.Float32BufferAttribute(a,s);g.setAttribute('position',F(pos,3));g.setAttribute('normal',F(nor,3));g.setAttribute('aT',F(aT,3));g.setAttribute('aU',F(aU,4));g.setAttribute('aP',F(aP,2));g.setIndex(c>65535?new THREE.BufferAttribute(new Uint32Array(I),1):I);g.computeBoundingSphere();g.userData={P,T,k};return g};
const blank=(()=>{const t=new THREE.DataTexture(new Uint8Array([0,0,0,255]),1,1);t.needsUpdate=true;return t})();
// raw rock, used by the stones and by the rubble at their feet
// how hot metal looks: nothing, dark red, the red of the mark, almost white
export const EMBER=/* glsl */`vec3 ember(float h){h=clamp(h,0.,1.25);return vec3(3.7,.10,.15)*smoothstep(.02,.42,h)*h*1.45+vec3(4.4,1.75,1.3)*pow(smoothstep(.46,1.05,h),1.7);}
`;
export const ROCK=/* glsl */`
void rough(vec2 p,vec3 T,vec3 B,float R,inout vec3 N,out vec3 al,out float ro,out float ao){vec4 r=texture2D(tR,p/8.);vec3 q=vec3(r.rg*2.-1.,0.);q.z=sqrt(max(1.-dot(q.xy,q.xy),.05));N=normalize(T*q.x+B*q.y+N*q.z);ao=r.a;float cl=texture2D(tN,p*.012+.3).r,cr=pow(texture2D(tG,p*.31).r,2.2);
  al=vec3(.060,.0585,.060)*(.45+.95*cl)+vec3(cr)*.45;al*=.55+.6*r.a;ro=.80;}
// wet and dark where it meets the water
void tide(float y,float j,inout vec3 al,inout float ro){float w=1.-smoothstep(.25,1.5,y+j*1.6-.6);al*=1.-.62*w;ro=mix(ro,.20,w*.85);}
`;
export const stone=(g,o={})=>{const u={uPx:{value:g.userData.k},tI:{value:o.ink||blank},uIm:{value:o.inkAt||new THREE.Matrix3()},uIn:{value:o.ink?1:0},uCut:{value:0},uWet:{value:0},uBead:{value:0},uLine:{value:V3(0,0,0)},uRun:{value:V2(0,1)},uLn:{value:1},uDry:{value:0},uHone:{value:0},...(o.u||{})}; // uHone: 0 polished, 1 left matte
  const m=mat(`attribute vec3 aT;attribute vec4 aU;attribute vec2 aP;varying vec3 vW,vN,vO,vT;varying vec4 vU;varying float vP;uniform float uPx;uniform sampler2D tR;
#ifdef CAST
  uniform vec4 uFlat;
#endif
#ifdef YEAR
  attribute vec3 aQ;varying vec3 vQ;
#endif
  void main(){vU=aU;vP=aP.x;
#ifdef YEAR
  vQ=aQ;
#endif
  vec3 p=position;if(aU.w<.5){float h=textureLod(tR,aU.xy/8.,2.).b;
#ifdef CAST
    if(normal.x>.9){vec2 f=step(uFlat.xy-.62,p.zy)*step(p.zy,uFlat.zw+.62);h=mix(h,.80,f.x*f.y);}
#endif
    p-=normal*(1.-h)*.46*smoothstep(0.,.5,aU.y)*smoothstep(0.,.7,aP.y)/uPx;}vO=p;mat3 r=mat3(modelMatrix);vT=normalize(r*aT);vN=normalize(r*normal);vec4 w=modelMatrix*vec4(p,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,
  ROCK+EMBER+`
#ifdef CAST
  // names cut into the front, and the light of the metal that fills them. uRow: when the metal reaches a row, the line it runs on, the top of the row, how long it is
  uniform vec4 uRow[8];uniform vec4 uHole,uFlat;uniform vec3 uHk;uniform vec2 uIs;uniform float uHead,uCool,uLeft,uWarm;
#endif

#ifdef SLOT
  // four words, cut right through the stone. Each cut points at its own hour, so light only falls through when the sun stands there. uHm: from the floor to the picture of the letters. uHs: where the sun stands at that hour, uHy: from what height to what height the row goes. uSl: where the sun is now, uTk: how thick the stone is
  uniform sampler2D tWd;uniform mat3 uHm[4];uniform vec2 uHs[4],uHy[4],uSl;uniform float uTk,uSoak;
  float slot(vec2 a,int k){float z=a.y/uHs[k].y;vec2 u=(uHm[k]*vec3(a.x-z*uHs[k].x,z,1.)).xy,e=min(u,1.-u);if(min(e.x,e.y)<0.)return 0.;vec4 c=textureLod(tWd,u,0.);return k==0?c.r:k==1?c.g:k==2?c.b:c.a;}
#endif

#ifdef YEAR
  // a block cut by a wire. vQ: the place on this side in metres, and what the side is (0 the front, 1 cut by the wire). uVs: how much bigger the block is than it stands here. uBare: how far the layer around it has moved away, so the cut that was just laid open still glows (z of the edge, how long it glows, how strong)
  varying vec3 vQ;uniform float uVs,uDeep;uniform vec3 uBare;uniform sampler2D tC;
  // rock that nobody has worked on: the same picture at two sizes, turned, so no pattern shows
  void crag(vec2 p,vec3 T,vec3 B,inout vec3 N,out vec3 al,out float ro,out float ao){vec2 q=mat2(.829,.559,-.559,.829)*p;vec4 a=texture2D(tC,p/9.),b=texture2D(tC,q/21.+.37),c=texture2D(tC,q/3.1+.11);vec2 n=(a.rg*2.-1.)*.85+(b.rg*2.-1.)*.75+(c.rg*2.-1.)*.35;N=normalize(N+T*n.x+B*n.y);ao=a.a*mix(.45,1.,b.a)*1.35;
    float cl=texture2D(tN,p*.017+.3).r,cr=pow(texture2D(tG,p*.37).r,2.2),st=texture2D(tN,vec2(p.x*.045,p.y*.006)).g;al=vec3(.098,.094,.092)*(.35+1.15*cl)+vec3(cr)*.55;al*=.40+.9*a.b;al*=mix(.55,1.1,smoothstep(.35,.62,st));ro=.72;}
#endif
#ifdef FACE
  // someone stands in front of the polished stone, and it shows him, as a mirror would: as far behind it as he stands before it. tF: his photo on black, tFn: which way each part of him faces, so the lamp can light him. uMe: the middle of the picture, how far behind the stone (z), how wide. uMk: how much of it, how clear (0 seen in granite, 1 only him), light from everywhere, light of the lamp. uMw: where the lamp is
  uniform sampler2D tF,tFn;uniform vec4 uMe,uMk;uniform vec3 uMw;
#endif
#ifdef LIFT
  uniform vec3 uUp;uniform vec2 uUr;uniform float uGli; // light from below, on the slope: how strong, and from where to where along the slope. uGli: how many crystals flash
#endif
  varying vec3 vW,vN,vO,vT;varying vec4 vU;varying float vP;uniform float uPx,uIn,uCut,uWet,uBead,uLn,uDry,uHone;uniform mat3 uIm;uniform sampler2D tI;uniform vec3 uLine;uniform vec2 uRun;
  vec3 hh(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yxz+33.33);return fract((q.xxy+q.yzz)*q.zyx);}
  // how deep the edge is chipped at this place along the border
  float chip(float t){float k=texture2D(tN,vec2(t*.017,.37)).r*.5+texture2D(tN,vec2(t*.11,.71)).g*.32+texture2D(tN,vec2(t*.57,.13)).g*.18;return .022+.34*pow(max(k-.50,0.)*3.,1.5);}
#ifdef FACE
  vec3 face(vec3 N){vec3 h=cameraPosition+(vW-cameraPosition)*((uMe.z-cameraPosition.z)/(vW.z-cameraPosition.z));vec2 q=(h.xy-uMe.xy)/uMe.w+.5+N.xy*.10*(1.-uMk.y);if(q.x<=0.||q.y<=0.||q.x>=1.||q.y>=1.)return vec3(0.);
    vec3 f=pow(texture2D(tF,q).rgb,vec3(2.2)),m=texture2D(tFn,q).rgb;f=mix(vec3(dot(f,vec3(.30,.59,.11))),f,.80);f/=1.+2.6*max(max(f.r,max(f.g,f.b))-.32,0.);vec2 b=m.rg*2.-1.;vec3 n=normalize(vec3(b,sqrt(max(1.-dot(b,b),.05)))),L=uMw-vec3(h.xy,uMe.z+.06);float r2=dot(L,L),li=max(dot(n,L)/sqrt(r2)*.78+.22,0.)/(r2+.05);
    return f*(uMk.z+uMk.w*li*vec3(1.,.955,.91))*smoothstep(0.,.16,q.x)*smoothstep(1.,.84,q.x)*smoothstep(.0,.52,q.y);}
#endif
  // one layer of standing drops: slope of the drop, and where it is
  vec3 bead(vec2 p,float s,float many,float sd){vec2 q=p*s,i=floor(q),f=q-i-.5;vec3 h=hh(i+sd);if(h.z>many)return vec3(0.);float r=.10+.30*fract(h.z*37.)*fract(h.z*37.);vec2 d=(f-(h.xy-.5)*(1.-2.*r))/r;d.y*=.88;d.x+=.18*sin(d.y*2.+h.x*9.);float l=length(d);return l<1.?vec3(d*(.35+.65*l),1.-smoothstep(.93,1.,l)):vec3(0.);}
  void main(){if(uOnly>.5){gl_FragColor=vec4(0.);return;}if(vW.y<uCut)discard;
#ifdef FACE
    if(uMk.y>.964&&uMk.x>.99&&vU.w>.5&&vQ.z<.5){gl_FragColor=vec4(veil(face(vec3(0.))+.0004,vW),length(cameraPosition-vW));return;} // only the face is left to see: the stone itself needs no work
#endif
    vec3 E=cameraPosition-vW;float R=length(E);vec3 V=E/R,N=normalize(vN),Z=N,T=normalize(vT),al,F0=vec3(.045),em=vec3(0.),add=vec3(0.);float ro=.2,ao=1.,px=R*uPix/max(dot(N,V),.12);vec3 glow0=vec3(0.);
#ifdef YEAR
    px*=uVs;
#endif

#ifdef SLOT
    vec4 gash=vec4(0.);
#endif
    if(vU.w<.5){vec3 B=cross(N,T);
#ifdef YEAR
      crag(vU.xy,T,-B,N,al,ro,ao);ao*=clamp(vQ.z-2.,.12,1.);if(false)
#endif
      rough(vU.xy,T,-B,R,N,al,ro,ao);float c=chip(vU.x)*1.3;if(vU.y<c){N=normalize(mix(N,normalize(Z*.6+B),.7));ao=mix(ao,1.,.6);}
#ifdef CAST
      if(Z.x>.9){vec2 f2=smoothstep(uFlat.xy,uFlat.xy+.03,vO.zy)*(1.-smoothstep(uFlat.zw-.03,uFlat.zw,vO.zy));float f=f2.x*f2.y,sw=texture2D(tN,vO.zy*vec2(.21,9.)).g*.6+texture2D(tN,vO.zy*vec2(.9,31.)).g*.4;vec3 n0=normalize(Z+vec3(0.,(sw-.5)*.16,0.));N=normalize(mix(N,n0,f));al=mix(al,vec3(.105)*(.72+.5*sw),f);ro=mix(ro,.62,f);ao=mix(ao,1.,f);}
#endif
tide(vW.y+9.*uDry,texture2D(tN,vU.xy*.05).g,al,ro);}
    else if(vU.w>1.5){al=vec3(.03);ro=.8;
#ifdef CAST
      rough(vO.xy*uPx,vec3(1.,0.,0.),vec3(0.,1.,0.),R,N,al,ro,ao);tide(vW.y,texture2D(tN,vO.xy*.05).g,al,ro);
#endif
    }
    else{vec3 B=cross(N,T);vec2 p=vO.xy*uPx;
#ifdef YEAR
      p=vQ.xy;
#endif
      float cl=texture2D(tN,p*.019).r,run=texture2D(tN,vec2(p.x*.16,p.y*.011)+.4).g*.7+texture2D(tN,vec2(p.x*.6,p.y*.03)+.1).g*.3;
      vec4 g=texture2D(tG,p*.55),g2=texture2D(tG,p*.203+.3);float tone=pow(mix(g.r,g2.r,.4),2.2),wet=uWet*smoothstep(.44,.60,run)+(1.-smoothstep(.6,2.6,vW.y+9.*uDry+cl*2.-1.));wet=clamp(wet,0.,1.);
      al=vec3(tone)*vec3(1.,.985,.975)*(.26+.26*cl);al=mix(al,vec3(.052,.050,.049)*(.55+.8*cl)+al*1.6,uHone);ro=mix(mix(.085+.32*mix(g.g,g2.g,.5)*(.55+.9*cl),.60,uHone),.035,wet);al*=1.-.4*wet;
      // polish is never perfectly flat
      vec2 w1=texture2D(tN,p*.043).rg-.5,w2=texture2D(tN,p*.31).rg-.5;
#ifdef YEAR
      if(vQ.z<.5){vec2 pw=p/uVs;w1=texture2D(tN,pw*.043).rg-.5;w2=texture2D(tN,pw*.31).rg-.5;}
#endif
      vec3 X=normalize(cross(vec3(0.,1.,0.),N)),Y=cross(N,X);N=normalize(N+(X*w1.x+Y*w1.y)*.020+(X*w2.x+Y*w2.y)*.010*(1.-wet));
      // a few crystals lie so that they flash
#ifdef YEAR
#define NEAR (R*uVs) // the crystals of a small stone are small
#else
#define NEAR R
#endif
      if(NEAR<46.){float id=texelFetch(tG,ivec2(fract(p*.55)*1024.),0).b;if(id>.012){vec3 h=fract(sin(id*vec3(311.7,127.1,74.7))*4375.85);vec3 fn=normalize(N+(X*(h.x-.5)+Y*(h.y-.5))*1.1);
#ifdef LIFT
        if(fract(h.x*7.31)<uGli)
#endif
#ifdef YEAR
        if(fract(h.x*7.31)<.45)
#endif
        add+=studio(reflect(-V,fn),.06)*(.10+.5*h.z)*smoothstep(46.,14.,NEAR);}}
      // drops standing on the stone, and one in a while that runs down
      if(uBead>0.&&R<22.){vec3 b=bead(p,7.,.34,3.);vec3 b2=bead(p+.37,19.,.42,17.),b3=bead(p*mat2(.8,.6,-.6,.8),46.,.40,41.);b2.z*=1.-smoothstep(.10,.24,px*19.);b3.z*=1.-smoothstep(.10,.24,px*46.);if(b2.z>b.z)b=b2;if(b3.z>b.z)b=b3;
        float col=floor(p.x*3.1);vec3 h=hh(vec2(col,7.));float sp=.10+.22*h.x,yy=p.y+uT*sp+.35*sin(uT*sp*2.6+h.y*9.)*h.z,ci=floor(yy*.42),fy=fract(yy*.42);vec3 hc=hh(vec2(col,ci));float cx=(col+.5+(hc.x-.5)*.6+.05*sin(p.y*7.+h.x*6.))/3.1;vec2 dd=vec2((p.x-cx)/.034,(fy-.12)/.42/.046);if(hc.y>.45){float l=length(dd);if(l<1.)b=vec3(dd*(.35+.65*l),1.-smoothstep(.93,1.,l));else if(fy>.12&&abs(p.x-cx)<.022){float tr=(1.-smoothstep(.12,.95,fy))*(1.-abs(p.x-cx)/.022);wet=max(wet,tr);ro=mix(ro,.03,tr);al*=1.-.4*tr;}}
        if(b.z>0.){float a=b.z*uBead*smoothstep(22.,12.,R);vec3 bn=normalize(N+(X*b.x+Y*b.y)*1.15);N=normalize(mix(N,bn,a));ro=mix(ro,.02,a);F0=mix(F0,vec3(.03),a);al*=1.-.5*a;vec3 th=reflect(-V,normalize(Z-(X*b.x+Y*b.y)*.8));add+=studio(th,.12)*.16*a*smoothstep(.2,1.,length(b.xy));}}
      // the shade the steel letters leave on the stone

#ifndef CAST
      if(uIn>0.
#ifdef YEAR
        &&vQ.z<.5
#endif
      ){vec2 iu=(uIm*vec3(vO.xy,1.)).xy;if(iu.x>-.05&&iu.y>-.15&&iu.x<1.05&&iu.y<1.15){float a1=textureLod(tI,iu,2.).r,a2=textureLod(tI,iu+vec2(-.004,.03),3.4).r;ao*=1.-.75*a1*uIn;ao*=1.-.45*a2*uIn;}}
#endif
#ifdef CAST
      {vec2 iu=(uIm*vec3(vO.xy,1.)).xy;if(iu.x>0.&&iu.y>0.&&iu.x<1.&&iu.y<1.){float ld=max(log2(px/uIs.x*1024.),0.);vec2 e=vec2(.012+px*.5)/uIs;vec4 rw=uRow[7];float bd=9.;for(int i=0;i<8;i++){float d=abs(vO.y-(uRow[i].y+uRow[i].z)*.5);if(d<bd){bd=d;rw=uRow[i];}}bool last=rw.x>1e5;float kk=last?uHk.y:1.;
        // the cut: rough and dark inside, its edges catch the light
        if(vO.y>rw.y+.3&&vO.y<rw.z+.12&&kk>.01){float c0=textureLod(tI,iu,ld).r*kk,gx=textureLod(tI,iu+vec2(e.x,0.),ld).r-textureLod(tI,iu-vec2(e.x,0.),ld).r,gy=textureLod(tI,iu+vec2(0.,e.y),ld).r-textureLod(tI,iu-vec2(0.,e.y),ld).r,eg=min(abs(gx)+abs(gy),1.)*kk;
          N=normalize(N+(X*gx+Y*gy)*.85*kk);al=mix(al,vec3(.016)+al*.42,c0*.85);ro=mix(ro,.66,max(c0,eg));if(last)em+=vec3(2.3,.075,.11)*eg*uHk.y;}
        float ag=uHead-rw.x-clamp(vO.x-uLeft,0.,rw.w)-clamp(vO.y-rw.y,0.,1.9)*.6,ht=(ag>0.?exp(-ag/uCool):exp(ag*1.6)*.7)*uWarm;if(last)ht=uHk.z;
        if(ht>.012)glow0=ember(ht)*(textureLod(tI,iu,4.6).r*.95+textureLod(tI,iu,6.4).r*.95);}
      // the frame of the open place
      if(uHk.x>0.){vec2 q=abs(vO.xy-(uHole.xy+uHole.zw)*.5)-(uHole.zw-uHole.xy)*.5;float d=abs(length(max(q,vec2(0.)))+min(max(q.x,q.y),0.));glow0+=vec3(1.,.035,.05)*uHk.x*(1.6*exp(-d*3.2)+.55*exp(-d*.75));}}
#endif
#ifdef SLOT
      {int k=-1;float v0=0.;for(int i=0;i<4;i++)if(vW.y>uHy[i].x&&vW.y<uHy[i].y){float v=slot(vW.xy,i);if(v>v0){v0=v;k=i;}}if(k>=0){float aa=clamp(px*.9,.02,.4);gash.a=smoothstep(.5-aa,.5+aa,v0);
        if(gash.a>.002){vec2 sh=uTk*(-V.xy/max(V.z,.08)-uHs[k]),q;float s=1.,vp=max(v0,.5);for(int i=1;i<=9;i++){float si=float(i)/9.,v=slot(vW.xy+sh*si,k);if(v<.5){s=si-clamp((.5-v)/max(vp-v,1e-3),0.,1.)/9.;break;}vp=v;}q=vW.xy+sh*s;
          vec2 g3=vec2(slot(q+vec2(.05,0.),k)-slot(q-vec2(.05,0.),k),slot(q+vec2(0.,.05),k)-slot(q-vec2(0.,.05),k));vec3 nw=normalize(vec3(g3+1e-4,.02));vec2 s2=uTk*(uSl-uHs[k])*(1.-s);float li=smoothstep(.40,.58,min(slot(q+s2*.5,k),slot(q+s2,k))),rk=.5+.9*texture2D(tG,vec2(q.x+q.y,s*uTk)*.5).r;
          gash.rgb=s>.999?air(-V)+uSunC*(3.*pow(max(dot(-V,uSunD),0.),900.)+.25*pow(max(dot(-V,uSunD),0.),18.)):rk*(uSunC*li*(.10+.5*max(dot(nw,uSunD),0.))*mix(.35,1.,s)+soft(nw)*.05*(1.-s*.8));
          gash.rgb+=uSunC*uSoak*li*.05;}
        float eg=smoothstep(.36,.5,v0)*(1.-gash.a);N=normalize(N+(X*(slot(vW.xy+vec2(.06,0.),k)-v0)+Y*(slot(vW.xy+vec2(0.,.06),k)-v0))*3.*eg);ro=mix(ro,.45,eg);}}
#endif
#ifdef YEAR
      al*=vQ.z<.5?uDeep:1.;
      if(vQ.z>.5){float a=p.y*3.1+.9*texture2D(tN,vec2(p.y*.07,p.x*.012)).r,s1=texture2D(tN,vec2(a*.9,p.x*.006)).g*.6+texture2D(tN,vec2(a*2.7,p.x*.02)).g*.4;N=normalize(N+Y*(s1-.5)*.13);float s2=texture2D(tN,p*vec2(.021,.05)+.2).r;al=mix(al,vec3(.034)*(.35+1.1*s1)*(.35+1.3*s2)+al*.22,.85);ro=mix(ro,.40,.8);
        if(uBare.z>0.){float d=vW.z-uBare.x;if(d>0.)glow0+=ember(exp(-d/uBare.y)*uBare.z*(.75+.5*s1));}}
#endif
      // chips along the edge
      float c=chip(vU.x);if(vU.z<c){vec3 n=vec3(texture2D(tR,vU.xz*vec2(.21,.8)).rg*2.-1.,.4);float s=smoothstep(c,c-.02-px,vU.z);N=normalize(mix(N,normalize(Z*.75-B*.75+T*n.x*.7+B*n.y*.5),s));al=mix(al,vec3(.075),s);ro=mix(ro,.62,s);}
      // the thin line of red light, sunk into the front
      if(uLine.r>0.){float w=max(.016*uLn,px*.62),q=abs(vU.z-.19*uLn),ln=1.-smoothstep(w-px*.5,w+px*.5,q),on=uRun.x<=uRun.y?step(uRun.x,vP)*step(vP,uRun.y):step(uRun.x,vP)+step(vP,uRun.y);if(vU.z>RINGM-.001)on=0.;em+=uLine*on*(ln*min(1.,.016*uLn/w*1.6+.35)+.030*exp(-q*3.2/uLn));al*=1.-ln*on;}}
    vec3 dif=soft(N)*(1.-.72*uHone*step(.5,vU.w)),F=F0+(max(vec3(1.-ro),F0)-F0)*pow(1.-clamp(dot(N,V),0.,1.),5.),spe=studio(reflect(-V,N),ro)*F,ld=vec3(0.);lamps(vW,N,V,ro,F0,ld,spe);dif+=ld*(vU.w>.5?2.6:1.)+glow0*2.6;
#ifdef LIFT
    if(vU.w<.5&&vP>-1.){float un=max(-Z.y,0.),sl=length(vO.xy)*uPx;dif+=uUp*smoothstep(.35,.75,un)*max(-N.y+.15,0.)*smoothstep(uUr.x-2.5,uUr.x+3.5,sl)*(.45+1.3*texture2D(tN,vec2(sl,vO.z*uPx)*.11).g);}
#endif
spe+=glow0*F*.6;if(uSunC.r>0.){float nl=max(dot(N,uSunD),0.);
#ifdef YEAR
      nl*=nl>0.?sun(vW+Z*.05,Z):1.;if(vU.w>.5&&vQ.z<.5)nl*=.30;
#endif
      dif+=uSunC*nl;spe+=uSunC*F*pow(max(dot(N,normalize(uSunD+V)),0.),mix(200.,8.,ro))*nl*.5;}
    float foot=uDry>.5?1.:mix(.4,1.,smoothstep(0.,4.5,vW.y));vec3 c=(al*dif*ao+spe*mix(1.,ao,.85)+add*ao)*foot+em;
#ifdef SLOT
    c=mix(c,gash.rgb,gash.a);
#endif
#ifdef FACE
    if(vU.w>.5&&vQ.z<.5&&uMk.x>.001){vec3 g=face(N);float gr=texture2D(tG,vQ.xy*.55).r;c=min(c,vec3(mix(24.,.9,sqrt(uMk.y))))*(1.-uMk.y*.985)+g*uMk.x*mix(.30+1.9*gr*gr,1.,uMk.y);}
#endif
    gl_FragColor=vec4(veil(c,vW),R);}`.replace(/RINGM/g,RING.toFixed(3)),u,{defines:o.defines||{}});
  const me=new THREE.Mesh(g,m);me.u=u;return me};
// its outline on the screen, in points of the page, and whether a finger is on it
export const outline=(m,stage)=>{m.updateWorldMatrix(true,false);const Q=m.geometry.userData.P.map(([x,y])=>V3(x,y,0).applyMatrix4(m.matrixWorld).project(stage.cam));return Q.some(v=>v.z>1)?null:Q.map(v=>[(v.x*.5+.5)*stage.css[0],(.5-v.y*.5)*stage.css[1]])};
export const under=(Q,x,y)=>{let c=false;if(Q)for(let i=0,j=Q.length-1;i<Q.length;j=i++)if((Q[i][1]>y)!==(Q[j][1]>y)&&x<(Q[j][0]-Q[i][0])*(y-Q[i][1])/(Q[j][1]-Q[i][1])+Q[i][0])c=!c;return c};
// ---------------------------------------------------------------- words in raised steel
export const steelWord=(d,o)=>{const S=o.h/1000,b=26,z=o.z||.30,pos=[],nor=[],aC=[],aI=[],I=[];let c=0,li=-1;const v=(x,y,zz,n,cx,cy)=>{pos.push(x,y,zz);nor.push(...n);aC.push(cx,cy);aI.push(li);return c++};
  const ins=(C,k)=>C.map((p,i)=>{const a=C[(i+C.length-1)%C.length],q=C[(i+1)%C.length],u=V2(p.x-a.x,p.y-a.y).normalize(),w=V2(q.x-p.x,q.y-p.y).normalize(),n0=V2(-u.y,u.x),n1=V2(-w.y,w.x),s=k/Math.max(1+n0.dot(n1),.35);return V2(p.x+(n0.x+n1.x)*s,p.y+(n0.y+n1.y)*s)});
  for(const[outs,holes]of d.g){li++;const read=a=>{const r=[];for(let i=0;i<a.length;i+=2)r.push(V2(a[i],a[i+1]));return r},O=outs.map(read),H=holes.map(read);let x0=1e9,x1=-1e9;for(const C of O)for(const p of C){x0=Math.min(x0,p.x);x1=Math.max(x1,p.x)}const cx=p=>(p.x-(x0+x1)/2)/500,cy=p=>(p.y-500)/500;
    for(const C of[...O,...H]){const Q=ins(C,b);for(let i=0;i<C.length;i++){const j=(i+1)%C.length,p=C[i],q=C[j],t=V2(q.x-p.x,q.y-p.y).normalize(),n=[t.y,-t.x,0],m=[t.y*.72,-t.x*.72,.69];let a=v(p.x,p.y,0,n,cx(p),cy(p)),e=v(q.x,q.y,0,n,cx(q),cy(q)),f=v(q.x,q.y,z-b*S*.8,n,cx(q),cy(q)),h=v(p.x,p.y,z-b*S*.8,n,cx(p),cy(p));I.push(a,e,f,a,f,h);a=v(p.x,p.y,z-b*S*.8,m,cx(p),cy(p));e=v(q.x,q.y,z-b*S*.8,m,cx(q),cy(q));f=v(Q[j].x,Q[j].y,z,m,cx(q),cy(q));h=v(Q[i].x,Q[i].y,z,m,cx(p),cy(p));I.push(a,e,f,a,f,h)}}
    for(const C of O){const mine=H.filter(h=>{let ins=false;const p=h[0];for(let i=0,j=C.length-1;i<C.length;j=i++)if((C[i].y>p.y)!==(C[j].y>p.y)&&p.x<(C[j].x-C[i].x)*(p.y-C[i].y)/(C[j].y-C[i].y)+C[i].x)ins=!ins;return ins}),A=ins(C,b),Hs=mine.map(h=>ins(h,b)),all=[...A,...Hs.flat()],base=all.map(p=>v(p.x,p.y,z,[0,0,1],cx(p),cy(p)));for(const t of THREE.ShapeUtils.triangulateShape(A,Hs))I.push(base[t[0]],base[t[1]],base[t[2]])}}
  // from letter units to the front of the stone: centre, height of a capital, turn
  const co=Math.cos(o.turn||0),si=Math.sin(o.turn||0);for(let i=0;i<pos.length;i+=3){const x=(pos[i]-d.w/2)*S,y=(pos[i+1]-500)*S;pos[i]=o.x+x*co-y*si;pos[i+1]=o.y+x*si+y*co;const a=nor[i],e=nor[i+1];nor[i]=a*co-e*si;nor[i+1]=a*si+e*co}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));g.setAttribute('aC',new THREE.Float32BufferAttribute(aC,2));g.setIndex(I);if(o.when)g.setAttribute('aS',new THREE.Float32BufferAttribute(aI.map((l,i)=>o.when(pos[i*3],pos[i*3+1],l)),1));
  const m=metal(g,o,co,si);return m};
// the material of everything in steel. With HOT it is poured: aS says when the metal gets there, uHead how far it has come
export const metal=(g,o={},co=1,si=0)=>{
  const u={uK:{value:1},uDir:{value:V2(co,si)},uCut:{value:0},uPx:{value:o.k||1},...(o.u||{})};
  const m=new THREE.Mesh(g,mat(`attribute vec2 aC;varying vec3 vW,vN,vO;varying vec2 vC;
#ifdef HOT
  attribute float aS;varying float vS;
#endif
  void main(){vO=position;vC=aC;
#ifdef HOT
  vS=aS;
#endif
  vN=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,
  EMBER+`varying vec3 vW,vN,vO;varying vec2 vC;uniform float uK,uCut,uPx;uniform vec2 uDir;
#ifdef HOT
  varying float vS;uniform float uHead,uCool,uStay,uWarm;
#endif
#ifdef YOURS
  uniform float uFill[8];uniform vec2 uRise;
#endif
  void main(){
#ifdef HOT
    float age=uHead-vS;
#ifdef YOURS
    float lv=uFill[int(vS+.5)],yy=(vO.y-uRise.x)/uRise.y+(texture2D(tN,vO.xy*.35+uT*.05).r-.5)*.10*step(.001,lv);age=lv<.002?-1.:(lv*1.12-yy)*uRise.y;
#endif
    if(age<0.)discard;
#endif
    if(uOnly>.5){gl_FragColor=vec4(0.);return;}if(vW.y<uCut)discard;vec3 E=cameraPosition-vW;float R=length(E);vec3 V=E/R,N=normalize(vN),X=normalize(cross(vec3(0.,1.,0.),N)+1e-4),Y=cross(N,X);float top=smoothstep(.9,.99,abs(N.z));vec2 p=vec2(dot(vO.xy,uDir),dot(vO.xy,vec2(-uDir.y,uDir.x)))*uPx;
    // brushed along the word, and very slightly domed, so that light slides over it
    float br=texture2D(tN,p*vec2(.12,5.3)).g*.6+texture2D(tN,p*vec2(.5,17.)).g*.4;N=normalize(N+top*(X*vC.x*.035+Y*vC.y*.05+Y*(br-.5)*.10));float ro=.17+.20*br;vec3 F0=vec3(.60,.60,.615)*(.8+.25*br),Q=reflect(-V,N);
    vec3 spe=studio(Q,ro)*F0,dif=vec3(0.);
#ifdef HOT
    vec3 s2=vec3(0.);lamps(vW,N,V,ro,F0,dif,s2);spe+=min(s2,vec3(2.2));
#else
    lamps(vW,N,V,ro,F0,dif,spe);
#endif
    spe+=uSt*F0*(.055+.34*smoothstep(-.35,1.05,Q.y+.25*Q.x)+.10*exp(-pow((Q.y-.12)*9.,2.)))*uK;
#ifdef HOT
    // a crust forms, the edges cool first, the front is almost white
    float cr=texture2D(tN,vO.xy*.55+vec2(uT*.006,0.)).r*.55+texture2D(tN,vO.xy*2.3-uT*.012).g*.45,h=max(exp(-age/uCool)*uWarm,uStay)*(.70+.62*cr)*(1.-.20*max(vC.x*vC.x,vC.y*vC.y)*top);spe*=1.-.8*smoothstep(.05,.5,h);spe+=ember(h)*mix(.55,1.,top);
#ifdef YOURS
    spe+=vec3(2.6,1.1,.9)*exp(-age*9.);
#else
    spe+=vec3(7.,3.6,3.)*exp(-age*7.)*uWarm;
#endif
#endif
    gl_FragColor=vec4(veil(spe,vW),R);}`,u,{defines:o.defines||{}}));m.u=u;return m};
// a soft picture of the word, only for the shade it leaves on the stone
export const shade=(d,pad=60)=>{const W=1024,H=Math.max(64,2**Math.round(Math.log2(W*(1000+pad*2)/(d.w+pad*2)))),c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');g.fillStyle='#000';g.fillRect(0,0,W,H);g.fillStyle='#fff';const sx=W/(d.w+pad*2),sy=H/(1000+pad*2);g.beginPath();for(const[o,h]of d.g)for(const C of[...o,...h]){for(let i=0;i<C.length;i+=2)g[i?'lineTo':'moveTo']((C[i]+pad)*sx,H-(C[i+1]+pad)*sy);g.closePath()}g.fill('nonzero');
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.NoColorSpace;t.generateMipmaps=true;t.minFilter=THREE.LinearMipmapLinearFilter;t.userData={pad};return t};
export const inkAt=(d,o,pad=60)=>{const S=o.h/1000,w=(d.w+pad*2)*S,h=(1000+pad*2)*S,c=Math.cos(o.turn||0),s=Math.sin(o.turn||0);return new THREE.Matrix3().set(c/w,s/w,.5-(c*o.x+s*o.y)/w,-s/h,c/h,.5-(-s*o.x+c*o.y)/h,0,0,1)};
// ---------------------------------------------------------------- rubble: a few hundred broken pieces, drawn in one go
export const rubble=list=>{const b=new THREE.IcosahedronGeometry(1,2),r=rng(5),q=b.attributes.position,V=V3(),key={};for(let i=0;i<q.count;i++){V.fromBufferAttribute(q,i);const id=V.toArray().map(x=>x.toFixed(3)).join();key[id]??=.72+.5*r();V.multiplyScalar(key[id]);for(const[a,e,f,w]of[[.6,.7,.4,.62],[-.8,.2,.5,.66],[.1,.9,-.4,.6],[.3,-.4,-.9,.7],[-.4,-.7,.5,.72]]){const L=Math.hypot(a,e,f),d=(V.x*a+V.y*e+V.z*f)/L-w;if(d>0)V.addScaledVector(V3(a,e,f),-d/L)}q.setXYZ(i,V.x,V.y,V.z)}b.computeVertexNormals();
  const g=new THREE.InstancedBufferGeometry();g.setAttribute('position',b.attributes.position);g.setAttribute('normal',b.attributes.normal);const n=list.length,P=new Float32Array(n*4),Q=new Float32Array(n*4),S=new Float32Array(n*3);list.forEach((o,i)=>{P.set([o.x,o.y,o.z,r()],i*4);const e=new THREE.Quaternion().setFromEuler(new THREE.Euler(r()*6,r()*6,r()*6));Q.set([e.x,e.y,e.z,e.w],i*4);S.set([o.s*(.7+.6*r()),o.s*(.5+.4*r()),o.s*(.7+.6*r())],i*3)});g.setAttribute('iP',new THREE.InstancedBufferAttribute(P,4));g.setAttribute('iQ',new THREE.InstancedBufferAttribute(Q,4));g.setAttribute('iS',new THREE.InstancedBufferAttribute(S,3));g.instanceCount=n;
  const m=new THREE.Mesh(g,mat(`attribute vec4 iP,iQ;attribute vec3 iS;varying vec3 vW,vN,vL;varying float vR;vec3 tw(vec3 v,vec4 q){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);}void main(){vL=position*iS;vR=iP.w;vec3 p=tw(vL,iQ);vN=tw(normalize(normal/iS),iQ);vW=p+iP.xyz;gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`,
  ROCK+`varying vec3 vW,vN,vL;varying float vR;void main(){if(uOnly>.5){gl_FragColor=vec4(0.);return;}if(vW.y<0.)discard;vec3 E=cameraPosition-vW;float R=length(E);vec3 V=E/R,fn=cross(dFdx(vW),dFdy(vW)),N=normalize(vN),T,B,al;float ro,ao,fl=length(fn);if(fl>1e-9&&R<70.)N=normalize(mix(N,fn/fl,.6));T=normalize(cross(vec3(.3,1.,.2),N));B=cross(N,T);rough(vec2(dot(vW,T),dot(vW,B))*2.3+vR*8.,T,B,R,N,al,ro,ao);tide(vW.y*2.2,vR,al,ro);vec3 F0=vec3(.045),dif=soft(N),F=F0+(1.-F0)*pow(1.-clamp(dot(N,V),0.,1.),5.)*(1.-ro*.8),spe=studio(reflect(-V,N),ro)*F;lamps(vW,N,V,ro,F0,dif,spe);if(uSunC.r>0.)dif+=uSunC*max(dot(N,uSunD),0.);gl_FragColor=vec4(veil((al*dif*ao+spe*ao)*mix(.35,1.,smoothstep(0.,.5,vW.y)),vW),R);}`));m.frustumCulled=false;return m};
