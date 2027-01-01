/* Ortak oyun motoru: ekranlar, süre, ses, kayıt, yarış. Oyuna özel her şey window.OYUN içinden gelir. */
{
const O=window.OYUN,KOD=O.kod,KOK=O.kok||'../bilsem/',KAPI=!!O.kapi,GAMES=O.GAMES,GEN=O.GEN,V=O.V||{};
document.getElementById('app').innerHTML=`<section id="home" class="scr" hidden><div id="sky"></div><div id="labels"></div>
<div id="top"><a class="ico" id="bHub" href="../" aria-label="Bütün oyunlar"><svg viewBox="0 0 24 24"><rect x="4" y="4" width="6.500" height="6.500" rx="1.800"/><rect x="13.500" y="4" width="6.500" height="6.500" rx="1.800"/><rect x="4" y="13.500" width="6.500" height="6.500" rx="1.800"/><rect x="13.500" y="13.500" width="6.500" height="6.500" rx="1.800"/></svg></a><button id="who" aria-label="Oyuncu değiştir"></button><button class="ico" id="bSound" aria-label="Ses"></button>
<button class="ico" id="bBoard" aria-label="Skor tablosu"><svg viewBox="0 0 24 24"><path d="M4 20v-7h5v7M9 20V5h6v15M15 20v-9h5v9M3 20h18"/></svg></button><div id="grades" role="group" aria-label="Sınıf"></div></div>
<div id="foot"><button class="big" id="bExam">Deneme sınavı</button></div></section>
<section id="play" class="scr" hidden>
<div id="bar"><button class="ico" id="bQuit" aria-label="Çık"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button><div id="prog"></div>
<div id="clock" role="timer" aria-label="Kalan süre"><svg viewBox="0 0 24 24"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.500 2M9 2h6"/></svg><span id="ct"></span></div><div id="pts"></div></div>
<div id="tbar"><i></i></div>
<div id="ask"><h2 id="q" aria-live="polite"></h2><div id="orn" hidden></div><div id="pip" hidden></div><div id="mv" role="timer" aria-label="Bu soru için kalan süre"><b></b></div><button class="ico" id="bSay" aria-label="Soruyu sesli oku" hidden><svg viewBox="0 0 24 24"><path d="M4 9v6h4l5 4V5L8 9zM16 9a4 4 0 010 6M18.500 6.500a8 8 0 010 11"/></svg></button></div>
<div id="stage"></div><div id="opts"></div>
<div id="fb" hidden role="status"><div class="hoca b" aria-hidden="true"></div><p id="fbT"></p><button class="big" id="bNext">Devam</button></div>
<div id="count" style="position:absolute" hidden aria-live="assertive"></div></section>
<div id="veil" class="veil" hidden><div class="sheet" id="sheet" role="dialog" aria-modal="true"></div></div>
<canvas id="fx" aria-hidden="true"></canvas>
<p id="err">Yükleniyor…</p>`;
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>`&#${c.charCodeAt()};`),err=$('err');
const NQ=G=>G.n||8,MIN=O.sinif[0],MAX=O.sinif[1],BK=O.best,GK=O.gk,CESIT=O.cesit||{};
const moveSec=O.hamle,levelSec=O.sure||((G,g)=>Math.max(30,Math.round(moveSec(G,g)*NQ(G)*.8/15)*15));
const sureYaz=s=>{const m=s/60|0,r=s%60;return[m&&m+' dakika',r&&r+' saniye'].filter(Boolean).join(' ')},mmss=s=>(s/60|0)+':'+String(s%60).padStart(2,'0');
/* ---- ekran boyu: iPhone tarayıcıları (Opera dahil) svh/dvh değerini yanlış bildirebiliyor; gerçekten görünen yükseklik ölçülüp --gh olarak CSS'e verilir ---- */
const KOKEL=document.documentElement,boy=()=>{const v=window.visualViewport;if((v&&Math.abs(v.scale-1)>.02)||document.activeElement?.tagName==='INPUT')return;const h=Math.round(Math.min(innerHeight,v?.height||innerHeight));if(h>160)KOKEL.style.setProperty('--gh',h+'px')};
const boyla=()=>{boy();for(const t of[120,450,1100])setTimeout(boy,t)};
if(/iP(hone|od|ad)|Macintosh.*Mobile/.test(navigator.userAgent)&&/OPT\/|OPiOS|OPR\/|OPX\//.test(navigator.userAgent))KOKEL.classList.add('opera-ios');
window.visualViewport?.addEventListener('resize',boy);addEventListener('resize',boy);for(const o of['orientationchange','pageshow','focusout'])addEventListener(o,boyla);boyla();
/* oyun alanı biraz kaymışsa başa al; veli bölümünü okuyana dokunma */
const basa=()=>{if(scrollY>0&&scrollY<$('ekran').offsetHeight-4)scrollTo(0,0)};
/* ---- kayıt: yalnızca bu cihazda ---- */
const KEY='zeka-adalari-1';let DB={p:[],cur:null,snd:1};try{DB=Object.assign(DB,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch{}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(DB))}catch{}},me=()=>DB.p.find(p=>p.id===DB.cur);
const total=O.toplam||(p=>Object.values(p[BK]||{}).reduce((a,b)=>a+b.pts,0)),gr=p=>Math.max(MIN,Math.min(MAX,p[GK]||p.grade||1)),bs=p=>p[BK]||={},bk=(g,l,s=gr(me()))=>s+'-'+g+'-'+l,starsOf=(g,l)=>bs(me())[bk(g,l)]?.st||0,lvlSum=g=>[1,2,3,4,5].reduce((a,l)=>a+starsOf(g,l),0);
/* ---- ses ---- */
let ac;const beep=(f,t=.12,w=0,type='triangle',v=.16)=>{if(!DB.snd)return;try{ac||=new(window.AudioContext||webkitAudioContext)();if(ac.state!=='running')ac.resume();const o=ac.createOscillator(),g=ac.createGain(),n=ac.currentTime+w;o.type=type;o.frequency.value=f;g.gain.setValueAtTime(v,n);g.gain.exponentialRampToValueAtTime(.001,n+t);o.connect(g).connect(ac.destination);o.start(n);o.stop(n+t)}catch{}};
const whoosh=()=>{if(!DB.snd)return;try{ac||=new(window.AudioContext||webkitAudioContext)();const n=ac.currentTime,b=ac.createBuffer(1,ac.sampleRate,ac.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;const s=ac.createBufferSource(),f=ac.createBiquadFilter(),g=ac.createGain();s.buffer=b;f.type='bandpass';f.Q.value=1.2;f.frequency.setValueAtTime(300,n);f.frequency.exponentialRampToValueAtTime(1500,n+.45);f.frequency.exponentialRampToValueAtTime(350,n+.95);g.gain.setValueAtTime(.001,n);g.gain.linearRampToValueAtTime(.12,n+.4);g.gain.linearRampToValueAtTime(.001,n+.95);s.connect(f).connect(g).connect(ac.destination);s.start();s.stop(n+1)}catch{}};
const good=()=>[523,659,784].forEach((f,i)=>beep(f,.2,i*.09)),bad=()=>{beep(260,.2);beep(210,.3,.14)};
/* seslendirme: önceden kaydedilmiş Türkçe cümleler (ses/liste.js: cümle -> dosya) */
const SES={},buf={};for(const k in window.SES||{})SES[k]=(KOD==='b'?'ses/':KOK+'ses/')+window.SES[k];for(const k in window.SES_EK||{})SES[k]='ses/'+window.SES_EK[k];let sira=0,calan=null;const konusuyor=()=>!!calan;
const yukle=f=>buf[f]||=fetch(f+'.mp3?v=1').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(b=>new Promise((o,k)=>ac.decodeAudioData(b,o,k))).catch(()=>{delete buf[f]});
const say=async(...t)=>{hush();if(!DB.snd)return;const id=++sira;try{ac||=new(window.AudioContext||webkitAudioContext)();if(ac.state!=='running')await ac.resume();const l=t.map(x=>SES[x]).filter(Boolean).map(yukle);for(const p of l){const b=await p;if(id!==sira||!b)return;await new Promise(o=>{const s=ac.createBufferSource(),g=ac.createGain();g.gain.value=1;s.buffer=b;s.connect(g).connect(ac.destination);s.onended=()=>{if(calan===s)calan=null;o()};calan=s;s.start()});if(id!==sira)return}}catch{}};
const hush=()=>{sira++;if(calan){try{calan.stop()}catch{}calan=null}};
const OV=['Harika!','Süper!','Doğru bildin!','Aferin!'],TE=['Bu sefer olmadı.','Az kaldı.','Bir dahaki sefere.'],SOZ={sel:'Zekâ Adaları\'na hoş geldin! Bir ada seç ve oyuna başla.',sure:'Süre doldu!',sira:'Şimdi sıra sende!',y3:'Muhteşem! Hepsini harika yaptın.',y2:'Çok güzel! Neredeyse hepsini bildin.',y1:'Güzel! Başardın, böyle devam et.',y0:'Biraz daha alıştırma yapalım, başaracaksın.',sinav:'Sınav bitti. Sonuçlarına birlikte bakalım.',...O.soz};
const giris=G=>G.adim.join(' ')+' Başlayalım mı?';
/* maskotu canlandır: konuşurken el hareketleri, beklerken sakin duruş */
let mk=0;setInterval(()=>{mk++;const t=konusuyor(),f=t?mk%40:mk%60===1?32:33+Math.abs((mk>>1)%12-6);for(const e of document.querySelectorAll('.hoca')){const c=f%8,w=e.offsetWidth;e.style.backgroundPosition=e.classList.contains('b')?`${-c*w}px ${-(f>>3)*w*1.8241}px`:`${c/7*100}% ${(f>>3)/4*100}%`}},100);

function boot(){
const X=THREE,still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const main=new X.WebGLRenderer({antialias:true,alpha:true,powerPreference:'high-performance'});main.setPixelRatio(Math.min(devicePixelRatio,1.75));main.domElement.setAttribute('aria-hidden','true');
/* telefon belleği boşaltmak için 3D'yi kapatırsa harita boş kalmasın: oyun oynanmıyorken sayfa yenilenir */
let kopuk=0;main.domElement.addEventListener('webglcontextlost',()=>{kopuk=1;setTimeout(tazele,1500)});main.domElement.addEventListener('webglcontextrestored',()=>{kopuk=0});const tazele=()=>{if(kopuk&&!document.hidden&&!$('home').hidden&&$('veil').hidden)location.reload()};document.addEventListener('visibilitychange',()=>setTimeout(tazele,800));
const lite=matchMedia('(pointer:coarse)').matches||!main.extensions.has('EXT_color_buffer_float');const D=Dunya(X,main,GAMES,still,lite,window.TEMA);
const tiny=new X.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
/* parlak yüzeyler için stüdyo ışığı */
const studio=r=>{const s=new X.Scene();s.background=new X.Color('#8fa3ad');[[0,6,2,7,.2,5,5],[-6,2,3,.2,5,4,2.6],[5,1,5,3,3,.2,1.6]].forEach(([x,y,z,a,b,c,k])=>{const m=new X.Mesh(new X.BoxGeometry(a,b,c),new X.MeshBasicMaterial({color:new X.Color(k,k,k*.96)}));m.position.set(x,y,z);s.add(m)});return new X.PMREMGenerator(r).fromScene(s,.04).texture};
const M={},m=c=>M[c]||=new X.MeshStandardMaterial({color:c,roughness:.3,envMapIntensity:.5});
const mesh=(g,c,x=0,y=0,z=0)=>{const k=new X.Mesh(g,typeof c==='string'?m(c):c);k.position.set(x,y,z);return k};
const lights=s=>{s.add(new X.HemisphereLight(0xffffff,0x9fb8b0,.95));const l=new X.DirectionalLight(0xfff3da,1.6);l.position.set(-5,11,7);s.add(l)};
const box=new X.BoxGeometry(1,1,1),edge=new X.EdgesGeometry(box),lineM=new X.LineBasicMaterial({color:0x12303c});
const ts=new X.Scene();lights(ts);ts.environment=studio(tiny);
function snap(o,size,dir,half){tiny.setSize(size,size,false);const c=new X.OrthographicCamera(-half,half,half,-half,.1,100);c.position.set(dir[0]*30,dir[1]*30,dir[2]*30);c.lookAt(0,0,0);ts.add(o);tiny.render(ts,c);ts.remove(o);return tiny.domElement.toDataURL()}
function starShape(n,a,b){const s=new X.Shape();for(let i=0;i<n*2;i++){const r=i%2?b:a,t=Math.PI/2+i*Math.PI/n;s[i?'lineTo':'moveTo'](Math.cos(t)*r,Math.sin(t)*r)}return s}
const pts=a=>{const s=new X.Shape();a.forEach((p,i)=>s[i?'lineTo':'moveTo'](...p));return s},ext=(s,d=.35)=>new X.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:.06,bevelThickness:.06,bevelSegments:4}).translate(0,0,-d/2);
const GEO={kup:D.rbox(1.2,1.2,1.2,.09),kure:new X.SphereGeometry(.8,40,28),koni:new X.ConeGeometry(.8,1.5,40),silindir:new X.CylinderGeometry(.6,.6,1.4,40),halka:new X.TorusGeometry(.6,.25,20,44),yildiz:ext(starShape(5,.95,.42)),ok:ext(pts([[0,.95],[.75,.1],[.3,.1],[.3,-.9],[-.3,-.9],[-.3,.1],[-.75,.1]])),kanca:ext(pts([[-.55,.9],[-.05,.9],[-.05,-.4],[.65,-.4],[.65,-.9],[-.55,-.9]]))};
const cache={};
function img(t){const k=[t.s,t.c,t.r,t.z,t.f].join();return cache[k]||=(()=>{const g=new X.Group(),flat=['ok','kanca','yildiz','halka'].includes(t.s),b=mesh(GEO[t.s],HEX[t.c]);if(t.f){b.material=b.material.clone();b.material.side=X.DoubleSide;b.scale.x=-1}b.rotation.z=flat?-t.r*Math.PI/2:0;if(t.s==='kup')b.rotation.y=.6;g.add(b);g.scale.setScalar(t.z);return snap(g,220,flat?[.16,.2,.97]:[0,.42,.9],1.18)})()}
const tok=t=>`<div class="tk ${t.n>4?'m':t.n>1?'m2':''}">${`<img src="${img(t)}" alt="">`.repeat(t.n)}</div>`;
function cubes(c,col){const g=new X.Group(),q=[0,1,2].map(i=>(Math.min(...c.map(p=>p[i]))+Math.max(...c.map(p=>p[i])))/2);
 for(const p of c){const b=mesh(box,col||['#f7b916','#f0813c','#e8483f','#8a56c9'][p[1]%4],...p.map((v,i)=>v-q[i]));b.add(new X.LineSegments(edge,lineM));g.add(b)}g.userData.q=q;return g}
