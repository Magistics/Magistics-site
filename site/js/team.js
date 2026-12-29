// About: the people who run Magistics with him. The list itself stands in index.html (#crew), one line for each person. Someone new: one more line and three pictures, the film gets longer by itself.
// Times are screens of scroll. A: the first face comes. P: how long each one has the stone. E: the last one goes. N: the whole film
const A=26.1,P=.42;
// what stands under a face in the film and in the short version: the role from the page as one sentence. "Leads Tech" = Atrika leads tech. "Tech" = Rahul works on tech.
export const says=e=>{const a=e.querySelector('b').textContent.trim().split(/\s+/)[0],r=e.querySelector('i').textContent.trim();return a+(e.dataset.me!==undefined?' founded Magistics.':/^Leads /.test(r)?' leads '+r.slice(6).toLowerCase()+'.':' works on '+r.toLowerCase()+'.')};
export const crew=(()=>{const L=[...document.querySelectorAll('#crew li:not([data-me])')].map(e=>{const w=e.querySelector('b').textContent.trim().split(/\s+/);return{e,k:e.dataset.k,fig:e.dataset.fig,name:w.join(' '),a:w[0],b:w.slice(1).join(' '),does:says(e)}}),E=A+L.length*P,N=E+3.5;
  // at: a time as it is written in the page, from 0 to 1. One that starts with + counts from the moment the last one goes
  return{L,A,P,E,N,mid:i=>(A+(i+.5)*P)/N,at:t=>((t.trim()[0]=='+'?E:0)+ +t)/N}})();
