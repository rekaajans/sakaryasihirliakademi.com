/* Zekâ Adaları ayarları */
{/* sn: soru başına saniye (3. sınıf). Küçük sınıflara daha fazla süre verilir. */
const GAMES=[
['oruntu','Örüntü',18,['Sıraya soldan sağa bak.','Nasıl devam ettiğini bul.','Soru işaretinin yerine gelecek kartı seç.']],
['matris','Matris',22,['Tablonun satırlarına ve sütunlarına bak.','Gizli kuralı bul.','Boş kutuya uyan kartı seç.']],
['kup','Küp Sayma',22,['Küp kulesine dikkatle bak.','Altta kalan küpleri de say.','Doğru sayıya dokun.']],
['dondur','Döndürme',25,['Büyük şekle iyice bak.','Onu kafanda çevir.','Aynı şeklin dönmüş hâlini seç.']],
['gorunum','Görünüm',25,['Küp kulesine iyice bak.','Soruda söylenen yönden baktığını hayal et.','Oradan nasıl görünürse onu seç.']],
['ayna','Ayna',20,['Resme ve aynaya bak.','Resmin aynadaki hâlini düşün.','Doğru yansımayı seç.']],
['hafiza','Hafıza',15,['Yanan taşları izle.','Sırasını aklında tut.','Sıra sana gelince aynı sırayla dokun.']],
['dikkat','Dikkat',12,['Bütün kutulara bak.','Bir tanesi diğerlerinden farklı.','Farklı olana dokun.']],
['sifre','Şifre',25,['Her şekil gizli bir sayı.','İşlemlerden sayıları bul.','Soru işaretinin kaç olduğunu seç.']]].map(([id,ad,sn,adim])=>({id,ad,sn,adim}));
const KAT=[0,1.3,1.15,1];
window.OYUN={kod:'b',ad:'Zekâ Adaları',best:'best',gk:'grade',sinif:[1,3],GAMES,GEN,zor:(g,l)=>(g-1)*2+l,mood:g=>g-1,
hamle:(G,g)=>Math.round(G.sn*KAT[g]*.6),sure:(G,g)=>Math.round(G.sn*KAT[g]*4/15)*15,sinavSn:450,
tanit:'Dokuz ada, dokuz zekâ oyunu. Önce kendine bir takma ad seç.',not:"MEB'in resmî uygulaması değildir."}}
