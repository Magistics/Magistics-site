// Small helpers shared by every file.
import * as THREE from './three/three.module.min.js'; // Three.js 0.180.0, our own copy, so a visit asks no other company for anything
export {THREE};
export const V3=(x,y,z)=>new THREE.Vector3(x,y,z),V2=(x,y)=>new THREE.Vector2(x,y);
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t,seg=(a,b,x)=>clamp((x-a)/(b-a)),ss=(a,b,x)=>{x=seg(a,b,x);return x*x*(3-2*x)};
export const io=(x,p=3)=>x<.5?.5*(2*x)**p:1-.5*(2-2*x)**p,out=(x,p=3)=>1-(1-x)**p;
export const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
// A track is a table of [time,value]. The value glides through the rows; two equal rows mean "stay here".
const slopes=new WeakMap();
export const path=(k,t)=>{const n=k.length;if(t<=k[0][0])return k[0][1];if(t>=k[n-1][0])return k[n-1][1];let m=slopes.get(k);if(!m){const d=[],h=[];for(let i=0;i<n-1;i++){h[i]=k[i+1][0]-k[i][0];d[i]=(k[i+1][1]-k[i][1])/h[i]}m=[0];for(let i=1;i<n-1;i++){const a=d[i-1],b=d[i];if(a*b<=0)m[i]=0;else{const w1=2*h[i]+h[i-1],w2=h[i]+2*h[i-1];m[i]=(w1+w2)/(w1/a+w2/b)}}m[n-1]=0;slopes.set(k,m)}
  let i=1;while(t>k[i][0])i++;const h=k[i][0]-k[i-1][0],u=(t-k[i-1][0])/h,u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*k[i-1][1]+(u3-2*u2+u)*h*m[i-1]+(3*u2-2*u3)*k[i][1]+(u3-u2)*h*m[i]};
// The mark, four pieces. Units of the logo file, then metres: 63.6 m wide, 36.6 m tall, standing on the floor.
export const MX=u=>(u-533)*.1,MY=v=>(668-v)*.1;
export const PIECES={
  events:[[635,302],[635,465],[509,573],[509,505],[323,668],[215,668]],
  community:[[666,302],[823,302],[666,438]],
  partners:[[851,317],[851,668],[733,668],[733,516],[666,573],[666,477]],
  about:[[635,505],[635,668],[449,668]]};
export const metres=p=>p.map(([u,v])=>[MX(u),MY(v)]);
export const SLOPE=Math.atan2(366,420); // the angle of the mark, about 41 degrees
