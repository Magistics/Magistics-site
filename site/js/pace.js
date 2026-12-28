// How fast the scroll moves through a story. While words are there the story goes slowly, so they stay for a whole swipe. Between two texts it goes faster, so nobody swipes through long stretches without a word.
// The scenes don't know about it: they still get a place in the story from 0 to 1. Only the way from scroll to story bends here. All lengths are in screens.
const READ=.86,FIRST=.6,LATE=.34,EARLY=.24,SPEED=1.6,MIN=.42,MAX=.96; // READ: how long words stay. LATE, EARLY: how much of a gap the words before and after it take. MIN, MAX: how long the rest of a gap may last
// W: [[from, there, going, gone, hold?], ...] as parts of the story, in order. L: length of the story as it was made. hold: this one needs so many screens
export const pace=(W,L)=>{const K=W.map(([,b,c,,hold])=>({b:Math.max(0,b*L),c:Math.min(L,c*L),hold,first:b<=0,last:c>=1})),S=[0],U=[0],add=(s,u)=>{if(s>S.at(-1)+1e-6){S.push(s);U.push(U.at(-1)+u)}};
  for(let i=0;i<K.length-1;i++){const a=K[i],b=K[i+1],g=b.b-a.c;a.to=a.c+(a.hold?0:g*LATE);b.from=b.b-(b.hold?0:g*EARLY)}
  const out=W.map(w=>w.slice(0,4));
  K.forEach((k,i)=>{const s=k.from??k.b,e=k.to??k.c;if(!i&&s>0)add(s,s/SPEED);add(e,Math.max(k.hold||(k.first?FIRST:READ),(e-s)/1.45));out[i][1]=k.first?W[i][1]:s/L;out[i][2]=k.last?W[i][2]:e/L;
    const n=K[i+1];if(n){const r=n.from-e;add(n.from,Math.min(MAX,Math.max(MIN,r/SPEED)));out[i][3]=(e+r*.36)/L;out[i+1][0]=(n.from-r*.36)/L}else if(e<L)add(L,(L-e)/SPEED)});
  const N=U.at(-1),way=(A,B,v)=>{let i=1;while(i<A.length-1&&A[i]<v)i++;return B[i-1]+(B[i]-B[i-1])*Math.min(1,Math.max(0,(v-A[i-1])/(A[i]-A[i-1])))};
  return{n:N,w:out,to:t=>way(U,S,t*N)/L,from:p=>way(S,U,p*L)/N}}; // to: from scroll to story, from: the way back
