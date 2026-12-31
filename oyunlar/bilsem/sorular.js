/* ===== SORU ÜRETİCİLERİ — çizimden bağımsız, saf mantık. d: zorluk 1..9 ===== */
const R=n=>Math.floor(Math.random()*n),one=a=>a[R(a.length)],shuf=a=>{a=[...a];for(let i=a.length;i>1;){const j=R(i--);[a[i],a[j]]=[a[j],a[i]]}return a};
const COL=['kirmizi','mavi','sari','yesil','mor'],HEX={kirmizi:'#e8483f',mavi:'#2f7de1',sari:'#f7b916',yesil:'#2fa866',mor:'#8a56c9'};
const SHP=['kup','kure','koni','silindir','halka','yildiz'];
const T=(s,c,n=1,r=0,z=1,f=0)=>({s,c,n,r,z,f}),K=t=>JSON.stringify(t);
function mk(ans,cands){const seen=new Set([K(ans)]),out=[];for(const c of cands){const k=K(c);if(!seen.has(k)){seen.add(k);out.push(c)}if(out.length===3)break}
 if(out.length<3)return null;const o=shuf([ans,...out]);return{options:o,answer:o.findIndex(x=>K(x)===K(ans))}}
const retry=f=>(d)=>{for(let i=0;i<500;i++){const q=f(d);if(q)return q}throw Error('soru üretilemedi')};
function nums(a){return mk(a,shuf([a-1,a+1,a+2,a-2,a+3]).filter(x=>x>0))}
const DIR=(v=>{const l=Math.hypot(...v);return v.map(x=>x/l)})([1,.95,1.12]);
// bir küpün kameradan görünüp görünmediği: üç yüzünden örnek noktalar kameraya doğru izlenir
function seen(cubes){const S=new Set(cubes.map(c=>c.join()));return cubes.every(([x,y,z])=>{let v=0;
 for(const a of[-.3,.3])for(const b of[-.3,.3])for(const p of[[.51,a,b],[a,.51,b],[a,b,.51]]){let hit=0;for(let t=.02;t<9&&!hit;t+=.06)hit=S.has([x+p[0]+DIR[0]*t,y+p[1]+DIR[1]*t,z+p[2]+DIR[2]*t].map(k=>Math.round(k)||0).join());if(!hit)v++}
 return v>=3})}
const norm=c=>{const m=[0,1,2].map(i=>Math.min(...c.map(p=>p[i])));return c.map(p=>p.map((v,i)=>v-m[i])).sort((a,b)=>a[0]-b[0]||a[1]-b[1]||a[2]-b[2])};
const rx=c=>c.map(([x,y,z])=>[x,-z,y]),ry=c=>c.map(([x,y,z])=>[z,y,-x]),rz=c=>c.map(([x,y,z])=>[-y,x,z]);
function rots(c,flat){const m=new Map(),q=[c];while(q.length){const a=norm(q.pop()),k=K(a);if(m.has(k))continue;m.set(k,a);q.push(rz(a));if(!flat)q.push(rx(a),ry(a))}return[...m.values()]}
const canon=(c,f)=>rots(c,f).map(K).sort()[0];
function poly(n,flat){const c=[[0,0,0]];while(c.length<n){const p=one(c),d=one(flat?[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0]]:[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]]),q=p.map((v,i)=>v+d[i]);if(!c.some(k=>K(k)===K(q)))c.push(q)}return norm(c)}
const cubesOf=h=>{const c=[];h.forEach((r,x)=>r.forEach((n,z)=>{for(let y=0;y<n;y++)c.push([x,y,z])}));return c};

