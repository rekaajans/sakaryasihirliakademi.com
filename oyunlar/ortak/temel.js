/* ===== ORTAK YARDIMCILAR: rastgelelik, renkler, seçenek kurma ===== */
const R=n=>Math.floor(Math.random()*n),one=a=>a[R(a.length)],shuf=a=>{a=[...a];for(let i=a.length;i>1;){const j=R(i--);[a[i],a[j]]=[a[j],a[i]]}return a};
const COL=['kirmizi','mavi','sari','yesil','mor'],HEX={kirmizi:'#e8483f',mavi:'#2f7de1',sari:'#f7b916',yesil:'#2fa866',mor:'#8a56c9'};
const SHP=['kup','kure','koni','silindir','halka','yildiz'];
const T=(s,c,n=1,r=0,z=1,f=0)=>({s,c,n,r,z,f}),K=t=>JSON.stringify(t);
function mk(ans,cands){const seen=new Set([K(ans)]),out=[];for(const c of cands){const k=K(c);if(!seen.has(k)){seen.add(k);out.push(c)}if(out.length===3)break}
 if(out.length<3)return null;const o=shuf([ans,...out]);return{options:o,answer:o.findIndex(x=>K(x)===K(ans))}}
const retry=f=>(d,g)=>{for(let i=0;i<500;i++){const q=f(d,g);if(q)return q}throw Error('soru üretilemedi')};
function nums(a){return mk(a,shuf([a-1,a+1,a+2,a-2,a+3]).filter(x=>x>0))}
const DIR=(v=>{const l=Math.hypot(...v);return v.map(x=>x/l)})([1,.95,1.12]);
/* aynı soru peş peşe gelmesin: listeden son kullanılmayanı seçer */
const _kul=new Map(),taze=(l,ad)=>{let k=_kul.get(ad);if(!k)_kul.set(ad,k=[]);const b=l.filter(x=>!k.includes(x)),x=one(b.length?b:l);k.push(x);while(k.length>Math.floor(l.length*.7))k.shift();return x};
