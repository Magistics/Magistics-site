// The camera's glass: main picture, mirror for the water, depth blur, glow, light shafts, grading and grain. The alpha of the main picture holds the distance in metres.
import {THREE,V2} from './util.js';
const HF={type:THREE.HalfFloatType,format:THREE.RGBAFormat,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthBuffer:false,generateMipmaps:false};
const VS=`varying vec2 vUv;void main(){vUv=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}`,OK=`vec4 ok(vec4 a){float s=a.r+a.g+a.b;return s>=0.&&s<6e3?vec4(min(a.rgb,vec3(24.)),a.a):vec4(0.,0.,0.,1.);}`;
const M=(fs,uniforms)=>new THREE.ShaderMaterial({vertexShader:VS,fragmentShader:'varying vec2 vUv;'+fs,uniforms,depthTest:false,depthWrite:false}),T=v=>({value:v});
export class Glass{
  constructor(r,noise){this.r=r;this.scene=new THREE.Scene();this.cam=new THREE.Camera();this.quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2));this.quad.frustumCulled=false;this.scene.add(this.quad);const RT=(o={})=>new THREE.WebGLRenderTarget(4,4,{...HF,...o});
    this.main=RT({depthBuffer:true,samples:4});this.mir=RT({depthBuffer:true,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter});this.b=[0,1,2,3,4].map(()=>RT());this.u=[0,1,2,3].map(()=>RT());this.ray=RT();this.near=RT();this.blur=RT();
    // light that is bright enough to glow; in alpha whether it is sky, because only sky throws shafts
    this.mPick=M(`uniform sampler2D t;uniform vec2 px;${OK}vec4 g(vec2 o){vec4 a=ok(texture2D(t,vUv+px*o));a.a=smoothstep(1500.,3000.,a.a);return a;}
      void main(){vec4 m=(g(vec2(-1.,-1.))+g(vec2(1.,-1.))+g(vec2(-1.,1.))+g(vec2(1.,1.)))*.25;float l=max(m.r,max(m.g,m.b));m.rgb*=smoothstep(.55,2.2,l);gl_FragColor=m;}`,{t:T(null),px:T(V2())});
    this.mDown=M(`uniform sampler2D t;uniform vec2 px;void main(){vec4 s=texture2D(t,vUv)*.25;s+=(texture2D(t,vUv+px*vec2(-1.5,-1.5))+texture2D(t,vUv+px*vec2(1.5,-1.5))+texture2D(t,vUv+px*vec2(-1.5,1.5))+texture2D(t,vUv+px*vec2(1.5,1.5)))*.1875;gl_FragColor=s;}`,{t:T(null),px:T(V2())});
    this.mUp=M(`uniform sampler2D t,t2;uniform vec2 px;uniform float k;void main(){vec3 s=texture2D(t,vUv).rgb*.25;for(int i=0;i<4;i++){vec2 d=i==0?vec2(1.,0.):i==1?vec2(-1.,0.):i==2?vec2(0.,1.):vec2(0.,-1.);s+=texture2D(t,vUv+d*px*1.3).rgb*.125+texture2D(t,vUv+(d+d.yx)*px*.9).rgb*.0625;}gl_FragColor=vec4(texture2D(t2,vUv).rgb+s*k,1.);}`,{t:T(null),t2:T(null),px:T(V2()),k:T(1)});
    this.mRay=M(`uniform sampler2D t,n;uniform vec2 uL;uniform float uT;void main(){vec2 d=uL-vUv;float j=texture2D(n,vUv*vec2(7.3,11.1)+uT).b;vec3 s=vec3(0.);float w=1.,tw=0.;for(int i=0;i<32;i++){float f=(float(i)+j)/32.*.94;vec4 c=texture2D(t,vUv+d*f);s+=c.rgb*c.a*w;tw+=w;w*=.968;}gl_FragColor=vec4(s/tw,1.);}`,{t:T(null),n:T(noise),uL:T(V2(.5,.5)),uT:T(0)});
    // depth blur. First half size, with the size of the blur (in half size pixels) in alpha
    const COC=`uniform vec3 uDof;float coc(float d){return clamp((1./uDof.x-1./max(d,.01))*uDof.y,-uDof.z,uDof.z);}`;
    this.mNear=M(`uniform sampler2D t;uniform vec2 px;${OK}${COC}void main(){vec3 s=vec3(0.);float w=0.,c0=0.;for(int i=0;i<4;i++){vec2 o=vec2(i<2?-.5:.5,(i==0||i==2)?-.5:.5);vec4 a=ok(texture2D(t,vUv+o*px));float c=coc(a.a),k=1./(1.+max(a.r,max(a.g,a.b))*.25);s+=a.rgb*k;w+=k;c0+=c*.25;}gl_FragColor=vec4(s/w,c0);}`,{t:T(null),px:T(V2()),uDof:T(new THREE.Vector3(10,0,0))});
    // then the blur itself: a disc of 37 taps, the part behind the focus and the part in front of it kept apart, so nothing sharp bleeds and nothing soft gets a hard edge
    this.mBlur=M(`uniform sampler2D t;uniform vec2 px;uniform vec3 uDof;void main(){vec4 c=texture2D(t,vUv);float R=uDof.z;vec4 b=vec4(c.rgb,1.)*step(0.,c.a),f=vec4(c.rgb,1.)*step(.4,-c.a);for(int i=1;i<37;i++){float r=sqrt(float(i)/36.)*R,a=float(i)*2.39996;vec4 q=texture2D(t,vUv+vec2(cos(a),sin(a))*r*px);float kb=clamp((max(min(c.a,q.a),0.)-r+1.5)/1.5,0.,1.),kf=clamp((-q.a-r+1.5)/1.5,0.,1.)*step(.4,-q.a);b+=vec4(q.rgb,1.)*kb;f+=vec4(q.rgb,1.)*kf;}
      b.rgb/=max(b.a,1e-3);f.rgb/=max(f.a,1e-3);float al=clamp(f.a*3.1416/37.,0.,1.);gl_FragColor=vec4(mix(b.a>0.?b.rgb:c.rgb,f.rgb,al),al);}`,{t:T(null),px:T(V2()),uDof:T(new THREE.Vector3(10,0,0))});
    this.mSoft=M(`uniform sampler2D t;uniform vec2 px;void main(){vec4 s=texture2D(t,vUv)*4.;for(int i=0;i<4;i++){vec2 d=i==0?vec2(1.,0.):i==1?vec2(-1.,0.):i==2?vec2(0.,1.):vec2(0.,-1.);s+=texture2D(t,vUv+d*px*1.6)*2.+texture2D(t,vUv+(d+d.yx*vec2(-1.,1.))*px*1.3);}gl_FragColor=s/16.;}`,{t:T(null),px:T(V2())});
    this.mOut=M(`uniform sampler2D t,tb,tr,td,n;uniform vec2 px;uniform float uT,uBloom,uRay,uExp,uFade,uAsp,uGrain,uCon,uVig,uOn;uniform vec3 uShadow,uHigh,uTint;${COC}
      vec3 tone(vec3 x){x*=uExp;vec3 y=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);float l=max(x.r,max(x.g,x.b));return mix(clamp(y,0.,1.),vec3(1.),smoothstep(3.,14.,l)*.7);}
      vec3 srgb(vec3 c){return mix(c*12.92,1.055*pow(max(c,0.),vec3(1./2.4))-.055,step(.0031308,c));}
      void main(){vec4 a=texture2D(t,vUv);if(!(a.r+a.g+a.b>=0.&&a.r+a.g+a.b<6e3))a=vec4(0.,0.,0.,1.);vec3 c=a.rgb;if(uOn>.5){vec4 b=texture2D(td,vUv);float w=smoothstep(.6,1.8,coc(a.a));c=mix(c,b.rgb,w+b.a-w*b.a);}
        c+=texture2D(tb,vUv).rgb*uBloom*uTint+texture2D(tr,vUv).rgb*uRay;vec2 q=(vUv-.5)*vec2(min(uAsp,1.),1.);c*=1.-smoothstep(.2,.95,length(q)*1.2)*uVig;c=srgb(tone(c));
        float l=dot(c,vec3(.3,.55,.15));c=mix(c*uShadow,c*uHigh,smoothstep(0.,.7,l));c=mix(c,c*c*(3.-2.*c),uCon);
        c+=(texture2D(n,vUv*vec2(uAsp,1.)*3.1+fract(uT*vec2(7.13,3.71))).b-.5)*uGrain*(1.-.4*l);gl_FragColor=vec4(c*uFade,1.);}`,
      {t:T(null),tb:T(null),tr:T(null),td:T(null),n:T(noise),px:T(V2()),uT:T(0),uBloom:T(.5),uRay:T(0),uExp:T(1),uFade:T(1),uAsp:T(1),uGrain:T(.04),uCon:T(.12),uVig:T(.45),uOn:T(0),uDof:T(new THREE.Vector3(10,0,0)),uShadow:T(new THREE.Vector3(1,1,1)),uHigh:T(new THREE.Vector3(1,1,1)),uTint:T(new THREE.Vector3(1,.93,.91))});
    this.g=this.mOut.uniforms;this.dof=[10,0]} // focus in metres, strength (0 is off)
  size(w,h){this.w=w;this.h=h;const S=(t,k)=>t.setSize(Math.max(2,Math.round(w*k)),Math.max(2,Math.round(h*k)));S(this.main,1);S(this.mir,.5);S(this.near,.5);S(this.blur,.5);this.b.forEach((t,i)=>S(t,.25/2**i));this.u.forEach((t,i)=>S(t,.25/2**i));S(this.ray,.25);this.g.uAsp.value=w/h}
  pass(m,to){this.quad.material=m;this.r.setRenderTarget(to);this.r.render(this.scene,this.cam)}
  finish(light,time){const p=(m,s)=>m.uniforms.px.value.set(1/s.width,1/s.height),n=this.b.length;
    const[f,k]=this.dof,on=k>.002;this.g.uOn.value=on?1:0;if(on){const R=Math.min(13,this.h/62),v=[f,k*this.h*.5,R];for(const m of[this.mNear,this.mBlur,this.mOut])m.uniforms.uDof.value.set(...v);this.mNear.uniforms.t.value=this.main.texture;p(this.mNear,this.main);this.pass(this.mNear,this.near);this.mBlur.uniforms.t.value=this.near.texture;p(this.mBlur,this.near);this.pass(this.mBlur,this.blur);this.mSoft.uniforms.t.value=this.blur.texture;p(this.mSoft,this.blur);this.pass(this.mSoft,this.near);this.g.td.value=this.near.texture}
    this.mPick.uniforms.t.value=this.main.texture;p(this.mPick,this.main);this.pass(this.mPick,this.b[0]);
    if(this.g.uRay.value>.001&&!this.over){const u=this.mRay.uniforms;u.t.value=this.b[0].texture;u.uL.value.copy(light);u.uT.value=time%1;this.pass(this.mRay,this.ray)}
    for(let i=1;i<n;i++){this.mDown.uniforms.t.value=this.b[i-1].texture;p(this.mDown,this.b[i-1]);this.pass(this.mDown,this.b[i])}
    let last=this.b[n-1];for(let i=n-2;i>=0;i--){const u=this.mUp.uniforms;u.t.value=last.texture;u.t2.value=this.b[i].texture;p(this.mUp,last);this.pass(this.mUp,this.u[i]);last=this.u[i]}
    const o=this.g;p(this.mOut,this.main);o.t.value=this.main.texture;o.tb.value=last.texture;o.tr.value=this.over?this.over(this):this.ray.texture;o.uT.value=time;this.pass(this.mOut,null)}
}
