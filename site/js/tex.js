// Every surface of the site is worked out here, once, on the graphics chip. Nothing is downloaded and nothing is a photo.
import {THREE} from './util.js';
const HEAD=/* glsl */`precision highp float;precision highp int;varying vec2 vUv;
uvec3 pcg(uvec3 v){v=v*1664525u+1013904223u;v.x+=v.y*v.z;v.y+=v.z*v.x;v.z+=v.x*v.y;v^=v>>16u;v.x+=v.y*v.z;v.y+=v.z*v.x;v.z+=v.x*v.y;return v;}
vec3 h3(ivec2 c,int s){return vec3(pcg(uvec3(c,s)))/4294967295.;}
ivec2 wrap(ivec2 c,int n){return(c%n+n)%n;}
float vn(vec2 p,int n,int s){vec2 q=p*float(n);ivec2 b=ivec2(floor(q));vec2 f=q-vec2(b);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h3(wrap(b,n),s).x,h3(wrap(b+ivec2(1,0),n),s).x,f.x),mix(h3(wrap(b+ivec2(0,1),n),s).x,h3(wrap(b+ivec2(1,1),n),s).x,f.x),f.y);}
float fbm(vec2 p,int n,int s,int o){float a=.5,t=0.,w=0.;for(int i=0;i<o;i++){t+=a*vn(p,n,s+i);w+=a;a*=.5;n*=2;}return t/w;}
// nearest two cells: distance, distance, and the way to the middle of the nearest one
vec4 vor(vec2 p,int n,int s,out ivec2 id){vec2 q=p*float(n);ivec2 b=ivec2(floor(q));vec2 f=q-vec2(b),r=vec2(0.);float d1=9.,d2=9.;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){ivec2 w=wrap(b+ivec2(i,j),n);vec2 o=vec2(i,j)+h3(w,s).xy-f;float d=dot(o,o);if(d<d1){d2=d1;d1=d;id=w;r=o;}else if(d<d2)d2=d;}return vec4(sqrt(d1),sqrt(d2),r);}
`;
// Polished granite. R how light the crystal is, G how rough, B 1 of 255 directions for the few crystals that flash, A slow clouds
const GRANITE=HEAD+/* glsl */`void main(){vec2 p=vUv,w=p+(vec2(fbm(p,40,5,3),fbm(p,40,9,3))-.5)*.016;ivec2 a,b,c;vec4 A=vor(w,46,1,a),B=vor(w,118,2,b),C=vor(p,300,3,c);vec3 ha=h3(a,4),hb=h3(b,6),hc=h3(c,7);
  float t=.008+.034*hb.x*hb.x,edge=smoothstep(.02,.16,B.y-B.x);
  float big=step(.80,ha.x)*smoothstep(.04,.14,A.y-A.x)*smoothstep(.30,.62,ha.y+.5*vn(p,150,30));t=mix(t,.05+.13*ha.z*ha.z+.05*hb.y,big*.85);
  t=mix(t,.16+.34*hc.y,step(.955,hc.x)*smoothstep(.55,.15,C.x));t=mix(t,.006,step(.70,hb.z)*(1.-big));t*=.62+.38*edge;
  float r=.10+.16*hb.y*(1.-big)+.10*(1.-edge)+.08*big;
  gl_FragColor=vec4(pow(t,1./2.2),r,step(.90,hb.x)*step(B.x,.42)*(.02+.98*hb.z),fbm(p,5,40,5));}`;
