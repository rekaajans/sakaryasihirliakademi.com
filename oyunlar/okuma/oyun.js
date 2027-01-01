/* Kitap Diyarı ayarları. Üçüncü sayı: soru başına en fazla saniye */
{const KAT=[0,1.35,1.2,1.1,1,1,.95,.95,.9];
const GAMES=[
['harf','Harf Avı',28,['Üstteki örneğe bak.','Tabloda aynısı olanları bul.','Benzerlerine aldanma, hepsine dokun.']],
['hece','Hece Treni',28,['İpucunu oku.','Hecelere sırayla dokun.','Kelimeyi doğru kur.']],
['kelime','Kelime Avı',36,['Aranan kelimeye bak.','Harflerin arasında onu bul.','Parmağını ilk harften son harfe sürükle.']],
['flas','Şimşek Kelime',14,['Gözünü ortadaki noktaya dik.','Yazı bir an görünüp kaybolur.','Hangi yazıyı gördüğünü seç.']],
['goz','Göz Takibi',20,['Yıldızı yalnızca gözünle takip et.','Durduğu yerlerdeki yazıları oku.','Hepsini birleştir, doğru olanı seç.']],
['anlam','Eş ve Zıt',22,['Ortadaki kelimeyi oku.','Eş mi, zıt mı sorulduğuna bak.','Doğru kelimeyi seç.']],
['cumle','Cümle Kur',30,['Karışık kelimeleri oku.','Büyük harfle başlayanı ilk sıraya koy.','Kelimelere sırayla dokun, cümleyi kur.']],
['eksik','Eksik Kelime',24,['Cümleyi baştan sona oku.','Boşluğa ne gelebileceğini düşün.','En uygun kelimeyi seç.']],
['anla','Oku Anla',60,['Metni dikkatle oku.','Bitince Okudum düğmesine bas.','Soruyu cevapla. İstersen metne geri dön.']]].map(([id,ad,sn,adim])=>({id,ad,sn,adim}));
GAMES[8].n=5;
window.OYUN={kod:'o',ad:'Kitap Diyarı',best:'bestO',gk:'gO',sinif:[1,8],GAMES,GEN:OK,V:GORUNUM.V,zor:(g,l)=>Math.max(1,Math.min(16,Math.round((g-1)*1.55+l))),mood:g=>g<=2?0:g<=5?1:2,
hamle:(G,g)=>G.id==='anla'?[0,60,55,65,60,80,75,85,80][g]:G.id==='cumle'?Math.round(30*KAT[g]+g*1.5):Math.round(G.sn*KAT[g]),tanit:'Dokuz kitap, dokuz okuma oyunu. Önce kendine bir takma ad seç.',git:'Kitabı aç',don:'Kitaplara dön',yaris:'Okuma yarışı',
soz:{sel:'Kitap Diyarı\'na hoş geldin! Bir kitap seç ve oyuna başla.'},kur:c=>Object.assign(GORUNUM.M,c)}}