const FL=[.22,.26,.94],polyImg=(c,flat,col)=>snap(cubes(c,HEX[col]),260,flat?FL:DIR,Math.max(...[0,1,2].map(i=>Math.max(...c.map(p=>p[i]))+1))*(flat?.62:.82)+.2);

/* küp sahnesi */
const st=new X.Scene();lights(st);st.environment=studio(main);const scam=new X.OrthographicCamera(-1,1,1,-1,.1,200);let obj=null,free=false,turn=0,half=3,sdir=DIR;
function sceneOf(v){const o=new X.Group(),g=cubes(v.c,v.col&&HEX[v.col]);o.add(g);let h=Math.max(...[0,1,2].map(i=>Math.max(...v.c.map(p=>p[i]))+1))*(v.flat?.66:.9)+.25;
 if(v.arrow){const q=g.userData.q,n=v.n,bot=-q[1]-.5;o.add(mesh(new X.BoxGeometry(n+.3,.12,n+.3),'#ffffff',(n-1)/2-q[0],bot-.07,(n-1)/2-q[2]));h+=.75;
  if(v.arrow==='ust')o.add(mesh(new X.BoxGeometry(n+.3,.16,.18),'#f07f1f',(n-1)/2-q[0],bot-.05,n-.3-q[2]));else{const side=v.arrow==='sag',a=mesh(GEO.ok,side?'#2f7de1':'#f07f1f'),w=new X.Group();a.rotation.x=-Math.PI/2;w.add(a);w.scale.setScalar(.85);if(side){w.rotation.y=Math.PI/2;w.position.set(n+.65-q[0],bot,(n-1)/2-q[2])}else w.position.set((n-1)/2-q[0],bot,n+.65-q[2]);o.add(w)}}
 return[o,h,v.flat?FL:DIR]}