const GEN={
oruntu:retry(d=>{let s,L,miss,why;const sh=shuf(SHP),co=shuf(COL);
 if(d<=2){const p=one(d<2?[[0,1],[0,1,2]]:[[0,0,1],[0,1,2],[0,1,1]]);L=p.length*2+1+R(p.length-1);s=i=>T(sh[p[i%p.length]],co[p[i%p.length]]);why='Aynı sıra baştan tekrar ediyor.'}
 else if(d<=4){L=7;s=i=>T(sh[i%2],co[i%3]);why='Şekiller ikişerli, renkler üçerli tekrar ediyor.'}
 else if(d<=6){L=5;const up=R(2);s=i=>T(sh[0],co[i%2],up?1+i:6-i);why=(up?'Sayı her adımda bir artıyor':'Sayı her adımda bir azalıyor')+', renk sırayla değişiyor.'}
 else{L=7;const k=one([1,3]),b=R(4);s=i=>T('ok',co[i%3],d>8?1+i%2:1,(b+k*i)%4);why='Ok her adımda '+(k===1?'sağa':'sola')+' doğru çeyrek tur dönüyor, renkler üçerli tekrar ediyor'+(d>8?', sayı da bir-iki diye gidiyor.':'.')}
 miss=d>=8?2+R(5):L-1;const seq=[...Array(L)].map((_,i)=>s(i)),a=seq[miss];
 const v=[...seq.filter(t=>K(t)!==K(a)),...seq.map(t=>({...a,c:t.c})),...seq.map(t=>({...a,s:t.s})),...(d>4&&d<7?[1,-1,2].map(e=>({...a,n:a.n+e})).filter(t=>t.n>0&&t.n<7):[]),...(d>6?[1,2,3].map(e=>({...a,r:(a.r+e)%4})):[])];
 const o=mk(a,shuf(v));return o&&{q:'Soru işaretinin yerine hangisi gelmeli?',view:{t:'seq',seq,miss},...o,why}}),

matris:retry(d=>{const n=d<=2?2:3,sh=shuf(SHP),co=shuf(COL);let f,why;
 if(d<=4){f=(r,c)=>T(sh[c],co[r]);why='Her satırda renk aynı, her sütunda şekil aynı.'}
 else if(d<=6){f=(r,c)=>T(sh[r],co[(r+c)%3],c+1);why='Satırda şekil aynı, sütunda sayı aynı. Her renk her satırda bir kez var.'}
 else if(d===7){f=(r,c)=>T(sh[(r+c)%3],co[(r+2*c)%3]);why='Her satırda ve sütunda her şekil ve her renk bir kez var.'}
 else{f=(r,c)=>T(sh[(r+c)%3],co[(r+2*c)%3],r+1);why='Her satırda her şekil ve renk bir kez var. Sayı aşağı indikçe artıyor.'}
 const g=[];for(let r=0;r<n;r++)for(let c=0;c<n;c++)g.push(f(r,c));const miss=d>=8?R(9):n*n-1,a=g[miss];
 const v=[...g.map(t=>({...a,s:t.s})),...g.map(t=>({...a,c:t.c})),...g.map(t=>({...a,n:t.n}))];if(n===2)v.push(...g,{...a,c:co[2]},{...a,s:sh[2]});
 const o=mk(a,shuf(v));return o&&{q:'Tabloda boş kalan yere hangisi gelmeli?',view:{t:'mat',g,n,miss},...o,why}}),

kup:retry(d=>{const w=d<4?2:d<8?3:4,dp=d<3?2:3,H=d<3?2:d<7?3:4,h=[];
 for(let x=0;x<w;x++){h.push([]);for(let z=0;z<dp;z++)h[x].push(Math.min(x?h[x-1][z]:H,z?h[x][z-1]:H,Math.max(0,H-R(H+1))))}
 const c=cubesOf(h),n=c.length;if(n<3+d||n>6+d*3)return null;const under=n-h.flat().filter(Boolean).length;
 return{q:'Kaç küp var? Alttaki küpleri de say.',view:{t:'cub',c,h},...nums(n),why:`Toplam ${n} küp var.`+(under?` ${under} tanesinin üstünde başka küp duruyor.`:''),ses:'Altta kalan küpleri de saymayı unutma.'}}),

dondur:retry(d=>{const flat=d<=4,n=d<=2?4:d<=6?5:6,a=poly(n,flat),me=canon(a,flat);
 if(!flat&&(new Set(a.map(p=>p[0])).size<2||new Set(a.map(p=>p[1])).size<2||new Set(a.map(p=>p[2])).size<2))return null;
 const mir=norm(a.map(([x,y,z])=>[-x,y,z])),chir=canon(mir,flat)!==me;if(d>=3&&!chir)return null;
 const vis=l=>{const x=shuf(l),k=flat?x[0]:x.find(seen);return k?[k]:[]};if(!flat&&!seen(a))return null;
 const rs=vis(rots(a,flat).filter(x=>K(x)!==K(a)));if(!rs.length)return null;
 const bad=[],used=new Set([me]);const add=s=>{const k=canon(s,flat);if(used.has(k))return;const l=vis(rots(s,flat));if(l.length){used.add(k);bad.push(one(l))}};
 if(d>=3)add(mir);for(let i=0;i<40&&bad.length<3;i++){if(d<=2)add(poly(n,true));else{const b=a.filter((_,j)=>j!==i%n),e=poly(2,flat),p=one(b),q=p.map((v,k)=>v+(e[1][k]-e[0][k])*one([1,-1]));if(!b.some(x=>K(x)===K(q)))if(conn([...b,q]))add([...b,q])}}
 const col=one(COL),o=mk(one(rs),bad);return o&&{q:'Bu şekli çevirirsek hangisi olur?',view:{t:'cub',c:a,flat,col},optT:'poly',flat,col,...o,why:d>=3?'Doğru olan, şeklin sadece dönmüş hâli. Aynadaki hâli sayılmaz.':'Doğru olan, aynı şeklin dönmüş hâli.'}}),

gorunum:retry(d=>{const n=d<=2?2:3,H=d<=3?2:3,h=[...Array(n)].map(()=>[...Array(n)].map(()=>Math.max(0,R(H+2)-1)));
 const c=cubesOf(h);if(c.length<n+1||c.length>14||!seen(c))return null;
 for(let i=0;i<n;i++)if(!h[i].some(Boolean)||!h.some(r=>r[i]))return null;
 const side=d<=3?'ust':d<=6?one(['ust','on']):one(['on','sag']),N=side==='ust'?n:3,g=[];
 for(let r=0;r<N;r++)for(let k=0;k<n;k++)g.push(side==='ust'?+(h[k][r]>0):side==='on'?+(Math.max(...h[k])>=N-r):+(Math.max(...h.map(q=>q[n-1-k]))>=N-r));
 const cand=[];const flip=[];for(let r=0;r<N;r++)for(let k=0;k<n;k++)flip.push(g[r*n+n-1-k]);cand.push(flip);
 for(let i=0;i<14;i++){const b=[...g];if(side==='ust')b[R(b.length)]^=1;else{const k=R(n);let t=0;for(let r=0;r<N;r++)t+=b[r*n+k];const u=Math.max(1,Math.min(3,t+one([1,-1])));for(let r=0;r<N;r++)b[r*n+k]=+(u>=N-r)}if(b.some(Boolean))cand.push(b)}
 const o=mk({w:n,g},cand.map(b=>({w:n,g:b})));
 return o&&{q:side==='ust'?'Tam tepeden bakınca nasıl görünür? Turuncu çizgi ön taraf.':side==='on'?'Turuncu oktan bakınca nasıl görünür?':'Mavi oktan bakınca nasıl görünür?',view:{t:'cub',c,arrow:side,n},optT:'px',edge:side==='ust',colr:side==='sag'?'#2f7de1':side==='on'?'#f07f1f':'#8a56c9',...o,why:side==='ust'?'Tepeden bakınca yükseklik görünmez, sadece dolu kareler görünür.':'O yönden bakınca her sırada en yüksek kule görünür.'}}),

ayna:retry(d=>{const n=d<=3?3:d<=7?4:5,cs=shuf([1,2,3,4,5]).slice(0,d<=2?1:d<=6?2:3),hor=d>=5&&R(2),g=[...Array(n*n)].map(()=>R(100)<46?one(cs):0);
 if(g.filter(Boolean).length<n)return null;const at=(f)=>[...Array(n*n)].map((_,i)=>{const r=i/n|0,c=i%n;return g[f(r,c)]});
 const V=at((r,c)=>r*n+n-1-c),Hh=at((r,c)=>(n-1-r)*n+c),a=hor?Hh:V;if(K(a)===K(g)||K(V)===K(Hh))return null;
 const near=()=>{const b=[...a],i=R(n*n);b[i]=b[i]?(cs.length>1&&R(2)?one(cs):0):one(cs);return b};
 const o=mk({w:n,g:a},shuf([g,hor?V:Hh]).concat([near(),near(),near(),near()]).map(b=>({w:n,g:b})));
 return o&&{q:hor?'Alttaki suya yansıması hangisi?':'Yandaki aynada nasıl görünür?',view:{t:'mir',g,w:n,hor:!!hor},optT:'px',...o,why:hor?'Suda yukarısı aşağıya geçer, sağ ve sol yerinde kalır.':'Aynada sağ ile sol yer değiştirir, yukarısı yerinde kalır.'}}),

hafiza:d=>{const w=d<=4?3:4,L=3+Math.floor((d-1)/2),seq=[];while(seq.length<L){const i=R(w*w);if(!seq.includes(i))seq.push(i)}return{q:'Yanan taşları aynı sırayla bul.',view:{t:'mem',w,seq,ms:d<4?750:d<7?620:520},why:'Taşları içinden sayarak ya da yol gibi düşünerek aklında tut.'}},

dikkat:retry(d=>{const w=d<=2?3:d<=4?4:d<=7?5:4,n=w*w,ans=R(n),c=one(COL),s=one(SHP);let base,odd;
 if(d<=2){base=()=>T(s,c);odd=T(one(SHP.filter(x=>x!==s)),c)}
 else if(d<=4){base=()=>T(s,c);odd=T(s,c,1,0,.68)}
 else if(d<=7){const r=R(4);base=()=>T('ok',c,1,r);odd=T('ok',c,1,(r+1+R(3))%4)}
 else{base=()=>T('kanca',c,1,R(4));odd=T('kanca',c,1,R(4),1,1)}
 return{q:d>=8?'Biri ters çevrilmiş, çevirince de diğerlerine benzemiyor. Hangisi?':'Farklı olan hangisi?',view:{t:'odd',w,g:[...Array(n)].map((_,i)=>i===ans?odd:base())},answer:ans,why:d<=2?'Onun şekli farklı.':d<=4?'O, diğerlerinden daha küçük.':d<=7?'Onun oku başka yöne bakıyor.':'Bu, diğerlerinin aynadaki hâli.'}}),

sifre:retry(d=>{const s=shuf(SHP),c=shuf(COL),t=i=>T(s[i],c[i]),m=d<=3?4+d:d+1,a=1+R(m),b=1+R(m),e=1+R(m);let rows,ask,v,why;
 if(a===b||b===e||a===e)return null;
 if(d<=3){rows=[[[t(0),'+',t(0)],2*a]];ask=[t(0)];v=a;why=`${a} + ${a} = ${2*a}. Şekil ${a} demek.`;if(d>1){rows.push([[t(0),'+',t(1)],a+b]);ask=[t(1)];v=b;why=`İlk şekil ${a}. ${a+b} − ${a} = ${b}.`}}
 else if(d<=6){rows=[[[t(0),'+',t(0)],2*a],[[t(0),'+',t(1)],a+b]];if(d>4){ask=[t(1),'+',t(1)];v=2*b;why=`İlk şekil ${a}, ikinci şekil ${b}. ${b} + ${b} = ${v}.`}else{ask=[t(1)];v=b;why=`İlk şekil ${a}. ${a+b} − ${a} = ${b}.`}}
 else{rows=[[[t(0),'+',t(0),'+',t(0)],3*a],[[t(1),'+',t(0)],a+b],[[t(1),'+',t(2)],b+e]];ask=[t(0),'+',t(2)];v=a+e;why=`Şekiller sırayla ${a}, ${b} ve ${e}. ${a} + ${e} = ${v}.`}
 return{q:'Her şekil gizli bir sayı. Soru işareti kaç?',view:{t:'eq',rows,ask},...nums(v),why,ses:'Önce ilk şeklin kaç olduğunu bul, sonra diğerlerine geç.'}})
};
function conn(c){const S=new Set(c.map(p=>p.join())),q=[c[0]];S.delete(c[0].join());while(q.length){const p=q.pop();for(let i=0;i<3;i++)for(const e of[1,-1]){const k=[...p];k[i]+=e;if(S.delete(k.join()))q.push(k)}}return!S.size}
window.ZEKA={GEN,canon,K,seen};