// Split rock, 8 by 8 metres. First its height, with the half round marks of the drill
const HEIGHT=HEAD+/* glsl */`void main(){vec2 p=vUv,w=p+(vec2(fbm(p,7,11,4),fbm(p,7,17,4))-.5)*.13;float h=0.,lo=0.,a=.52;int n=4;
  for(int o=0;o<4;o++){ivec2 id;vec4 v=vor(w,n,20+o,id);vec3 r=h3(id,40+o);h+=a*((r.z-.5)*.8+dot(v.zw,(r.xy-.5)*1.9));if(o==0)lo=h;a*=.5;n=n*2+1;}
  h+=.09*(fbm(p,60,60,4)-.5);
#ifndef CRAG
  float x=p.x*7.,k=floor(x);vec3 r=h3(ivec2(int(k)%7,3),70);float c=(k+.5+(r.x-.5)*.4)/7.,d=abs(p.x-c+.002*(vn(p,9,77)-.5))*8./.12,on=smoothstep(.34,.44,vn(vec2(r.y,p.y),5,80)+.25*(r.z-.4));
  float g=sqrt(max(1.-d*d,0.)),base=lo*.55+.05;h=mix(h,min(h,base-.42*g+.012*sin(p.y*402.)),on*step(d,1.)*.96);
  h=mix(h,base+(h-base)*.45,on*smoothstep(2.6,1.,d)*step(1.,d));
#endif
  gl_FragColor=vec4(h,0.,0.,1.);}`;
// then its slope, how deep each spot lies, and its colour
const RAW=HEAD+/* glsl */`uniform sampler2D t;uniform float uK;void main(){vec2 e=vec2(1./1024.,0.);float h=texture2D(t,vUv).r;vec2 g=vec2(texture2D(t,vUv+e).r-texture2D(t,vUv-e).r,texture2D(t,vUv+e.yx).r-texture2D(t,vUv-e.yx).r)*uK;
  vec3 n=normalize(vec3(-g,1.));float ao=clamp(.62+(h-textureLod(t,vUv,4.5).r)*1.5+(h-textureLod(t,vUv,6.5).r)*.9,0.,1.);ivec2 id;vec4 v=vor(vUv,260,90,id);vec3 r=h3(id,91);
  gl_FragColor=vec4(n.xy*.5+.5,clamp(h+.5,0.,1.),ao*(.72+.28*r.x));}`;
// Small wind waves: 72 of them, every one fits the square, so the pattern never shows a seam. RG slope, B height
const WAVES=HEAD+/* glsl */`void main(){vec2 s=vec2(0.);float h=0.;for(int i=0;i<72;i++){vec3 r=h3(ivec2(i,1),5),q=h3(ivec2(i,2),9);float k=3.+34.*pow(float(i)/71.,1.5),a=(r.x-.5)*2.5+.45;vec2 d=floor(vec2(cos(a),sin(a))*k+.5);float l=max(length(d),1.),A=pow(l,-1.45)*(.5+r.y),f=6.2831853*(dot(d,vUv)+q.x);h+=A*sin(f);s+=d*A*cos(f);}
  gl_FragColor=vec4(clamp(s*.085+.5,0.,1.),clamp(h*.5+.5,0.,1.),1.);}`;
const maker=r=>{const sc=new THREE.Scene(),cam=new THREE.Camera(),q=new THREE.Mesh(new THREE.PlaneGeometry(2,2));q.frustumCulled=false;sc.add(q);
  const make=(n,fs,u={},half)=>{const t=new THREE.WebGLRenderTarget(n,n,{type:half?THREE.HalfFloatType:THREE.UnsignedByteType,format:THREE.RGBAFormat,depthBuffer:false,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter,magFilter:THREE.LinearFilter,wrapS:THREE.RepeatWrapping,wrapT:THREE.RepeatWrapping,anisotropy:half?1:8});
    q.material=new THREE.ShaderMaterial({vertexShader:'varying vec2 vUv;void main(){vUv=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:fs,uniforms:u,depthTest:false,depthWrite:false});r.setRenderTarget(t);r.render(sc,cam);r.setRenderTarget(null);q.material.dispose();return t};return make};
export const textures=r=>{const make=maker(r);
  const granite=make(1024,GRANITE),h=make(1024,HEIGHT,{},1),raw=make(1024,RAW,{t:{value:h.texture},uK:{value:.42/(8/1024*2)}}),waves=make(512,WAVES);h.dispose();return{granite:granite.texture,raw:raw.texture,waves:waves.texture}};
// the same rock without the marks of a drill: nobody has worked on it yet. Only the About page asks for it
export const crag=r=>{const make=maker(r),h=make(1024,'#define CRAG\n'+HEIGHT,{},1),t=make(1024,RAW,{t:{value:h.texture},uK:{value:.50/(8/1024*2)}});h.dispose();return t.texture};
