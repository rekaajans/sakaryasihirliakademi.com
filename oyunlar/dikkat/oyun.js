/* Dikkat Galaksisi ayarları. Üçüncü sayı: soru başına en fazla saniye */
{const KAT=[0,1.35,1.2,1.1,1,1,.95,.9,.9];
const GAMES=[
['fark','Farkı Bul',26,['İki resme de iyice bak.','Birinde tek bir şey farklı.','Farklı olan yere dokun.']],
['sayi','Sayı Avı',30,['Tablodaki sayılara bak.','Sıradaki sayıyı gözünle ara.','Sırayı bozmadan dokun.']],
['hedef','Hedefi Yakala',26,['Üstteki örneğe bak.','Tabloda aynısı olanları bul.','Hepsine dokun, hiçbirini kaçırma.']],
['durgec','Dur Geç',26,['Önce kuralı aklında tut.','Doğru şekil gelince hızlıca dokun.','Yanlış şekil gelince bekle, dokunma.']],
['renk','Renk Oyunu',22,['Soruyu dikkatle dinle.','İlk gördüğüne aldanma.','Soruda istenen cevabı seç.']],
['golge','Gölge Bul',18,['Renkli resme bak.','Kenarlarını ve yönünü incele.','Aynı şeklin gölgesini seç.']],
['labirent','Labirent',34,['Roketi ve gezegeni bul.','Önce yolu gözünle takip et.','Roketi parmağınla gezegene sürükle.']],
['dizi','Sıra Bende',26,['Gelen resimleri izle.','Sırasını aklında tut.','Sonra söylenen sırayla dokun.']],
['kural','Kural Değişti',26,['Önce üstteki kuralı oku.','Ortadaki karta bak.','Kurala uyan kartı seç. Kural her kartta değişebilir.']]].map(([id,ad,sn,adim])=>({id,ad,sn,adim}));
window.OYUN={kod:'d',ad:'Dikkat Galaksisi',best:'bestD',gk:'gD',sinif:[1,8],GAMES,GEN:DK,V:GORUNUM.V,zor:(g,l)=>Math.max(1,Math.min(16,Math.round((g-1)*1.55+l))),mood:g=>g<=2?0:g<=5?1:2,
hamle:(G,g)=>G.id==='labirent'?28+g*4:Math.round(G.sn*KAT[g]),tanit:'Dokuz gezegen, dokuz dikkat oyunu. Önce kendine bir takma ad seç.',git:'Uzaya çık',don:'Gezegenlere dön',yaris:'Dikkat yarışı',
soz:{sel:'Dikkat Galaksisi\'ne hoş geldin! Bir gezegen seç ve oyuna başla.',ters:'Şimdi sondan başa doğru dokun!'},kur:c=>Object.assign(GORUNUM.M,c)}}
