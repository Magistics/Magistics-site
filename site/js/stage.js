// The camera, the mirror under the water, the shadows, and the order things are drawn in.
import {THREE,V2,V3} from './util.js';
import {Glass} from './glass.js';
import {U,noiseTex,shell} from './world.js';
import {textures} from './tex.js';
export class Stage{
  constructor(canvas){const r=this.r=new THREE.WebGLRenderer({canvas,antialias:false,alpha:false,depth:false,stencil:false,powerPreference:'high-performance'});r.outputColorSpace=THREE.LinearSRGBColorSpace;r.setClearColor(0,0);r.info.autoReset=false;
    U.tN.value=noiseTex();const t=textures(r);U.tG.value=t.granite;U.tR.value=t.raw;U.tW.value=t.waves;this.glass=new Glass(r,U.tN.value);this.cam=new THREE.PerspectiveCamera(50,1,.08,4000);this.vc=new THREE.PerspectiveCamera(50,1,.08,4000);this.cam.matrixAutoUpdate=true;this.air=shell();this.light=V2(.5,.5);this.res=V2(1,1);this.sway=V2(0,0);this.dx=.26;
    const sm=this.sm=new THREE.WebGLRenderTarget(1024,1024,{depthBuffer:true,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter});sm.depthTexture=new THREE.DepthTexture(1024,1024,THREE.UnsignedIntType);U.tS.value=sm.depthTexture;this.none=new THREE.DataTexture(new Uint8Array([255,255,255,255]),1,1);this.none.needsUpdate=true;this.sc=new THREE.OrthographicCamera(-1,1,1,-1,1,400);this.sc.layers.set(1);this.lc=new THREE.PerspectiveCamera(120,1,.08,60);this.lc.layers.set(2)}
  // the light that throws shadows: where it stands, and the square of ground they are worked out for
  sun(dir,mid,half,far=160){const c=this.sc;c.left=c.bottom=-half;c.right=c.top=half;c.near=1;c.far=far*2;c.position.copy(mid).addScaledVector(dir,far);c.up.set(0,1,0);c.lookAt(mid);c.updateProjectionMatrix();c.updateMatrixWorld();U.uSunD.value.copy(dir);U.uSk.value.set(1,.12,.0075,.0016);U.uSm.value.multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse)}
  // a lamp that throws shadows: which one, where it is, where it looks, how wide, how big its flame is. Letters, people and broken rock (layer 2) stand in its way
  flame(i,p,at,fov=130,big=.10){const c=this.lc;c.fov=fov;c.position.copy(p);c.up.set(0,Math.abs(at.y-p.y)>Math.hypot(at.x-p.x,at.z-p.z)*4?0:1,Math.abs(at.y-p.y)>Math.hypot(at.x-p.x,at.z-p.z)*4?1:0);c.lookAt(at);c.updateProjectionMatrix();c.updateMatrixWorld();U.uSk.value.set(2+i,Math.tan(fov*Math.PI/360),big,.08);U.uSm.value.multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse)}
  size(w,h,q){this.css=[w,h];this.q=q;this.r.setPixelRatio(1);this.r.setSize(Math.round(w*q),Math.round(h*q),false);this.res.set(w*q,h*q);this.glass.size(Math.round(w*q),Math.round(h*q));this.asp=w/h;this.short=w<h?Math.min(1,Math.max(0,(2.12-h/w)/.36)):0}
  // aim the camera. fov is the angle across the height. sway lets the picture lean a little toward the finger; free=0 keeps the camera exactly on its spot
  aim(p,t,fov,free=1,roll=0){const c=this.cam;c.position.copy(p);c.up.set(Math.sin(roll),Math.cos(roll),0);c.lookAt(t);if(free>0){const k=Math.min(p.distanceTo(t),60)*.05*free;c.translateX(this.sway.x*k);c.position.y=Math.max(.35,c.position.y+this.sway.y*k*.5);c.lookAt(t)}c.fov=fov;c.aspect=this.asp;c.updateProjectionMatrix();
    // on a wide screen the picture moves right, beside the words; on a short phone it moves out of their way
    const m=c.projectionMatrix.elements;m[8]=this.asp>1?-this.dx*Math.min(1,(this.asp-1)/.6):0;m[9]=-(this.dy||0)*this.short-(this.asp<1?this.dy0||0:this.dyw||0);c.projectionMatrixInverse.copy(c.projectionMatrix).invert();c.updateMatrixWorld();U.uPix.value=2*Math.tan(fov*Math.PI/360)/this.res.y}
  draw(set,time){const{r,cam,vc,glass}=this;glass.over=set.over||null;r.info.reset();U.uT.value=time;set.scene.add(this.air);if(set.haze)set.haze.visible=false;
    if(U.uSk.value.x>.5){U.uOnly.value=1;U.tS.value=this.none;r.setRenderTarget(this.sm);r.clear();r.render(set.scene,U.uSk.value.x>1.5?this.lc:this.sc);U.uOnly.value=0;U.tS.value=this.sm.depthTexture}
    if(set.water&&!set.water.flat){const f=set.water,d=V3();cam.getWorldDirection(d);vc.position.set(cam.position.x,-cam.position.y,cam.position.z);vc.up.set(-cam.up.x,cam.up.y,cam.up.z);vc.lookAt(vc.position.x+d.x,vc.position.y-d.y,vc.position.z+d.z);vc.projectionMatrix.copy(cam.projectionMatrix);vc.projectionMatrixInverse.copy(cam.projectionMatrixInverse);if(set.level){vc.projectionMatrix.elements[9]*=-1;vc.projectionMatrixInverse.copy(vc.projectionMatrix).invert()}/* where the picture is moved up beside the words, the mirror has to move down */vc.updateMatrixWorld();
      f.u.uMm.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(vc.projectionMatrix).multiply(vc.matrixWorldInverse);f.visible=false;const k=U.uPix.value;U.uPix.value=k*2;r.setRenderTarget(glass.mir);r.clear();r.render(set.scene,vc);U.uPix.value=k;f.visible=true}
    if(set.haze)set.haze.visible=true;r.setRenderTarget(glass.main);r.clear();r.render(set.scene,cam);glass.finish(this.light,time)}
  // where a point in the world lands on the screen, 0..1
  at(v){const p=V3().copy(v).project(this.cam);return[p.x*.5+.5,p.y*.5+.5,p.z]}
}
