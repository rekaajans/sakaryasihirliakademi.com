/* Dikkat Galaksisi soru üreticileri. d: zorluk 1..16, g: sınıf 1..8 */
const DK=(()=>{
const {yer,sekil,SEK}=GORUNUM,AD=Object.keys(SIMGE),YON=['roket','ay','uydu','kuyruklu','teleskop'],RK=['#e8483f','#2f7de1','#f7b916','#2fa866','#8a56c9','#ff7fb0'],aral=(a,b)=>a+Math.random()*(b-a);
const REN=[['Kırmızı','#ff5a4d'],['Mavi','#4a9bff'],['Sarı','#ffd21f'],['Yeşil','#3fd77f'],['Mor','#b98bff']];
const karis=(dogru,yanlis)=>{const o=shuf([dogru,...yanlis.slice(0,3)]);return{options:o,answer:o.indexOf(dogru)}};
const GEN={
fark(d){const n=6+Math.floor(d*.65),c=n<=6?3:n<=12?4:n<=15?5:6,r=Math.ceil(n/c),b=Math.min(100/c,100/r/1.55)*.92,ad=shuf([...AD,...AD]),hu=shuf([...Array(c*r).keys()]).slice(0,n);
 const l=hu.map((h,i)=>{const cx=(h%c+.5)*100/c,cy=((h/c|0)+.5)*100/r,js=(100/c-b)*.4;return{ad:ad[i],c:one(RK),x:cx-b/2+aral(-js,js),y:cy-b*1.55/2+aral(0,2),b,r:YON.includes(ad[i])?one([0,-25,20,40]):0}});
 const tur=d<=3?one(['renk','yok']):d<=7?one(['renk','yok','baska','boy']):one(['boy','don','ters','baska','renk']);let i=R(n);if(tur==='don'||tur==='ters'){const k=l.findIndex(t=>YON.includes(t.ad));if(k<0)i=R(n);else i=k}const t=l[i];
 const f={i};if(tur==='yok')f.yok=1;else if(tur==='baska')f.d={ad:one(AD.filter(x=>x!==t.ad))};else if(tur==='boy')f.d={z:d>10?.74:.62};else if(tur==='don'&&YON.includes(t.ad))f.d={r:t.r+(d>11?50:90)};else if(tur==='ters'&&YON.includes(t.ad))f.d={f:1};else f.d={c:one(RK.filter(x=>x!==t.c))};
 const w={yok:'Resimlerden birinde bu nesne yok.',baska:'Burada başka bir nesne var.',boy:'Bu nesne ikinci resimde daha küçük.',don:'Bu nesne ikinci resimde dönmüş.',ters:'Bu nesne ikinci resimde ters çevrilmiş.',renk:'Bu nesnenin rengi farklı.'};
 return{q:'İki resim arasındaki tek farkı bul ve ona dokun.',view:{t:'resim',l,f},answer:i,why:f.d?.c?w.renk:w[tur],ses:'Resimleri parça parça karşılaştır.'}},
sayi(d){let w,L,q,t,gizli=d>9;
 if(d<=2){w=3;L=d<2?6:9;t=[...Array(9)].map((_,i)=>i+1);q='Sayılara küçükten büyüğe sırayla dokun.'}
 else if(d<=5){w=4;L=8;const b=d<4?1:1+R(20);t=[...Array(16)].map((_,i)=>b+i);q='Sayılara küçükten büyüğe sırayla dokun.'}
 else if(d<=8){w=4;L=8;const b=10+R(40);t=[...Array(16)].map((_,i)=>b+15-i);q='Sayılara büyükten küçüğe sırayla dokun.'}
 else if(d<=11){w=5;L=8;const b=2*(1+R(5)),c=[...Array(12)].map((_,i)=>b+2*i),o=[];for(let i=0;i<13;i++)o.push(b-1+2*i);t=[...c,...o];q='Sadece çift sayılara, küçükten büyüğe dokun.'}
 else{w=5;const H='ABCDEFGHIJKL',s=[];L=d>14?12:10;for(let i=0;i<12;i++)s.push(i+1,H[i]);s.push(13);t=s;q='Bir sayı, bir harf: 1, A, 2, B diye sırayla dokun.'}
 const y=shuf([...Array(w*w).keys()]),h=Array(w*w);t.forEach((x,i)=>h[y[i]]=x);return{q,view:{t:'sira',w,h,d:y.slice(0,L),gizli},why:'Önce bütün tabloya bak, sonra sıradakini ara.',ses:'Önce bütün tabloya bak, sonra sıradakini ara.'}},
hedef(d){const w=d<=3?4:d<=9?5:6,n=w*w,k=d<=3?4+R(2):d<=9?5+R(3):7+R(4);let o,bs;
 if(d<=3){o={ad:one(AD),c:one(RK)};bs=()=>({ad:one(AD.filter(x=>x!==o.ad)),c:one(RK)})}
 else if(d<=7){o={ad:one(AD),c:one(RK)};bs=()=>R(2)?{ad:o.ad,c:one(RK.filter(x=>x!==o.c))}:{ad:one(AD.filter(x=>x!==o.ad)),c:o.c}}
 else if(d<=11){const c=one(COL),r=R(4);o=T('ok',c,1,r);bs=()=>R(3)?T('ok',c,1,(r+1+R(3))%4):T('ok',one(COL.filter(x=>x!==c)),1,r)}
 else{const g=one([['b','d','p','q'],['m','n','r','h'],['6','9','8','0'],['E','F','B','P']]),y=one(g);o={y};bs=()=>({y:one(g.filter(x=>x!==y))})}
 const y=shuf([...Array(n).keys()]).slice(0,k);return{q:'Örneğin aynısı olan her şeye dokun.',view:{t:'avla',w,o,h:[...Array(n)].map((_,i)=>y.includes(i)?{...o}:bs()),d:y},why:'Satır satır bakarsan hiçbirini kaçırmazsın.',ses:'Satır satır bakarsan hiçbirini kaçırmazsın.'}},
durgec(d){const n=8+Math.floor(d/4),ms=Math.max(620,1350-d*48),P=c=>({ad:'gezegen',c}),dig=AD.filter(x=>x!=='yildiz');let q,ev,ha;
 if(d<=3){q='Yeşil gezegene dokun, kırmızı gelince bekle.';ev=()=>P('#2fc46f');ha=()=>P('#e8483f')}
 else if(d<=6){q='Sadece yıldız gelince dokun.';ev=()=>({ad:'yildiz',c:'#f7b916'});ha=()=>({ad:one(dig),c:one(RK)})}
 else if(d<=10){q='Sadece mavi gezegene dokun.';ev=()=>P('#2f7de1');ha=()=>R(2)?P(one(['#e8483f','#2fc46f','#f7b916','#8a56c9'])):{ad:one(dig.filter(x=>x!=='gezegen')),c:'#2f7de1'}}
 else{q='Yıldız gelince bekle, diğer her şeye dokun.';ha=()=>({ad:'yildiz',c:one(RK)});ev=()=>({ad:one(dig),c:one(RK)})}
 let l;do l=[...Array(n)].map(()=>R(100)<(d>10?70:58));while(l.filter(Boolean).length<3||l.filter(x=>!x).length<2);
 return{q,view:{t:'akis',d:l.map(x=>({t:x?ev():ha(),git:x})),ms,ara:d>8?300:420},why:'Kuralı içinden tekrar et, acele etme.',ses:'Kuralı içinden tekrar et, acele etme.'}},
renk(d){const nv=()=>{const s=shuf(Object.keys(SEK)),buyuk=R(2),c=one(['#ffd21f','#4a9bff','#ff7a6b','#3fd77f']),v={t:'navon',b:s[0],k:s[1],c},dg=buyuk?s[0]:s[1],h=x=>sekil(x,'#0b5f73');return{q:buyuk?'Büyük şekil hangisi?':'Küçük şekiller hangisi?',view:v,optT:'html',...karis(h(dg),shuf([buyuk?s[1]:s[0],s[2],s[3]]).map(h)),why:buyuk?'Uzaktan bakınca büyük şekil ortaya çıkıyor.':'Yakından bakınca küçük şekiller görünüyor.'}};
 const st=()=>{const[a,b,c,e]=shuf(REN),yaz=d>9&&R(2),cer=d>13?(yaz?1:0):0,dg=yaz?a[0]:b[0];return{q:d>13?'Çerçeve varsa yazanı, yoksa rengini seç.':yaz?'Ne yazıyor?':'Yazı hangi renkle yazılmış?',view:{t:'stroop',y:a[0].toLocaleUpperCase('tr'),c:b[1],cer},optT:'yazi',...karis(dg,[yaz?b[0]:a[0],c[0],e[0]]),why:yaz?`Orada ${a[0].toLocaleLowerCase('tr')} yazıyor.`:`Yazının rengi ${b[0].toLocaleLowerCase('tr')}.`}};
 return{seri:[...Array(d<=3?2:3)].map(d<=4?nv:st)}},
golge:retry(d=>{const h=l=>yer(l,1);let l,y;
 if(d<=3){const a=shuf(AD),b=62,t=x=>[{ad:x,c:RK[0],x:19,y:19,b}];l=[{ad:a[0],c:one(RK),x:19,y:19,b}];y=[a[1],a[2],a[3]].map(t)}
 else if(d<=7){const ad=one(YON),r=one([0,30,-40]),t=o=>[{ad,c:RK[0],x:19,y:19,b:62,r,...o}];l=[{ad,c:one(RK),x:19,y:19,b:62,r}];y=[t({f:1,r:-r}),t({r:r+90}),t({r:r+180}),t({r:r-90})]}
 else{const a=shuf(AD),p=shuf([[4,6],[52,4],[6,50],[50,52]]);l=[0,1,2].map(i=>({ad:a[i],c:one(RK),x:p[i][0],y:p[i][1],b:44,r:YON.includes(a[i])?one([0,40,-40]):0}));const kop=f=>{const k=l.map(t=>({...t}));f(k);return k};
  y=[kop(k=>k.forEach(t=>{t.x=100-t.x-t.b;t.f=1;t.r=-t.r})),kop(k=>k[R(3)].ad=a[3]),kop(k=>{const i=R(3);k[i].x=p[3][0];k[i].y=p[3][1]}),kop(k=>{const i=R(2);[k[i].x,k[2].x]=[k[2].x,k[i].x];[k[i].y,k[2].y]=[k[2].y,k[i].y]})]}
 const o=karis(h(l),shuf(y).map(h));return new Set(o.options).size<4?null:{q:'Bu resmin gölgesi hangisi?',view:{t:'golge',l},optT:'html',sinif:'two',...o,why:'Şeklin kenarlarına ve yönüne bakınca doğru gölge ortaya çıkar.',ses:'Şeklin kenarlarına ve yönüne dikkat et.'}}),
labirent(d){const n=5+Math.floor((d-1)/2),ac=[...Array(n*n)].map(()=>[]),a=(n-1)*n,g=new Set([a]),s=[a],kom=i=>[i%n?i-1:-1,i%n<n-1?i+1:-1,i-n,i+n].filter(j=>j>=0&&j<n*n);while(s.length){const c=s[s.length-1],k=shuf(kom(c).filter(j=>!g.has(j)))[0];if(k===undefined){s.pop();continue}g.add(k);ac[c].push(k);ac[k].push(c);s.push(k)}
 const b=n-1,on={[a]:-1},q=[a];while(q.length){const c=q.shift();for(const j of ac[c])if(!(j in on)){on[j]=c;q.push(j)}}const yol=[];for(let c=b;c!==-1;c=on[c])yol.unshift(c);
 return{q:'Roketi gezegene götür.',view:{t:'lab',n,ac,a,b,yol},why:'Takılırsan gezegenden geriye doğru bakmayı dene.',ses:'Takılırsan gezegenden geriye doğru bakmayı dene.'}},
dizi(d){const L=3+Math.floor((d-1)/4),n=d<=4?4:d<=9?6:8,ters=d>=7&&R(2)>0,ay=d>=12&&R(2),a0=one(AD),s=ay?shuf(AD).slice(0,4).flatMap(ad=>shuf(RK).slice(0,2).map(c=>({ad,c}))):shuf(AD).slice(0,n).map(ad=>({ad,c:one(RK)})),l=shuf(s),y=shuf([...Array(l.length).keys()]).slice(0,Math.min(L,l.length));
 return{q:'Resimlerin sırasını aklında tut.',view:{t:'dizi',g:y.map(i=>l[i]),s:l,d:y,ms:Math.max(620,1050-d*28),ters},why:'Resimleri içinden adlarıyla say, bir hikâye gibi bağla.',ses:'Resimleri içinden adlarıyla say.'}},
kural(d){const K2=d<=4?['renk','sekil']:d<=9?['renk','sekil','sayi']:['renk','sekil','sayi','renk0','sekil0','sayi0'],KT={renk:'Rengi aynı',sekil:'Şekli aynı',sayi:'Sayısı aynı',renk0:'Rengi farklı',sekil0:'Şekli farklı',sayi0:'Sayısı farklı'};let once='';
 return{seri:[...Array(d<=4?3:4)].map(()=>{const k=one(K2.filter(x=>x!==once));once=k;const s=shuf(SHP),c=shuf(COL),n=shuf(d<=4?[1,1,1]:[1,2,3]),A=k.replace('0',''),t={s:s[0],c:c[0],n:n[0]},yap=(x,y,z)=>T(x,y,z);let dg,yl;
  const ay={renk:{c:c[0]},sekil:{s:s[0]},sayi:{n:n[0]}},ba={renk:{c:c[1]},sekil:{s:s[1]},sayi:{n:n[1]}};
  if(!k.endsWith('0')){const f={s:s[1],c:c[1],n:n[1]},m=o=>{const z={...f,...o};return yap(z.s,z.c,z.n)};dg=m(ay[A]);const di=['renk','sekil','sayi'].filter(x=>x!==A);yl=[m({...ay[di[0]],...(A==='renk'?{c:c[2]}:A==='sekil'?{s:s[2]}:{n:n[2]})}),m({...ay[di[1]],...(A==='renk'?{c:c[3]}:A==='sekil'?{s:s[3]}:{n:n[2]}),...(di[0]==='renk'?{c:c[2]}:{s:s[2]})}),yap(s[4],c[4],A==='sayi'?n[1]:n[2])]}
  else{const m=o=>{const z={...t,...o};return yap(z.s,z.c,z.n)};dg=m({...ba[A],...(A==='renk'?{}:{})});const di=['renk','sekil','sayi'].filter(x=>x!==A);yl=[m(ba[di[0]]),m(ba[di[1]]),m({...ba[di[0]],...ba[di[1]]})]}
  return{q:'Kurala uyan kartı seç. Kural değişebilir!',view:{t:'kart',k:A,kt:KT[k],c:T(t.s,t.c,t.n)},...karis(dg,yl),why:`Kural: ${KT[k].toLocaleLowerCase('tr')} olanı seç.`,ses:'Her kartta önce kurala bak.'}})}}
};
return GEN})();