const cubImg=v=>{const[o,h,d]=sceneOf(v);return`<img src="${snap(o,380,d,h)}" alt="">`};
function showCubes(v,el){el.innerHTML='<div id="stage3"></div>';if(obj)st.remove(obj);[obj,half,sdir]=sceneOf(v);st.add(obj);free=false;turn=0;mount($('stage3'))}
let host=null,ro=new ResizeObserver(()=>size());
function mount(h){if(host)ro.unobserve(host);host=h;h.appendChild(main.domElement);ro.observe(h);size()}
function size(){if(!host)return;const w=host.clientWidth,h=host.clientHeight;if(!w||!h)return;if(host.id==='sky'){const wd=w/h>1.12;D.resize(w,h,KAPI?wd?[h<520?h*.24:h*.32,h<520?66:92]:[148,58]:wd?[h*.4,h<520?30:58]:[Math.max(h*.31,w>360?172:160),h<640?84:96])}else{main.setSize(w,h,false);const a=w/h,k=a<1?half/a:half;Object.assign(scam,{left:-k*a,right:k*a,top:k,bottom:-k});scam.position.set(sdir[0]*60,sdir[1]*60,sdir[2]*60);scam.lookAt(0,0,0);scam.updateProjectionMatrix()}}
let drag=0,px=0;$('stage').addEventListener('pointerdown',e=>{if(free){drag=1;px=e.clientX}});addEventListener('pointermove',e=>{if(drag){turn+=(e.clientX-px)*.012;px=e.clientX}});addEventListener('pointerup',()=>drag=0);
let last=0,sum=0,cnt=0,prevA=0,prevQ=0,tune=1;function loop(t){requestAnimationFrame(loop);const raw=t-last;if(document.hidden||raw<14)return;last=t;const dt=Math.min(.05,raw/1000);
 if(!host||!host.isConnected)return;
 if(host.id==='sky'){if($('home').hidden)return;D.render(t/1000,dt);const L=$('labels').children;for(let i=0;i<L.length;i++){const[x,y]=D.project(i),w=host.clientWidth,hw=L[i].w||=L[i].offsetWidth/2;const tx=Math.round(Math.max(4,Math.min(w-hw*2-4,x-hw))),ty=Math.round(y-10),o=L[i].o;if(!o||Math.hypot(o[0]-tx,o[1]-ty)>14){L[i].o=[tx,ty];L[i].style.transform=`translate(${tx}px,${ty}px)`}}
  /* yavaş cihazda kaliteyi kendiliğinden düşür */
  if(tune&&raw<400&&!D.busy){sum+=raw;if(++cnt>=70){const a=sum/cnt;sum=cnt=0;if(prevA&&a>prevA*.9){tune=0;D.setQ(prevQ);size()}/* işe yaramadı: sınır cihazdan değil, geri al */else if(a>30){prevA=a;prevQ=D.q;if(D.lower())size();else tune=0}else prevA=0}}}
 else{if(free&&!drag&&!still)turn+=dt*.7;if(obj)obj.rotation.y=turn;main.setRenderTarget(null);main.render(st,scam)}}
requestAnimationFrame(loop);
/* konfeti */
const fx=$('fx'),fc=fx.getContext('2d');let bits=[];
function burst(n=70,x=.5,y=.45){if(still)return;const w=fx.width=innerWidth,h=fx.height=innerHeight,c=['#ffc928','#f0563f','#2f7de1','#2fa866','#ff7fb0','#ffffff'],idle=!bits.length;for(let i=0;i<n;i++){const a=Math.random()*6.3,v=3+Math.random()*11;bits.push({x:w*x,y:h*y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-6,r:Math.random()*6,s:6+Math.random()*8,c:c[i%6],l:1})}
 if(idle)(function f(){fc.clearRect(0,0,fx.width,fx.height);bits=bits.filter(b=>b.l>0);for(const b of bits){b.x+=b.vx;b.y+=b.vy;b.vy+=.32;b.vx*=.985;b.r+=.14;b.l-=.013;fc.save();fc.globalAlpha=Math.min(1,b.l*2);fc.translate(b.x,b.y);fc.rotate(b.r);fc.fillStyle=b.c;fc.fillRect(-b.s/2,-b.s/2*Math.abs(Math.cos(b.r*1.7)),b.s,b.s*Math.abs(Math.cos(b.r*1.7))+1);fc.restore()}if(bits.length)requestAnimationFrame(f)})()}

