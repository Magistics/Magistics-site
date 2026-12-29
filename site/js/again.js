// A weak network drops a request now and then. Everything the page loads is asked for again before anything gives up: after half a second, two seconds, five seconds.
const GAP=[500,2000,5000],nap=ms=>new Promise(r=>setTimeout(r,ms));
export const again=async(f,n=GAP.length)=>{for(let k=0;;k++)try{return await f(k)}catch(e){if(k>=n)throw e;await nap(GAP[k])}};
export const json=u=>again(async()=>{const r=await fetch(u);if(!r.ok)throw new Error(r.status+' '+u);return r.json()});
// a picture for the 3D. decode() sometimes says no to a picture that is fine, so only its size counts
export const image=(u,far)=>again(()=>new Promise((ok,no)=>{const i=new Image();if(far)i.crossOrigin='anonymous';i.onload=()=>(i.decode?i.decode().catch(()=>{}):Promise.resolve()).then(()=>i.naturalWidth?ok(i):no(new Error('empty '+u)));i.onerror=()=>no(new Error('no picture '+u));i.src=u}));
