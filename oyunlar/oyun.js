/* Oyunlar giriş sayfası ayarları */
{const KP=[['bilsem','Bilsem','<em>Zekâ Adaları, </em>1-3. sınıf','best','#1a7f96'],['dikkat','Dikkat','<em>Dikkat Galaksisi, </em>1-8. sınıf','bestD','#6b3fc4'],['okuma','Okuma','<em>Kitap Diyarı, </em>1-8. sınıf','bestO','#c2391f']],top=(p,k)=>Object.values(p?.[k]||{}).reduce((a,b)=>a+b.pts,0);let c;
window.OYUN={kod:'h',kapi:3,kok:'bilsem/',ad:'Eğitici Oyunlar',best:'best',gk:'grade',sinif:[1,8],GAMES:[...KP.map(([id,ad])=>({id,ad,sn:20,adim:[]})),{id:'hoca',ad:'',sn:20,adim:[]}],GEN:{},zor:()=>1,hamle:()=>20,
mood:()=>{const s=new Date().getHours();return s>=6&&s<17?0:s>=17&&s<20?1:2},toplam:p=>KP.reduce((a,k)=>a+top(p,k[3]),0),
tanit:'Bir takma ad seç. Bütün oyunlarda aynı adla yarışırsın.',git:'Kapılara git',yaris:'Genel yarış',not:"MEB'in resmî uygulaması değildir.",
soz:{sel:'Merhaba! Üç sihirli kapımız var. Hangisinden girelim?'},
etiket:p=>KP.map(([id,ad,al,k,r],i)=>`<a class="isl kapi" data-i="${i}" href="${id}/" style="--k:${r}"><b>${ad}</b><span>${al}</span><i>${top(p,k)?top(p,k)+' puan':'9 oyun'}</i></a>`).join(''),
git2(i){document.getElementById('perde').classList.add('ac');setTimeout(()=>location.href=KP[i][0]+'/',400)},
kur(x){c=x;const h=x.$('home');h.insertAdjacentHTML('beforeend','<h1 id="balon">Hangi kapıdan girelim?<small>Kapıya dokun, oyunlar başlasın.</small></h1>');document.getElementById('app').insertAdjacentHTML('beforeend','<div id="perde"></div>');addEventListener('pageshow',e=>{if(e.persisted)location.reload()})}}}