/* ===== EKRANLAR ===== */
const show=id=>{for(const s of['home','play'])$(s).hidden=s!==id;const o=id==='play',d=o!==document.body.classList.contains('oyunda');document.body.classList.toggle('oyunda',o);if(d){scrollTo(0,0);boyla()}};
$('bm').onclick=()=>{const a=$('site').classList.toggle('ac');$('bm').setAttribute('aria-expanded',a)};document.addEventListener('pointerdown',e=>{if(!e.target.closest('#site'))$('site').classList.remove('ac')});
const sheet=(h,cls='')=>{const s=$('sheet');s.innerHTML=h;s.className='sheet '+cls;s.dataset.lock='';$('veil').classList.toggle('side',cls==='side');$('veil').hidden=false;s.scrollTop=0},closeS=()=>{$('veil').hidden=true};
const X_ICO='<button class="ico" data-x aria-label="Kapat"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>';
const SN=[];for(let i=MIN;i<=MAX;i++)SN.push(i);$('grades').classList.toggle('cok',SN.length>4);
const mood=()=>{const g=O.mood(me()?gr(me()):ng);if(D.mood!==g)D.setMood(g)};
function home(){clearInterval(anket);hush();const p=me();mood();if(!p&&!KAPI)return players();closeS();show('home');$('home').classList.remove('fly');
 $('who').innerHTML=p?`<span class="dot" style="background:${HEX[p.col]}"></span><b>${esc(p.name)}</b><span>${total(p)} puan</span>`:'<span class="dot" style="background:#ffc928"></span><b>Takma ad seç</b>';
 if(!KAPI)$('grades').innerHTML=SN.map(g=>`<button data-g="${g}" aria-label="${g}. sınıf" aria-pressed="${g===gr(p)}">${g}${SN.length>4?'.':'. sınıf'}</button>`).join('');
 $('bSound').innerHTML=`<svg viewBox="0 0 24 24"><path d="M4 9v6h4l5 4V5L8 9z${DB.snd?'M16 9a4 4 0 010 6M18.500 6.500a8 8 0 010 11':'M17 9.500l5 5M22 9.500l-5 5'}"/></svg>`;$('bSound').setAttribute('aria-pressed',!!DB.snd);
 $('labels').innerHTML=KAPI?O.etiket(p):GAMES.map((G,i)=>`<button class="isl" data-i="${i}" aria-label="${G.ad}, ${lvlSum(G.id)} yıldız">${G.ad}${lvlSum(G.id)?`<small>★ ${lvlSum(G.id)}/15</small>`:''}</button>`).join('');
 mount($('sky'));if(D.focused)D.blur();tazele()}
$('labels').onclick=e=>{const b=e.target.closest('[data-i]');if(b&&KAPI)e.preventDefault();if(b&&!D.busy)fly(+b.dataset.i)};
/* adanın kendisine dokunma: en yakın ada açılır */
$('sky').onclick=e=>{if(D.busy||(!me()&&!KAPI)||!$('veil').hidden)return;const r=$('sky').getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;let b=-1,m=1e9;for(let i=0;i<(O.kapi||GAMES.length);i++){const[a,c]=D.project(i,KAPI?1.6:.9),[u,v]=D.project(i),h=Math.hypot(u-a,v-c),d=Math.hypot(x-a,(y-c));if(d<m){m=d;b=i;var lim=Math.max(48,h*1.5)}}if(m<lim)fly(b)};
async function fly(i){basa();beep(520);whoosh();$('home').classList.add('fly');await D.focus(i);if(KAPI)return O.git2(i);levels(i)}
$('grades').onclick=e=>{const b=e.target.closest('[data-g]');if(b){me()[GK]=+b.dataset.g;save();beep(440);home()}};
$('bSound').onclick=()=>{DB.snd=DB.snd?0:1;save();home();beep(600)};$('bBoard').onclick=board;$('who').onclick=players;
function levels(i){const G=GAMES[i];let cur=1;while(cur<5&&starsOf(G.id,cur))cur++;
 sheet(`<div class="row"><h2>${G.ad}</h2>${X_ICO}</div><p>Bir seviye seç. Yeni seviye için ${NQ(G)} sorudan en az ${Math.ceil(NQ(G)*.6)} tanesini bil.</p><div id="lv">${[1,2,3,4,5].map(l=>{const open=l===1||starsOf(G.id,l-1)||starsOf(G.id,l);return`<button data-l="${l}" class="${l===cur?'now':''}" ${open?'':'disabled'} aria-label="Seviye ${l}${open?'':', kilitli'}">${l}<small>${open?'★'.repeat(starsOf(G.id,l)):'kilitli'}</small></button>`}).join('')}</div>`,'side');
 $('lv').onclick=e=>{const b=e.target.closest('[data-l]');if(b&&!b.disabled){beep(560);intro(i,+b.dataset.l)}}}
/* açıklama + örnek + "Başlayalım mı?" */
function ornek(G,l=1){let Q=GEN[G.id](O.zor(gr(me()),KOD==='b'?1:l),gr(me()));if(Q.seri)Q=Q.seri[0];const v=Q.view;if(V[v.t]?.ornek)return`<div class="ex"><b>${V[v.t].ornekAd||'Örnek soru'}</b>${V[v.t].ornek(v,Q)}</div>`;let q,a='';
 if(v.t==='mem')q=`<div class="gridv" style="grid-template-columns:repeat(3,1fr)">${[...Array(9)].map((_,i)=>{const k=v.seq.indexOf(i);return`<div class="cell" style="${k<0?'background:#2f7de1':'background:#ffc928;font-weight:800;font-size:24px'}">${k<0?'':k+1}</div>`}).join('')}</div>`;
 else if(v.t==='odd')q=`<div class="gridv" style="grid-template-columns:repeat(${v.w},1fr)">${v.g.map((t,i)=>`<div class="cell ${i===Q.answer?'good':''}">${tok(t)}</div>`).join('')}</div>`;
 else{q=v.t==='cub'?cubImg(v):viewHTML(v);const x=Q.options[Q.answer];a=`<span class="arrow">➜</span><div class="exa"><div>${optHTML(x,Q)}</div>Doğru cevap</div>`}
 return`<div class="ex"><b>${v.t==='mem'?'Örnek: önce 1, sonra 2, sonra 3':'Örnek soru'}</b><div class="exr"><div class="exq">${q}</div>${a}</div></div>`}
function askStart(G,chips,ex,fn,back){sheet(`<div class="row"><h2>${G.ad}:<br>ne yapacaksın?</h2><button class="ico" id="rd" aria-label="Sesli oku">${$('bSay').innerHTML}</button>${ex.includes('hoca')?'':'<div class="hoca b" style="--w:104px"></div>'}</div><div class="how"><ol class="steps">${G.adim.map(a=>`<li>${a}</li>`).join('')}</ol>${ex}</div><div class="chips">${chips}</div><div class="go"><h3>Başlayalım mı?</h3><button class="big" id="yes">Evet, başla!</button><button class="big lite" id="no">Geri</button></div>`,'w');
 $('sheet').dataset.lock='1';const oku=()=>say(giris(G));$('rd').onclick=()=>{if(!DB.snd){DB.snd=1;save()}oku()};oku();$('yes').onclick=()=>{hush();fn()};$('no').onclick=()=>{hush();beep(380);back()}}
