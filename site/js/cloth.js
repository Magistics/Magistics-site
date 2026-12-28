// Shirts on a rail. The folds come from a cloth simulation (make/cloth), two moments of it, and the shirt drifts between them.
import {THREE,V3} from './util.js';
import {mat} from './world.js';
export const shirts=(d,list,ink)=>{const raw=s=>{const b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return Float32Array.from(new Int16Array(u.buffer),v=>v/d.k)},A=raw(d.a),B=raw(d.b),n=d.n,W=new Float32Array(n*3),id=[new Map(),new Map()],I=[],key=(i,j)=>(i+500)*1000+j;let c=0;
  for(const[s,i,j0,m,t,b]of d.col)for(let j=0;j<m;j++,c++){id[s].set(key(i,j0+j),c);W.set([i*d.h,j==0?t/1e4:j==m-1?b/1e4:(j0+j)*d.h,s],c*3)}
  for(const s of[0,1]){const M=id[s],g=(i,j)=>M.has(key(i,j))?M.get(key(i,j)):-1,f=(a,b,c)=>s?I.push(a,c,b):I.push(a,b,c);for(let i=-60;i<60;i++)for(let j=-1;j<60;j++){const a=g(i,j),b=g(i+1,j),e=g(i,j+1),h=g(i+1,j+1),q=(a>=0)+(b>=0)+(e>=0)+(h>=0);if(q==4){if((i+j)&1){f(a,e,h);f(a,h,b)}else{f(a,e,b);f(b,e,h)}}else if(q==3){if(a<0)f(b,e,h);else if(b<0)f(a,e,h);else if(e<0)f(a,h,b);else f(a,e,b)}}}
  const nor=P=>{const N=new Float32Array(n*3);for(let t=0;t<I.length;t+=3){const a=I[t]*3,b=I[t+1]*3,c=I[t+2]*3,ux=P[b]-P[a],uy=P[b+1]-P[a+1],uz=P[b+2]-P[a+2],vx=P[c]-P[a],vy=P[c+1]-P[a+1],vz=P[c+2]-P[a+2],x=uy*vz-uz*vy,y=uz*vx-ux*vz,z=ux*vy-uy*vx;for(const k of[a,b,c]){N[k]+=x;N[k+1]+=y;N[k+2]+=z}}return N},NA=nor(A),NB=nor(B);
  // the hanger: two arms and a hook, thin steel
  const xp=[],xn=[],xi=[];const rod=(a,b,r)=>{const t=V3().subVectors(b,a).normalize(),u=V3(0,0,1),v=V3().crossVectors(t,u),k=n+xp.length/3;for(let i=0;i<=8;i++){const w=i/8*6.2832,o=V3().addScaledVector(u,Math.sin(w)).addScaledVector(v,Math.cos(w));for(const p of[a,b]){xp.push(p.x+o.x*r,p.y+o.y*r,p.z+o.z*r);xn.push(o.x,o.y,o.z)}if(i<8){const j=k+i*2;xi.push(j,j+1,j+3,j,j+3,j+2)}}};
  rod(V3(0,.034,0),V3(.214,-.026,0),.0055);rod(V3(0,.034,0),V3(-.214,-.026,0),.0055);rod(V3(0,.028,0),V3(0,.135,0),.0034);for(let i=0;i<7;i++){const p=a=>V3(.027-.027*Math.cos(a),.135+.027*Math.sin(a),0);rod(p(i/7*3.6),p((i+1)/7*3.6),.0034)}
  const g=new THREE.InstancedBufferGeometry(),F=(a,b,m=3)=>{const r=new Float32Array(a.length+b.length);r.set(a);r.set(b,a.length);return new THREE.BufferAttribute(r,m)},m=xp.length/3;g.setAttribute('position',F(A,xp));g.setAttribute('aB',F(B,xp));g.setAttribute('normal',F(NA,xn));g.setAttribute('aN',F(NB,xn));g.setAttribute('aW',F(W,Array.from({length:m},()=>[0,0,2]).flat()));g.setIndex([...I,...xi]);
  // list: x y z, which way it faces, 1 or -1 to mirror it
  g.setAttribute('iA',new THREE.InstancedBufferAttribute(new Float32Array(list.flatMap(p=>[p.x,p.y,p.z,p.yaw])),4));g.setAttribute('iB',new THREE.InstancedBufferAttribute(new Float32Array(list.flatMap((p,i)=>[p.m||1,i*2.4])),2));g.instanceCount=list.length;
  const u={tPr:{value:ink},uGlow:{value:1}},M=new THREE.Mesh(g,mat(`attribute vec3 aB,aN,aW;attribute vec4 iA;attribute vec2 iB;uniform float uT;varying vec3 vW,vN,vC,vX;void main(){float k=.5+.5*sin(uT*.62+iB.y),st=step(1.5,aW.z);vec3 p=mix(position,aB,k),n=normalize(mix(normalize(normal),normalize(aN),k));p.x*=iB.x;n.x*=iB.x;
    float a=.035*sin(uT*.9+iB.y)+.02*sin(uT*1.7+iB.y*2.),c=cos(a),s=sin(a);p.y-=.135;p=vec3(p.x,p.y*c-p.z*s,p.z*c+p.y*s);n=vec3(n.x,n.y*c-n.z*s,n.z*c+n.y*s);p.y+=.135;float w=iA.w+.16*sin(uT*.37+iB.y*1.7),cw=cos(w),sw=sin(w);p=vec3(p.x*cw+p.z*sw,p.y,p.z*cw-p.x*sw);n=vec3(n.x*cw+n.z*sw,n.y,n.z*cw-n.x*sw);
    vW=p+iA.xyz;vN=n;vC=vec3(aW.x*iB.x,aW.y,aW.z);vX=vec3(cw,0.,-sw);gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.);}`,
  `varying vec3 vW,vN,vC,vX;uniform sampler2D tPr;uniform float uGlow;void main(){if(uOnly>.5){gl_FragColor=vec4(0.);return;}vec3 E=cameraPosition-vW;float R=length(E);vec3 V=E/R,N=normalize(vN),dif=vec3(0.),spe=vec3(0.),em=vec3(0.);
    if(vC.z>1.5){vec3 F0=vec3(.55,.55,.565);spe=studio(reflect(-V,N),.22)*F0;vec3 s2=vec3(0.);lamps(vW,N,V,.30,F0,dif,s2);spe+=min(s2,vec3(1.6));gl_FragColor=vec4(veil(spe,vW),R);return;}
    bool in_=dot(N,V)<0.;if(in_)N=-N;float back=step(.5,vC.z);vec2 q=vC.xy;
    // jersey: fine ribs of the knit, seen only from close by
    float fine=smoothstep(.0011,.00035,R*uPix),kn=(sin(q.x*3600.)*.5+sin(q.y*2600.+sin(q.x*1800.)*2.)*.5)*fine,wv=texture2D(tN,q*2.3).g-.5;vec3 Y=vec3(0.,1.,0.);N=normalize(N+vX*(kn*.10+wv*.05)+Y*(kn*.06));
    vec3 al=vec3(.0105,.0103,.0110)*(1.+.35*kn+.5*wv);float ro=.86;
    // collar, sleeve ends and hem have a stitched band
    float nk=length(vec2(q.x/.095,q.y/(back>.5?.022:.085))),ring=(nk-1.)*(back>.5?.05:.085);if(abs(q.x)<.125&&ring<.019&&ring>-.01){al*=.72;N=normalize(N+vX*sin(atan(q.x,q.y)*210.)*.16*fine);al*=1.-.5*smoothstep(.0022,.0008,abs(ring-.0185));}
    float hm=abs(q.y-.712),cf=abs(abs(q.x)-.478);al*=1.-.45*smoothstep(.0016,.0006,min(hm,cf))*(.6+.4*step(.5,fract((q.x+q.y)*160.)));
    // the print: the mark, and a place for one more name next to it. White ink that sends light straight back to the lamp, the empty box in a line of light
    float pr=0.,bx=0.;vec2 e=vec2(.5+q.x/.330,(q.y-.150)/.1238);if(back<.5&&!in_&&e.x>0.&&e.y>0.&&e.x<1.&&e.y<1.){vec4 t=texture2D(tPr,vec2(e.x,1.-e.y));pr=t.r;bx=t.g;}
    if(back>.5&&in_&&abs(q.x)<.021&&abs(q.y-.050)<.013){al=vec3(.42);vec2 z=vec2(.5-q.x/.036,.5-(q.y-.050)/.0225);if(z.x>0.&&z.x<1.&&z.y>0.&&z.y<1.)al*=1.-.95*texture2D(tPr,vec2(z.x*.44+.012,z.y*.92+.04)).r;}
    al=mix(al,vec3(.40,.40,.395),pr);ro=mix(ro,.5,pr);dif=soft(N)*mix(1.,.8,back);lamps(vW,N,V,ro,vec3(.035),dif,spe);if(uSunC.r>0.)dif+=uSunC*max(dot(N,uSunD),0.);
    // cotton glows a little at its edges, where light passes along the fibres
    float nv=clamp(dot(N,V),0.,1.);vec3 sheen=vec3(0.);for(int i=0;i<2;i++){vec3 L=uPl[i]-vW;float d2=dot(L,L);L/=sqrt(d2);sheen+=uPc[i]/(d2+.1)*pow(1.-nv,2.5)*(.35+.65*max(dot(N,L),0.));if(pr>0.)em+=uPc[i]/(d2+.2)*pr*.55*pow(max(dot(L,V),0.),9.)*nv;}
    vec3 c=al*dif+spe*mix(.10,.5,pr)+sheen*.030+soft(N)*pow(1.-nv,3.)*.020;if(in_)c*=.45;em+=vec3(3.2,.10,.15)*bx*uGlow;gl_FragColor=vec4(veil(c+em,vW),R);}`,u,{side:THREE.DoubleSide}));M.u=u;M.frustumCulled=false;return M};
