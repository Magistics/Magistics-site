// The address, the way people type it. A name they can expect to work opens the right page. A name that is almost right opens the page for wrong links, and that page asks if they meant the right one.
export const CALLED={home:'',index:'',start:'',magistics:'',
  events:'events',event:'events',hackinverse:'events',hackathon:'events',hackathons:'events',workshop:'events',workshops:'events',
  community:'community',communities:'community',join:'community',members:'community',whatsapp:'community',discord:'community',
  spotlight:'spotlight',works:'spotlight',showcase:'spotlight',
  partners:'partners',partner:'partners',partnership:'partners',partnerships:'partners',sponsors:'partners',sponsor:'partners',sponsorship:'partners',
  about:'about',aboutus:'about',team:'about',founder:'about',story:'about',ourstory:'about',
  conduct:'conduct',codeofconduct:'conduct',coc:'conduct',rules:'conduct',privacy:'privacy',privacypolicy:'privacy'};
// who types one of these wants to reach someone. That is a mail, not a page
const WRITE=['contact','contactus','contacts','mail','email','support','help','enquiry','enquiries'];
// the names a wrong name is compared with
const CLOSE=['events','hackinverse','hackathons','workshops','community','spotlight','partners','sponsors','sponsorship','about','conduct','codeofconduct','privacy'];
// how many letters are wrong, missing, too many or in the wrong order
const off=(a,b)=>{const d=Array.from({length:a.length+1},(_,i)=>[i]);for(let j=1;j<=b.length;j++)d[0][j]=j;for(let i=1;i<=a.length;i++)for(let j=1;j<=b.length;j++){d[i][j]=Math.min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+(a[i-1]===b[j-1]?0:1));if(i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])d[i][j]=Math.min(d[i][j],d[i-2][j-2]+1)}return d[a.length][b.length]};
// nothing: null. A name we know: {page}. Any other name: {lost:true}, with the page it is closest to, if there is one
export const meant=hash=>{let h=hash;try{h=decodeURIComponent(h)}catch(e){}
  if(/[=&:]/.test(h))return null; // not a name: something another app hung on the address
  const n=h.toLowerCase().replace(/\.(html?|php|aspx?)$/,'').replace(/[^a-z]/g,'');if(n.length<2)return null;if(Object.prototype.hasOwnProperty.call(CALLED,n))return{page:CALLED[n]};if(WRITE.includes(n))return{lost:true,page:null,write:true};
  let best=null,least=99;for(const k of CLOSE){const d=n.includes(k)?.5:off(n,k);if(d<least&&d<=Math.floor(k.length/3)){least=d;best=CALLED[k]}}return{lost:true,page:best}};