function intro(i,l){const G=GAMES[i],s=levelSec(G,gr(me()));askStart(G,`<span>Seviye ${l}</span><span>${NQ(G)} soru</span><span class="t">Toplam ${sureYaz(s).replace(' dakika',' dk').replace(' saniye',' sn')}</span><span class="t">Her soru ${moveSec(G,gr(me()))} sn</span>`,ornek(G,l),()=>start(i,l),()=>$('play').hidden?levels(i):home())}
$('veil').addEventListener('click',e=>{if(e.target.closest('[data-x]')||(e.target===$('veil')&&me()&&$('sheet').dataset.lock!=='1'))home()});
/* ortak skor tablosu */
const hex=n=>[...crypto.getRandomValues(new Uint8Array(n))].map(b=>b.toString(16).padStart(2,'0')).join('');
const API=KOK+'skor.php';let anket=0;
async function yolla(p,ek={}){if(!p?.pub)return null;if(!p.si){p.si=hex(8);p.sk=hex(16);save()}try{const r=await fetch(API,{method:'POST',body:JSON.stringify({i:p.si,k:p.sk,n:p.name,c:COL.indexOf(p.col),g:gr(p),t:total(p),o:KOD,...ek})});return await r.json()}catch{return null}}
const getir=async()=>{try{const r=await fetch(API+'?o='+KOD+(me()?.si?'&i='+me().si:''));const d=await r.json();return d.ok?d:null}catch{return null}};
const hedef=d=>{const i=d.l.findIndex(x=>x.b),o=d.l[i-1],b=d.l[i],a=d.l[i+1];if(i<0)return'';if(d.sira===1)return a?`Birincisin! ${esc(a.n)} arkanda, aranızda ${b.t-a.t} puan var.`:'Birincisin! Bakalım seni kim geçecek?';return`${d.n} oyuncu içinde ${d.sira}. sıradasın. ${esc(o.n)} adlı oyuncuyu geçmek için ${o.t-b.t+1} puan daha topla!`};
const kosular=d=>{const m=Math.max(1,d.l[0]?.t||1);let e=0;return d.l.map(x=>{const g=e&&x.s>e+1?'<div class="ara">⋮</div>':'';e=x.s;return`${g}<div class="kosu ${x.b?'ben':''}" style="--c:${HEX[COL[x.c]]}"><i style="width:${Math.max(4,x.t/m*100)}%"></i><u class="m${x.s}">${x.s}</u><b>${esc(x.n)}${x.b?' (sen)':''}<br><small>${x.g}. sınıf</small></b><span>${x.t}</span></div>`}).join('')};
async function board(){clearInterval(anket);hush();sheet(`<div class="row"><h2>${O.yaris||'Büyük yarış'}</h2>${X_ICO}</div><div id="yr" class="list"><p>Yarışçılar geliyor…</p></div>`);
 const ciz=async ilk=>{const y=$('yr'),d=await getir();if(!$('yr')||$('yr')!==y||$('veil').hidden){clearInterval(anket);return}
  if(!d){if(ilk){const l=[...DB.p].sort((a,b)=>total(b)-total(a));y.innerHTML=`<p>Şu an ortak tabloya ulaşılamıyor. Bu cihazdaki oyuncular:</p><div class="yaris">${kosular({l:l.map((p,i)=>({s:i+1,n:p.name,c:COL.indexOf(p.col),g:gr(p),t:total(p),b:p.id===DB.cur}))})}</div>`}return}
  const im=JSON.stringify(d);if(y.im===im)return;y.im=im;const p=me();
  y.innerHTML=`${p?.pub?(hedef(d)?`<p class="hedef">${hedef(d)}</p>`:''):`<p>Yarışa katılırsan takma adın ve puanın burada herkese görünür.</p><button class="big" id="kt">Yarışa katıl</button>`}<div class="yaris">${kosular(d)||'<p>Henüz kimse yok. İlk yarışçı sen ol!</p>'}</div><p class="note">Her seviyenin en iyi puanı sayılır. Yalnızca takma ad, sınıf ve puan görünür.</p>${p?.pub?'<button class="lnk" id="cik">Beni yarıştan çıkar ve kaydımı sil</button>':''}`;
  if($('kt'))$('kt').onclick=async()=>{p.pub=1;save();const c=await yolla(p);if(c&&!c.ok){p.pub=0;save();$('kt').insertAdjacentHTML('beforebegin',`<p>${c.kod==='ad'?'Bu takma ad yarışta kullanılamıyor. Yeni bir takma adla oyuncu ekle.':'Şu an katılamadın, biraz sonra tekrar dene.'}</p>`);return}ciz(1)};
  if($('cik'))$('cik').onclick=async()=>{const c=await yolla(p,{sil:1});if(c?.ok){p.pub=0;delete p.si;delete p.sk;save();ciz(1)}}};
 await ciz(1);clearInterval(anket);anket=setInterval(()=>{if($('veil').hidden||!$('yr'))return clearInterval(anket);if(!document.hidden)ciz()},8000)}
let ng=MIN;function players(){show('home');if(!me())mount($('sky'));
 sheet(`${DB.p.length?`<div class="row"><h2>Kim oynuyor?</h2>${me()?X_ICO:''}</div><div class="list" id="pls">${DB.p.map(p=>`<button class="pl ${p.id===DB.cur?'me':''}" data-p="${esc(p.id)}"><span class="dot" style="background:${HEX[p.col]}"></span><b>${esc(p.name)}</b><span>${gr(p)}. sınıf</span></button>`).join('')}</div><p>Yeni oyuncu ekle</p>`:`<div class="hoca b" style="--w:150px"></div><h2 style="text-align:center">${O.ad}</h2><p style="text-align:center">${O.tanit}</p>`}
 <form id="nf" class="list" style="gap:12px"><input id="name" maxlength="14" autocomplete="off" placeholder="Takma ad" aria-label="Takma ad">${SN.length>4?'<b>Kaçıncı sınıftasın?</b>':''}<div class="seg ${SN.length>4?'cok':''}" id="ng">${SN.map(g=>`<button type="button" data-g="${g}" aria-label="${g}. sınıf" aria-pressed="${g===ng}">${g}${SN.length>4?'.':'. sınıf'}</button>`).join('')}</div><button class="big">${O.git||'Adalara git'}</button></form><p class="note">Gerçek adını değil, bir takma ad yaz. Takma adın, sınıfın ve puanın yarış tablosunda herkese görünür.<br>${O.not||''} Sesler yapay zekâ ile üretilmiştir.</p>`);
 $('sheet').dataset.lock=me()?'':'1';
 $('ng').onclick=e=>{const b=e.target.closest('[data-g]');if(b){ng=+b.dataset.g;for(const k of $('ng').children)k.setAttribute('aria-pressed',k===b);if(!me())mood()}};
 if($('pls'))$('pls').onclick=e=>{const b=e.target.closest('[data-p]');if(b){DB.cur=b.dataset.p;save();home()}};
 $('nf').onsubmit=async e=>{e.preventDefault();const n=$('name').value.trim();if(!n){$('name').focus();return}const p={id:'p'+Date.now(),name:n,grade:ng,[GK]:ng,col:COL[R(5)],best:{},pub:1},b=$('nf').querySelector('.big');b.disabled=true;ac||(good());const c=await Promise.race([yolla(p),wait(2500)]);b.disabled=false;if(c&&!c.ok&&c.kod==='ad'){$('name').value='';$('name').placeholder='Başka bir takma ad seç';$('name').focus();bad();return}DB.p.push(p);DB.cur=p.id;save();good();home();say(SOZ.sel)}}

/* ===== OYUN ===== */
let S=null,Q=null,t0=0,run=0;
const wait=ms=>new Promise(r=>setTimeout(r,ms));
async function begin(s){closeS();run++;const id=run;if(!$('home').hidden)$('play').style.setProperty('--bg',`url(${D.grab()})`);S=s;S.left=S.total*1000;S.ml=S.mv*1000;S.go=S.mon=false;hush();show('play');$('fb').hidden=true;$('q').textContent='';$('stage').innerHTML='';$('opts').innerHTML='';$('opts').className='';$('pip').hidden=true;prog();$('pts').textContent=S.exam?'':0;clock();
 const c=$('count');c.hidden=false;for(const x of[3,2,1,'Başla!']){c.className=x==='Başla!'?'w':'';c.innerHTML=`<b>${x}</b>`;beep(x==='Başla!'?880:440,x==='Başla!'?.35:.15);await wait(x==='Başla!'?600:750);if(id!==run){c.hidden=true;return}}c.hidden=true;next()}
function start(i,l){const g=gr(me()),d=O.zor(g,l),G=GAMES[i];begin({i,l,gr:g,n:NQ(G),k:0,pts:0,res:[],total:levelSec(G,g),mv:moveSec(G,g),d:()=>d,g:()=>G})}
const sinavSn=g=>O.sinavSn||Math.round(GAMES.reduce((a,G)=>a+moveSec(G,g),0)*(O.sinavTek?1:2)*.85/30)*30;
function exam(){const g=gr(me()),o=shuf(O.sinavTek?GAMES:[...GAMES,...GAMES]);begin({exam:1,gr:g,n:o.length,k:0,pts:0,res:[],total:sinavSn(g),mv:30,d:()=>O.zor(g,2+R(3)),g:k=>o[k]})}
/* süre: açıklama okunurken durur, sadece soru çözerken akar */
let lt=performance.now(),ls=-1,lms=-1;setInterval(()=>{const n=performance.now(),dt=n-lt;lt=n;if(!S||!S.go)return;if(!S.exam&&(document.hidden||!$('veil').hidden))return;S.left-=dt;if(S.mon)S.ml-=dt;clock();if(S.mon&&S.ml<=0&&S.left>0){S.mon=false;hamleBitti();return}if(S.left<=0){S.left=0;clock();S.late=1;beep(300,.3);beep(230,.5,.25);finish()}},100);
function clock(){const s=Math.ceil(S.left/1000),low=s<=15;$('ct').textContent=mmss(s);$('clock').className=!S.go?'stop':low?'low':'';$('tbar').className=low?'low':'';$('tbar').firstElementChild.style.transform=`scaleX(${Math.max(0,S.left/S.total/1000)})`;if(S.go&&s<=10&&s!==ls&&s>0)beep(720,.05,0,'square',.05);ls=s;const m=Math.max(0,Math.ceil(S.ml/1000)),lm=S.mon&&m<=4;$('mv').firstElementChild.textContent=m;$('mv').style.setProperty('--p',Math.max(0,S.ml/S.mv/1000));$('mv').className=lm?'low':S.mon?'':'stop';if(lm&&m!==lms&&m>0)beep(880,.05,0,'square',.05);lms=m}
const setGo=(v,m=v)=>{if(!S)return;S.go=v;S.mon=m;clock()};
function hamleBitti(){if(Q.done)return;beep(300,.25);beep(230,.35,.2);run++;if(!S.exam){if(V[Q.view.t]?.cevap)V[Q.view.t].cevap(Q.view,Q);else if(Q.answer!==undefined)document.querySelector(`#play [data-o="${Q.answer}"]`)?.classList.add('good');else if(Q.view.t==='mem')sirayiGoster()}answer(false,null,1)}
const sirayiGoster=()=>{const b=document.querySelectorAll('.mb');Q.view.seq.forEach((j,i)=>{b[j].textContent=i+1;b[j].style.cssText='font-size:28px;font-weight:800;color:#fff'})};
const EX={ad:'Deneme sınavı',adim:['Bütün oyunlardan karışık sorular gelir.','Her soruyu bir kez cevaplarsın.','Doğrularını sınav bitince görürsün.']};
$('bExam').onclick=()=>{beep(520);const b=bs(me())[gr(me())+'-deneme'],ns=GAMES.length*(O.sinavTek?1:2);askStart(EX,`<span>${ns} soru</span><span class="t">Toplam ${sureYaz(sinavSn(gr(me()))).replace(' dakika',' dk').replace(' saniye',' sn')}</span>${O.sinavSn?'<span class="t">Her soru 30 sn</span>':''}${b?`<span>En iyi: ${b.ok} doğru</span>`:''}`,`<div class="ex"><div class="hoca" style="--w:128px;margin:auto"></div></div>`,exam,home)};
$('bQuit').onclick=()=>{sheet(`<h2>Çıkmak istiyor musun?</h2><p>Bu turdaki puanın silinir.</p><button class="big" id="stay">Oyuna dön</button><button class="big lite" id="leave">Çık</button>`);$('sheet').dataset.lock='1';$('stay').onclick=closeS;$('leave').onclick=()=>{S=null;run++;home()}};
$('bSay').onclick=()=>Q&&say(Q.q);
const PC=['','#e8483f','#2f7de1','#f7b916','#2fa866','#8a56c9'];
const px2=(o,q={})=>`<div class="pxw"><div class="px" style="grid-template-columns:repeat(${o.w},1fr);aspect-ratio:${o.w}/${o.g.length/o.w};${q.edge?'border-bottom:6px solid #f07f1f;padding-bottom:3px':''}">${o.g.map(v=>`<i style="${v?'background:'+(q.colr||PC[v]):''}"></i>`).join('')}</div></div>`;
const grid=(c,n,h)=>`<div class="gridv" data-c="${c}" data-r="${Math.ceil(n/c)}" style="grid-template-columns:repeat(${c},minmax(0,1fr))">${h}</div>`;
const optHTML=(x,Q)=>typeof x==='number'?x:Q.optT==='yazi'?`<span>${esc(x)}</span>`:Q.optT==='html'?x:Q.optT==='poly'?`<img src="${polyImg(x,Q.flat,Q.col)}" alt="">`:Q.optT==='px'?px2(x,Q):tok(x);
const genis=()=>innerWidth/innerHeight>1.12;
function viewHTML(v){const cell=(t,i)=>`<div class="cell ${i===v.miss?'q':''}">${i===v.miss?'?':tok(t)}</div>`;
 if(v.t==='seq')return grid(v.seq.length===5?5:4,v.seq.length,v.seq.map(cell).join(''));
 if(v.t==='mat')return grid(v.n,v.g.length,v.g.map(cell).join(''));
 if(v.t==='eq')return`<div class="eq">${[...v.rows,[v.ask,'?']].map(([a,b],i)=>`<div class="${i===v.rows.length?'last':''}">${a.map(t=>t.s?`<img src="${img(t)}" alt="">`:t).join('')}<span>=</span><span>${b}</span></div>`).join('')}</div>`;
 if(v.t==='mir')return`<div class="mir" style="flex-direction:${v.hor?'column':'row'}"><div>${px2({w:v.w,g:v.g})}</div><div style="${v.hor?'width:115%;height:14px':'align-self:stretch;min-height:110%;width:14px'};flex:none;border-radius:7px;background:linear-gradient(${v.hor?90:0}deg,#7fd6ee,#f2fdff,#7fd6ee);border:2px solid #0b5f73"></div>${v.hor?'':'<div class="cell q" style="width:78px;flex:none">?</div>'}</div>`}
let QA=null,ip=0;
function next(){run++;const G=S.g(S.k);S.cur=G;QA=GEN[G.id](S.d(),S.gr);ip=0;if(S.exam&&!O.sinavSn)S.mv=moveSec(G,S.gr);S.ml=S.mv*1000;ciz(QA.seri?QA.seri[0]:QA)}
function ciz(yeni){Q=yeni;$('fb').hidden=true;$('pip').hidden=!QA.seri;if(QA.seri)$('pip').innerHTML=QA.seri.map((_,i)=>`<i class="${i<ip?'y':i===ip?'c':''}"></i>`).join('');$('q').textContent=Q.q;$('bSay').hidden=!DB.snd;if(!S.exam)$('pts').textContent=S.pts;prog();
 const s=$('stage'),o=$('opts'),v=Q.view;o.className='';o.innerHTML='';const P=V[v.t];$('play').classList.toggle('solo',P?!!(P.solo?.call?P.solo(v):P.solo):v.t==='odd'||v.t==='mem');$('orn').hidden=!P?.orn;if(P?.orn)$('orn').innerHTML=P.orn(v);
 if(P)P.ciz(v,s,o,Q);else if(v.t==='cub')showCubes(v,s);else if(v.t==='odd')s.innerHTML=grid(v.w,v.g.length,v.g.map((t,i)=>`<button class="cell" data-o="${i}" aria-label="${i+1}. kutu">${tok(t)}</button>`).join(''));
 else if(v.t==='mem')memory(v,s,o);else s.innerHTML=viewHTML(v);
 if(Q.options&&!P?.secenekYok)secenek();
 fit();t0=performance.now();const bek=P?!!P.bekle:v.t==='mem';if(!ip||!bek)setGo(!bek||!!S.exam,!bek);if(!S.exam&&S.soru!==Q.q){S.soru=Q.q;say(Q.q)}}
function secenek(){const o=$('opts');{const num=typeof Q.options[0]==='number';o.className=Q.optT==='poly'?'two':Q.optT==='yazi'?'yz '+(Q.dizi||''):Q.sinif||'';o.innerHTML=Q.options.map((x,i)=>`<button class="op ${num?'num':''}" data-o="${i}" aria-label="${num?x:i+1+'. seçenek'}">${optHTML(x,Q)}</button>`).join('')}
 fit()}
/* bekleyen görünümler (izleme, okuma) hazır olunca süreyi başlatır */
const basla=()=>{t0=performance.now();setGo(true)};
/* yazıyı alana sığdır */
function sigdir(g,s){const mx=+g.dataset.sig||30;let f=mx;g.style.fontSize=f+'px';while(f>13&&(g.scrollHeight>s.clientHeight-8||g.scrollWidth>s.clientWidth)){f-=1;g.style.fontSize=f+'px'}}
function fit(){const s=$('stage'),g=s.firstElementChild;if(!g||g.id==='stage3')return;if(g.dataset.sig!==undefined)return sigdir(g,s);if(g.dataset.oran){const c=getComputedStyle(s),r=+g.dataset.oran,w=Math.min(s.clientWidth-parseFloat(c.paddingLeft)-parseFloat(c.paddingRight),(s.clientHeight-parseFloat(c.paddingTop)-parseFloat(c.paddingBottom))*r);g.style.width=w+'px';g.style.height=w/r+'px';return}const cs=getComputedStyle(s),w=s.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight),h=s.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom),q=g.matches('.gridv')?g:g.querySelector('.gridv');
 if(q){const c=+q.dataset.c,r=+q.dataset.r,mem=g!==q,W=mem?w*.86:w,Hx=mem?h*.94:h;q.style.width=Math.max(110,Math.min(W,Hx*c/r,c*(genis()?150:118)))+'px'}
 else{g.style.zoom=1;g.style.zoom=Math.min(h/g.offsetHeight,w/g.offsetWidth,genis()?1.8:1.35)*.97}}
new ResizeObserver(()=>{if(S&&!$('play').hidden)fit()}).observe($('stage'));
const pick=e=>{const b=e.target.closest('[data-o]');if(b&&S&&$('fb').hidden&&!Q.done&&Q.answer!==undefined&&!b.disabled){const i=+b.dataset.o,ok=i===Q.answer;if(!S.exam){document.querySelectorAll(`#play [data-o="${Q.answer}"]`).forEach(e=>e.classList.add('good'));if(!ok)b.classList.add('bad')}answer(ok,b)}};
$('opts').onclick=pick;$('stage').onclick=pick;
function memory(v,s,o){const id=run;s.innerHTML=`<div class="mem">${grid(v.w,v.w*v.w,[...Array(v.w*v.w)].map((_,i)=>`<button class="mb" data-m="${i}" aria-label="${i+1}. taş"></button>`).join(''))}</div>`;o.innerHTML='<p class="msg" id="mm">İyi izle…</p>';const b=[...s.querySelectorAll('.mb')];let k=0,on=false;
 (async()=>{await wait(900);for(const i of v.seq){if(id!==run)return;b[i].classList.add('on');beep(330+i*32,.25);await wait(v.ms);b[i].classList.remove('on');await wait(180)}if(id!==run)return;on=true;t0=performance.now();setGo(true);$('mm').textContent=SOZ.sira;say(SOZ.sira)})();
 s.querySelector('.gridv').onclick=async e=>{const c=e.target.closest('[data-m]');if(!c||!on||id!==run)return;const i=+c.dataset.m;if(i===v.seq[k]){beep(330+i*32,.2);c.classList.add('on');k++;$('mm').textContent=`${k} / ${v.seq.length}`;setTimeout(()=>c.classList.remove('on'),260);if(k===v.seq.length){on=false;answer(true,c)}}else{on=false;c.classList.add('x');if(!S.exam)sirayiGoster();answer(false,c)}}}
function prog(){$('prog').innerHTML=[...Array(S.n)].map((_,i)=>`<i class="${i<S.res.length?(S.exam?'c':S.res[i].ok?'y':'n'):i===S.k?'c':''}"></i>`).join('')}
function answer(ok,el,gec){Q.done=1;if(ok&&QA.seri&&ip<QA.seri.length-1){ip++;beep(620+ip*90,.1);const id=run;setTimeout(()=>{if(S&&id===run){run++;ciz(QA.seri[ip])}},S.exam?120:260);return}const sec=(performance.now()-t0)/1000,add=ok?100+Math.max(0,Math.round(50-sec*2)):0;S.res.push({id:S.cur.id,ok});S.pts+=add;hush();
 if(S.exam){S.mon=false;if(!gec)beep(480);const id=run;setTimeout(()=>{if(S&&id===run)step()},350);return}
 setGo(false);prog();$('pts').textContent=S.pts;const soz=gec?SOZ.sure:one(ok?OV:TE);if(!gec)ok?good():bad();ok?say(soz):say(soz,Q.ses||(KOD==='b'?Q.why:''));if(ok&&el){const r=el.getBoundingClientRect();burst(46,(r.left+r.width/2)/innerWidth,(r.top+r.height/2)/innerHeight)}if(Q.view.t==='cub')free=true;
 const p=$('fbT');p.innerHTML='<b></b>';p.firstChild.textContent=ok?soz+' +'+add:gec?'Bu soru için süre doldu':soz;p.append((Q.why||'')+(Q.view.t==='cub'?' Çevirip bakabilirsin.':''));$('fb').hidden=false;$('bNext').focus({preventScroll:true})}
function step(){S.k++;S.k<S.n?next():finish()}$('bNext').onclick=()=>{beep(520,.08);step()};
function finish(){run++;$('fb').hidden=true;const s=S;S=null;const ok=s.res.filter(r=>r.ok).length,p=me(),st=ok>=s.n*.95?3:ok>=s.n*.75?2:ok>=s.n*.6?1:0,k=s.exam?gr(p)+'-deneme':bk(s.g().id,s.l),old=bs(p)[k];
 const rec=!old||s.pts>old.pts;p[BK][k]={pts:Math.max(s.pts,old?.pts||0),st:Math.max(st,old?.st||0),ok:Math.max(ok,old?.ok||0)};save();home();if(st){good();burst(120,.5,.35)}const sn=yolla(p);say(s.exam?SOZ.sinav:s.late&&!st?SOZ.sure:SOZ['y'+st]);
 const br=s.exam?`<div class="bars">${GAMES.map(G=>{const r=s.res.filter(x=>x.id===G.id),y=r.filter(x=>x.ok).length,c=O.sinavTek?1:2;return`<div><span>${G.ad}</span><u><i style="width:${y/c*100}%"></i></u><span>${y}/${c}</span></div>`}).join('')}</div>`:'';
 const up=!s.exam&&s.l<5&&starsOf(s.g().id,s.l)>0,sure=s.late?`Süre doldu, ${s.n} sorudan ${s.res.length} tanesine yetiştin.`:`Kalan süre: ${sureYaz(Math.ceil(s.left/1000))||'0 saniye'}.`;
 sheet(`<div class="hoca b" style="--w:${s.exam?96:140}px"></div><div class="stars" aria-label="${st} yıldız">${'★'.repeat(st)}<i>${'★'.repeat(3-st)}</i></div><h2 style="text-align:center">${s.n} soruda ${ok} doğru</h2><p style="text-align:center">${s.pts} puan${rec&&old?', yeni rekorun!':'.'} ${sure}</p>${s.wpm?.length?`<p class="hiz">Okuma hızın: dakikada <b>${Math.round(s.wpm.reduce((a,b)=>a+b)/s.wpm.length)}</b> kelime</p>`:''}<p class="hedef" id="hd" hidden></p>${br}${up?'<button class="big" id="nx">Sonraki seviye</button>':''}<button class="big ${up?'lite':''}" id="ag">Tekrar oyna</button><button class="big lite" id="yz">Yarışa bak</button><button class="big lite" data-x>${O.don||'Adalara dön'}</button>`);$('yz').onclick=board;
 sn.then(d=>{const h=$('hd');if(d?.ok&&h&&hedef(d)){h.innerHTML=hedef(d);h.hidden=false}});$('sheet').dataset.lock='1';if(up)$('nx').onclick=()=>intro(s.i,s.l+1);$('ag').onclick=()=>s.exam?$('bExam').onclick():intro(s.i,s.l)}
window.ZEKA=Object.assign(window.ZEKA||{},{V,qa:()=>QA,bot:()=>{const v=Q.view;if(V[v.t])V[v.t].bot(v,Q);else if(v.t==='mem')v.seq.forEach(i=>document.querySelector(`#stage [data-m="${i}"]`).click());else document.querySelector(`#play [data-o="${Q.answer}"]`)?.click()},answer:(...a)=>answer(...a),sesler:()=>{const s=new Set([...OV,...TE,...Object.values(SOZ),giris(EX),...GAMES.map(giris)]);for(const G of GAMES)for(let c=MIN;c<=MAX;c++)for(let l=1;l<6;l++)for(let i=0;i<(KOD==='b'?60:12);i++){const a=GEN[G.id](O.zor(c,l),c);for(const q of a.seri||[a]){s.add(q.q);if(KOD==='b')s.add(q.ses||q.why);else if(q.ses)s.add(q.ses)}}return[...s]},SES,start,q:()=>Q,s:()=>S,D,levels,intro,fly,skip:()=>{run++;$('count').hidden=true;next()}});
O.kur?.({X,$,esc,D,S:()=>S,Q:()=>Q,run:()=>run,wait,beep,good,bad,say,SOZ,setGo,basla,answer,img,tok,snap,secenek,ts,fit,still,genis,exam:()=>!!S?.exam,HEX,yaz:t=>{$('q').textContent=t}});
err.hidden=true;home();if(KAPI&&!me())say(SOZ.sel);document.fonts?.ready.then(()=>{for(const l of $('labels').children)l.w=0})}
if(!window.THREE||!window.Dunya)err.textContent='3D dosyası yüklenemedi. İnternet bağlantını kontrol edip sayfayı yenile.';
else{const ac_=()=>{try{boot()}catch(e){console.error(e);err.hidden=false;err.textContent='Bu cihazda 3D görüntü açılamadı. Başka bir tarayıcıyla dene.'}};
/* 3D yazılar doğru yazı tipiyle çizilsin diye önce onu bekle */
Promise.race([document.fonts?.load?document.fonts.load('800 40px "Baloo 2"','AİŞ1'):0,new Promise(r=>setTimeout(r,1800))]).catch(()=>0).then(ac_)}
}
