/* Kitap Diyarı kelime ve metin bankası. Bütün metinler bu oyun için özgün yazıldı.
   Kuşaklar: 0 = 1-2. sınıf, 1 = 3-4. sınıf, 2 = 5-6. sınıf, 3 = 7-8. sınıf */
const M_=s=>s.trim().split('\n').map(x=>x.trim()).filter(Boolean);
/* kelime:ipucu */
const KEL=[`kapı:Odaya girerken açarsın.
kedi:Miyav der, süt sever.
masa:Üstünde yemek yersin.
araba:Dört tekerleği vardır, yolda gider.
elma:Ağaçta yetişen yuvarlak bir meyve.
balık:Suda yüzer, pulları vardır.
kitap:İçinde hikâyeler vardır, sayfa sayfa okursun.
güneş:Gündüz gökyüzünde parlar, bizi ısıtır.
yağmur:Buluttan damla damla yağar.
çiçek:Arılar üstüne konar, güzel kokar.
okul:Öğretmenin ve arkadaşların oradadır.
kalem:Onunla yazı yazarsın.
silgi:Yanlış yazınca kullanırsın.
çorap:Ayakkabıdan önce giyersin.
şemsiye:Yağmur yağınca açarsın.
bisiklet:İki tekerleği ve iki pedalı vardır.
tavşan:Uzun kulaklıdır, zıplar, havuç sever.
kelebek:Renkli kanatlarıyla çiçekten çiçeğe uçar.
yumurta:Tavuk yumurtlar, kahvaltıda yersin.
karpuz:Dışı yeşil, içi kırmızı bir yaz meyvesi.
pencere:Camı vardır, dışarıya oradan bakarsın.
doktor:Hastalanınca ona gidersin.
bardak:İçine su koyup içersin.
kaşık:Çorbayı onunla içersin.
uçak:Gökyüzünde yolcu taşır.
ayakkabı:Dışarı çıkarken ayağına giyersin.`,
`öğretmen:Sınıfta ders anlatır.
kütüphane:Kitap ödünç aldığın sessiz yer.
merdiven:Üst kata basamak basamak onunla çıkarsın.
televizyon:Evde film ve haber izlediğin araç.
buzdolabı:Yiyecekleri soğuk tutar.
karınca:Küçücüktür ama çok çalışkandır.
kaplumbağa:Evini sırtında taşır, yavaş yürür.
patates:Toprağın altında yetişir, kızartması çok sevilir.
çikolata:Kakaodan yapılan tatlı.
makarna:Suda haşlanır, sosla yenir.
salıncak:Parkta ileri geri sallanırsın.
gökkuşağı:Yağmurdan sonra çıkan yedi renkli kuşak.
itfaiye:Yangın çıkınca hemen gelir.
dondurma:Külahta yenen soğuk tatlı.
cumartesi:Cumadan sonraki gün.
eczane:İlaçların satıldığı yer.
postacı:Mektupları kapına getirir.
fotoğraf:Makineyle çekilen resim.
pijama:Uyumadan önce giyersin.
sandalye:Üstüne oturulur, dört ayağı ve arkalığı vardır.
mandalina:Kabuğu elle soyulan turuncu kış meyvesi.
papatya:Sarı göbekli, beyaz yapraklı çiçek.
penguen:Uçamaz ama çok iyi yüzen siyah beyaz kuş.
uğurböceği:Kırmızı üstüne siyah benekli minik böcek.
tornavida:Vidaları sıkan ve söken alet.
bilgisayar:Ekranı, klavyesi ve faresi vardır.`,
`arkeolog:Toprak altındaki eski eserleri kazıp inceleyen bilim insanı.
pusula:İğnesi hep kuzeyi gösteren yön bulma aracı.
yanardağ:Ağzından lav püskürten dağ.
mikroskop:Gözle görülemeyecek kadar küçük şeyleri büyüten araç.
belediye:Şehrin yol, park ve temizlik işlerini yürüten kurum.
demokrasi:Halkın kendi yöneticilerini seçtiği yönetim biçimi.
cumhuriyet:29 Ekim'de kutladığımız yönetim biçimi.
fotosentez:Bitkilerin güneş ışığıyla besin üretmesi.
coğrafya:Yeryüzünü, iklimleri ve ülkeleri inceleyen bilim.
atmosfer:Dünyayı saran hava tabakası.
olimpiyat:Dört yılda bir yapılan büyük spor yarışmaları.
imparator:Geniş toprakları yöneten hükümdar.
kahraman:Zor anda cesaretiyle öne çıkan kişi.
dayanışma:İnsanların zor zamanda birbirine destek olması.
hoşgörü:Farklı düşünenlere anlayışla yaklaşma.
tiyatro:Oyuncuların sahnede canlı oynadığı sanat.
senaryo:Filmin yazılı hâli.
kuraklık:Uzun süre yağmur yağmaması.
misafirperver:Konuklarını güler yüzle ağırlayan.
teleferik:Dağa havada asılı kabinle çıkaran taşıt.
ansiklopedi:Pek çok konuda bilgi veren kalın başvuru kitabı.
termometre:Sıcaklığı ölçen araç.
denizaltı:Suyun altında yol alan gemi.
göçebe:Sürekli bir yerde yaşamayan, yer değiştiren.
takvim:Günleri ve ayları gösterir.
müzisyen:Çalgı çalan ya da şarkı söyleyen sanatçı.`,
`sürdürülebilir:Kaynakları tüketmeden uzun süre devam edebilen.
girişimcilik:Yeni bir iş kurmak için risk alıp harekete geçme.
otobiyografi:Kişinin kendi hayatını anlattığı eser.
alçakgönüllü:Başarılarıyla övünmeyen.
teknoloji:Bilimin günlük hayatta araç ve yönteme dönüşmesi.
biyoçeşitlilik:Bir bölgedeki canlı türlerinin zenginliği.
özgüven:Kişinin kendi gücüne inanması.
sorumluluk:Üstüne düşen görevi yerine getirme bilinci.
yerçekimi:Elmayı daldan yere düşüren kuvvet.
bağışıklık:Vücudun hastalıklara karşı savunması.
karşılaştırma:İki şeyin benzer ve farklı yönlerini ortaya koyma.
arabuluculuk:Anlaşamayan iki taraf arasında uzlaşma sağlama işi.
ekosistem:Canlıların ve cansız çevrenin birlikte oluşturduğu düzen.
mübalağa:Bir şeyi olduğundan çok daha büyük anlatma sanatı.
empati:Kendini karşındakinin yerine koyma.
hayalperest:Gerçeklerden çok düşlerle yaşayan.
önyargı:Tanımadan, bilmeden verilen peşin karar.
medeniyet:Bir toplumun bilim, sanat ve yaşayış düzeyi.
hipotez:Deneyle sınanmayı bekleyen bilimsel tahmin.
mücadele:Bir amaca ulaşmak için zorluklara karşı çabalama.
yenilenebilir:Rüzgâr ve güneş gibi, kullandıkça bitmeyen enerjinin niteliği.
gözlemevi:Yıldızların teleskopla incelendiği yer.
paragraf:Bir düşünceyi anlatan cümleler topluluğu.
koordinat:Haritada bir noktanın yerini gösteren sayılar.
laboratuvar:Deneylerin yapıldığı özel oda.
kronoloji:Olayların zaman sırasına göre dizilişi.`].map(b=>M_(b).map(x=>{const i=x.indexOf(':');return[x.slice(0,i),x.slice(i+1)]}));
/* birbirine benzeyen kelimeler */
const BENZER=[`masa kasa tasa yasa|bal dal sal kal|kar kır kor kur|taş kaş baş yaş|kaz yaz saz naz|çiçek böcek köpek ipek|sarı darı yarı arı|yol kol bol sol|kuş tuş duş koş|diz biz siz giz|kale kalem kalıp kalın|top tüp tip tap|süt süs sür düş|ay al at aş|göl gül gel gol|okul oyun okur olur`,
`kaşık kazık kayık kasık|bakır bakar bakım bakış|sabun sabır sabah saban|kanat kanal kanca kanıt|yorgun durgun dargın kırgın|çakıl çakal çatal çatı|gezgin bezgin dizgin azgın|bilgi silgi ilgi vergi|kartal kantar kantin karton|bıçak kaçak tabak kabak|yazar pazar nazar mezar|koyun boyun oyun soyun|damla damga dalga dargın|kovan kovun koyun kavun|çanta çalgı çadır çatı|toprak yaprak tokmak toplam`,
`değişik değişim değişken değerli|görev görüş görgü gönül|başarı başarılı başarısız başvuru|korkuluk korkusuz koruluk korkunç|kararlı kararsız karanlık karalı|önlem önem önlük öncü|yardım yargı yarım yarış|üretim yönetim öğretim eğitim|sergi sevgi saygı vergi|akım akın akıl akış|birikim bilişim birleşim bitişim|savunma savurma savrulma savaşma|gözlem gözlük gözcü gözde|kavuşma karışma kapışma kaynaşma`,
`kavram kavrama kavrayış kavşak|etkin etken etkili etkisiz|ilke ilkel ilkeli ülke|olgu olgun olay oluş|yansıma yanılma yanıltma yansıtma|özgü özgün özgür özge|varsayım varlık varış varoluş|geçirgen geçerli geçersiz geçici|öznel özel özet özne|nesne nesnel nesil nesir|çözümleme çözülme çözünme çözüm|bağlantı bağıntı bağlam bağlaç|algı alıntı akıntı alındı|tasarım tasarı tasarruf tasavvur`].map(b=>b.split('|').map(x=>x.split(' ')));
/* eş ve zıt anlam çiftleri */
const cift=s=>s.split(',').map(x=>x.trim().split(':'));
const ES=[`siyah:kara,beyaz:ak,yürek:kalp,öğrenci:talebe,cevap:yanıt,soru:sual,misafir:konuk,hediye:armağan,doktor:hekim,yaşlı:ihtiyar,sene:yıl,kelime:sözcük,isim:ad,fakir:yoksul,zengin:varlıklı,kırmızı:al,okul:mektep,rüzgâr:yel`,
`anı:hatıra,barış:sulh,savaş:harp,bellek:hafıza,vatan:yurt,millet:ulus,özgürlük:hürriyet,görev:vazife,deneyim:tecrübe,mutlu:mesut,öğretmen:muallim,sağlık:sıhhat,zaman:vakit,kuvvet:güç,önder:lider,doğa:tabiat,düş:rüya,sınav:imtihan,ödül:mükâfat,güz:sonbahar,cümle:tümce`,
`olanak:imkân,koşul:şart,amaç:gaye,neden:sebep,sonuç:netice,özen:itina,belge:vesika,uygarlık:medeniyet,kanıt:delil,ivedi:acil,öykü:hikâye,eser:yapıt,yöntem:metot,kural:kaide,istek:arzu,yetenek:kabiliyet,gereksinim:ihtiyaç,kuşku:şüphe,değerli:kıymetli,evren:kâinat,ilginç:enteresan,sade:yalın`,
`eleştiri:tenkit,kavram:mefhum,ayrıntı:detay,özgün:orijinal,nesnel:objektif,öznel:sübjektif,anlatım:ifade,varsayım:faraziye,etki:tesir,çağdaş:modern,söylev:nutuk,erdem:fazilet,ödün:taviz,içtenlik:samimiyet,duyarlı:hassas,sav:iddia,bağımsızlık:istiklal,karmaşık:kompleks,saygınlık:itibar,yazın:edebiyat,ortalama:vasat`].map(cift);
const ZIT=[`büyük:küçük,uzun:kısa,sıcak:soğuk,açık:kapalı,gece:gündüz,siyah:beyaz,hızlı:yavaş,ağır:hafif,dolu:boş,temiz:kirli,güzel:çirkin,iyi:kötü,yakın:uzak,ıslak:kuru,kalın:ince,eski:yeni,genç:yaşlı,erken:geç,gelmek:gitmek,gülmek:ağlamak`,
`cesur:korkak,cömert:cimri,çalışkan:tembel,alçak:yüksek,acemi:usta,kolay:zor,doğru:yanlış,zengin:fakir,geniş:dar,sert:yumuşak,taze:bayat,aşağı:yukarı,ileri:geri,barış:savaş,başlangıç:bitiş,neşeli:üzgün,kalabalık:tenha,almak:vermek,inmek:çıkmak,hatırlamak:unutmak`,
`üretim:tüketim,olumlu:olumsuz,somut:soyut,ilkel:gelişmiş,genel:özel,gerçek:hayal,kazanç:kayıp,dost:düşman,artmak:azalmak,bencil:özverili,bolluk:kıtlık,seyrek:sık,kabul:ret,yapay:doğal,mağlup:galip,özgür:tutsak,güçlü:zayıf,berrak:bulanık,kibirli:alçakgönüllü`,
`nicel:nitel,iyimser:kötümser,nesnel:öznel,etken:edilgen,esnek:katı,geçici:kalıcı,aydınlık:karanlık,ödül:ceza,yerel:evrensel,hantal:çevik,savurgan:tutumlu,gerileme:ilerleme,isteksiz:hevesli,belirgin:belirsiz,kuşkulu:kesin,birleşmek:ayrılmak,yükselmek:alçalmak,sıradan:olağanüstü`].map(cift);
/* cümle kurma: parçalar / ile ayrılır, kabul edilen başka sıralar | ile yazılır */
const CUMLE=[`Kedi/sütü/içti.
Annem/bana/masal/okudu.
Küçük/kuş/yuvasına/uçtu.
Bugün/hava/çok/güzel.
Babam/pazardan/elma/aldı.
Ayşe'nin/kırmızı/topu/kayboldu.
Köpek/bahçede/kemik/buldu.
Yarın/okula/erken/gideceğim.|Yarın/erken/okula/gideceğim.
Bebek/beşikte/mışıl mışıl/uyuyor.
Dedem/bana/uçurtma/yaptı.
Arılar/çiçeklerden/bal/toplar.
Sınıfın/penceresi/açık/kalmış.
Tavşan/büyük/havucu/yedi.
Kardeşim/dişlerini/iyice/fırçaladı.
Yağmur/yağınca/toprak/ıslandı.
Minik/karınca/buğday/taşıyor.`,
`Yaşlı/çınar ağacının/gölgesinde/dinlendik.
Kütüphaneden/aldığım/kitabı/bir günde/bitirdim.
Sınıfça/hazırladığımız/oyunu/velilere/sergiledik.
Kar/yağdığı için/okullar/iki gün/tatil edildi.
Kaptan/fırtınayı/görünce/gemiyi/limana/çevirdi.
Ödevini/bitiren/çocuklar/bahçeye/çıktı.
Dedemin/eski/saati/hâlâ/çalışıyor.
Kaybolan/köpeğimizi/komşumuzun/bahçesinde/bulduk.
Annemin/yaptığı/kurabiyelerin/kokusu/eve/yayıldı.
Trenin/penceresinden/karlı/dağları/izledik.
Arkadaşımın/doğum gününe/kendi/yaptığım/resmi/götürdüm.
Güneş/batınca/ateş böcekleri/ortaya/çıktı.
Dişlerimizi/günde/en az/iki kez/fırçalamalıyız.
Müzedeki/dinozor/iskeleti/hepimizi/şaşırttı.
Balıkçılar/ağlarını/toplayıp/kıyıya/döndü.
Yeni/ektiğimiz/fidanlara/her akşam/su veriyoruz.`,
`Bilim insanları/yıllar süren/araştırmanın/sonucunu/dün/açıkladı.|Bilim insanları/dün/yıllar süren/araştırmanın/sonucunu/açıkladı.
Çevremizi/korumak için/küçük/adımlar/bile/önemlidir.
Yağmur/ormanları/binlerce/canlı türüne/ev sahipliği/yapar.
Zor/bir problemi/çözmenin/yolu/onu/parçalara/ayırmaktır.
Haritası/olmayan/gezginler/yönlerini/yıldızlara bakarak/bulurdu.|Haritası/olmayan/gezginler/yıldızlara bakarak/yönlerini/bulurdu.
Takımımız/son dakikada/attığı/golle/maçı/kazandı.
Eski/köprünün/taşları/nehrin/sesini/yüzyıllardır/dinliyor.|Eski/köprünün/taşları/yüzyıllardır/nehrin/sesini/dinliyor.
Kitap okuyan/insanlar/kendilerini/daha kolay/ifade eder.
Deprem/çantasını/kapının/yakınına/koymak/gerekir.
Göçmen/kuşlar/sonbaharda/sıcak/ülkelere/uçar.
Suyun/donarken/genleşmesi/kayaları/bile/çatlatabilir.
Ressam/tablosunu/bitirmeden/kimseye/göstermek/istemedi.
Doğru/soruyu/sormak/cevabı/bulmanın/yarısıdır.
Arıların/yok olması/bütün/canlıları/etkiler.`,
`Eleştirel/düşünen/insan/duyduğu/her bilgiyi/kaynağından/sorgular.
Yazar/kahramanının/iç dünyasını/uzun/betimlemelerle/yansıtmış.|Yazar/uzun/betimlemelerle/kahramanının/iç dünyasını/yansıtmış.
Başarının/sırrı/düştükten/sonra/yeniden/ayağa kalkabilmektir.
İklim/değişikliğinin/etkileri/her geçen yıl/daha belirgin/hâle geliyor.
Bir dili/öğrenmek/yeni/bir dünyanın/kapısını/aralamaktır.
Teknolojiyi/bilinçli/kullanmak/ona/bağımlı/olmamak/demektir.
Sanat/insanın/kelimelerle/anlatamadığını/anlatma/çabasıdır.
Geçmişini/bilmeyen/toplumlar/geleceğini/kurmakta/zorlanır.
Empati/kurabilen/kişiler/anlaşmazlıkları/daha kolay/çözer.
Bilimsel/bir iddianın/değeri/sınanabilir/olmasından/gelir.
Okuduğumuz/her kitap/fark ettirmeden/bir parçamızı/değiştirir.|Okuduğumuz/her kitap/bir parçamızı/fark ettirmeden/değiştirir.
Şehirleri/güzelleştiren/yalnızca/binaları değil/insanlarıdır.`].map(b=>M_(b).map(x=>x.split('|').map(y=>y.split('/'))));
/* eksik kelime: cümle|doğru|yanlışlar */
const EKSIK=[`Üşüyünce ___ giyerim.|kazak|mayo|terlik|gözlük
Kuşlar gökyüzünde ___.|uçar|yüzer|yazar|okur
Gece olunca ___ görünür.|yıldızlar|güneş|gökkuşağı|gölge
Dişlerimi ___ ile fırçalarım.|macun|sabun|kalem|kaşık
Balık ___ yaşar.|suda|ağaçta|çölde|yuvada
Arı bize ___ verir.|bal|süt|yün|yumurta
Kar yağınca kardan ___ yaptık.|adam|ağaç|kitap|elma
Çok yorulan Ali erkenden ___.|uyudu|koştu|bağırdı|zıpladı
Yemekten önce ellerimizi ___.|yıkarız|kırarız|boyarız|saklarız
Kırmızı ışıkta ___.|dururuz|koşarız|geçeriz|uyuruz
Bebek acıkınca ___.|ağladı|okudu|yazdı|sürdü
İlkbaharda ağaçlar ___ açar.|çiçek|kapı|kitap|şemsiye
Susayınca ___ içerim.|su|ekmek|peynir|elma
Saat bize ___ gösterir.|zamanı|yolu|havayı|rengi
Annem çorbaya biraz ___ attı.|tuz|kum|boya|taş
Kitabı okuyunca ___ koydum.|rafa|fırına|tencereye|denize`,
`Otobüsü kaçırdığım için okula ___ kaldım.|geç|erken|aç|yakın
Çok çalıştığı hâlde sınavdan ___ not aldı.|düşük|yüksek|güzel|parlak
Sis yüzünden yolun ilerisi ___.|görünmüyordu|duyulmuyordu|ısınmıyordu|kokmuyordu
Ablam gitar çalmayı kendi ___ öğrendi.|kendine|yanına|üstüne|içine
Yağmur dinince çocuklar bahçeye ___.|koştu|kapandı|saklandı|uyudu
Dedem ağacın ___ oturup serinledi.|gölgesinde|tepesinde|kökünde|kabuğunda
Sırrımı kimseye ___ söz verdi.|söylemeyeceğine|yazacağına|anlatacağına|okuyacağına
Çiçekler susuz kalınca ___.|soldu|büyüdü|açtı|parladı
Müzede eserlere ___ yasaktır.|dokunmak|bakmak|gülümsemek|susmak
Uçurtmanın ipi kopunca rüzgâr onu ___ götürdü.|uzaklara|cebime|eve|dolaba
Paylaştığımız ekmek azdı ___ hepimiz doyduk.|ama|çünkü|yoksa|ya da
Şemsiyemi almadım, ___ ıslandım.|bu yüzden|fakat|oysa|belki
Karınca kışa hazırlanmak için yiyecek ___.|biriktirir|dağıtır|unutur|atar
Kaybolan anahtarı en sonunda ___.|buldum|kaybettim|sattım|unuttum
Trafik kurallarına uymak hayat ___.|kurtarır|uzatmaz|boyar|susturur
Film o kadar komikti ki hepimiz ___.|güldük|ağladık|uyuduk|üşüdük`,
`Bir işi yarım bırakmak yerine sonuna kadar ___ etmelisin.|devam|ihmal|terk|iptal
Kuraklık nedeniyle barajlardaki su seviyesi ___.|azaldı|yükseldi|taştı|çoğaldı
Tartışırken sesimizi değil, düşüncemizi ___.|yükseltmeliyiz|susturmalıyız|unutmalıyız|gizlemeliyiz
Yazar, okurun merakını canlı tutmak için sonu ___ bıraktı.|belirsiz|kısa|renkli|yüksek
Deney başarısız oldu, ___ araştırmacılar vazgeçmedi.|yine de|bu yüzden|çünkü|böylece
Gereksiz ışıkları söndürerek enerji ___ yapabiliriz.|tasarrufu|israfı|yarışı|gezisi
Onun ___ sayesinde kavga büyümeden bitti.|sağduyusu|öfkesi|inadı|kıskançlığı
Eski eserleri korumak, geçmişe ___ göstermektir.|saygı|öfke|korku|ilgisizlik
Ormanlar azaldıkça birçok hayvanın yaşam alanı ___.|daralıyor|genişliyor|zenginleşiyor|ısınmıyor
Sorumluluk sahibi biri, hatasını başkasına ___.|yüklemez|anlatmaz|sormaz|göstermez
Bu kitap hem eğlendiriyor hem de ___.|düşündürüyor|sıkıyor|kayboluyor|susuyor
Haberi paylaşmadan önce doğru olup olmadığını ___.|araştırmalısın|unutmalısın|değiştirmelisin|gizlemelisin
Farklı görüşlere kulak vermek ufkumuzu ___.|genişletir|daraltır|karartır|kapatır
Rüzgâr türbinleri elektrik ___ için kullanılır.|üretmek|tüketmek|saklamak|satmak`,
`Yazarın dili o kadar ___ ki en karmaşık konular bile kolayca anlaşılıyor.|yalın|ağdalı|kapalı|dağınık
Bir iddiayı kabul etmeden önce onu destekleyen ___ aramalıyız.|kanıtları|söylentileri|önyargıları|tahminleri
Şiirde anlatılan yalnızlık, aslında şairin kendi hayatını ___.|yansıtıyor|gizliyor|unutturuyor|siliyor
Yeniliklere kapalı toplumlar zamanla ___ kalır.|geride|ileride|önde|üstte
Başkasının emeğini izinsiz kullanmak ___ değildir.|etik|yasak|zararlı|yanlış
Sosyal medyada gördüğümüz hayatlar çoğu zaman gerçeği ___.|yansıtmaz|anlatır|belgeler|kanıtlar
Tarafsız bir gazeteci olayları ___ biçimde aktarır.|nesnel|duygusal|abartılı|öznel
Uzun süren sessizlik, salondaki gerginliği daha da ___.|artırdı|azalttı|dağıttı|yumuşattı
Planlı çalışmak, zamanı ___ kullanmanın ilk adımıdır.|verimli|gelişigüzel|savurganca|rastgele
Eleştiri, kişiyi değil ___ hedef almalıdır.|davranışı|görünüşü|ailesini|geçmişini
Bilim, kesin sandığımız bilgilerin bile ___ olduğunu öğretir.|sorgulanabilir|tartışılmaz|değişmez|kutsal
Karakterin son sözü, romanın ana düşüncesini ___ bırakmadan ortaya koyuyor.|kuşkuya yer|okura yol|esere son|yazara iz`].map(b=>M_(b).map(x=>x.split('|')));
/* oku ve anla: metin, sonra sorular (soru|doğru|yanlışlar) */
const ANLA=[
[["Minik serçe yuvasından düştü. Elif onu avucuna aldı. Kuş üşümüştü. Elif onu yumuşak bir beze sardı.","Elif kimi buldu?|Bir serçeyi|Bir kediyi|Bir tavşanı|Bir balığı","Elif kuşu neye sardı?|Yumuşak bir beze|Bir gazeteye|Bir yaprağa|Bir çantaya"],
["Can sabah erken kalktı. Bugün pikniğe gideceklerdi. Pencereden baktı. Yağmur yağıyordu. Can çok üzüldü.","Can neden üzüldü?|Yağmur yağdığı için|Geç kalktığı için|Karnı ağrıdığı için|Topu patladığı için","Nereye gideceklerdi?|Pikniğe|Okula|Sinemaya|Doktora"],
["Dedemin bahçesinde kocaman bir ceviz ağacı var. Bir sincap her gün ağaca çıkıyor. Cevizleri toplayıp saklıyor. Kışın onları yiyecek.","Sincap ne topluyor?|Ceviz|Elma|Fındık|Kiraz","Sincap cevizleri ne zaman yiyecek?|Kışın|Yazın|Hemen|Akşam"],
["Zeynep'in sarı bir balonu vardı. Rüzgâr balonu elinden aldı. Balon bir ağacın dalına takıldı. Uzun boylu abisi balonu indirdi.","Balon ne renkti?|Sarı|Mavi|Yeşil|Kırmızı","Balonu kim indirdi?|Abisi|Babası|Öğretmeni|Zeynep"],
["Karınca bir buğday buldu. Buğday çok ağırdı. Arkadaşlarını çağırdı. Hep birlikte buğdayı yuvaya taşıdılar.","Karınca neden arkadaşlarını çağırdı?|Buğday ağır olduğu için|Acıktığı için|Kaybolduğu için|Oyun oynamak için","Buğdayı nereye taşıdılar?|Yuvaya|Göle|Ağaca|Eve"],
["Ali ödevini bitirdi. Sonra odasını topladı. En son topunu alıp bahçeye çıktı.","Ali en son ne yaptı?|Bahçeye çıktı|Ödev yaptı|Odasını topladı|Uyudu","Ali ilk önce ne yaptı?|Ödevini bitirdi|Top oynadı|Odasını topladı|Yemek yedi"],
["Pamuk beyaz bir kedidir. Süt içmeyi çok sever. Sudan hiç hoşlanmaz. Banyo günü hep dolabın altına saklanır.","Pamuk neden saklanır?|Sudan hoşlanmadığı için|Uykusu geldiği için|Köpekten korktuğu için|Oyun oynadığı için","Pamuk nereye saklanır?|Dolabın altına|Yatağın üstüne|Bahçeye|Kapının arkasına"],
["Öğretmen sınıfa bir fidan getirdi. Çocuklar onu bahçeye dikti. Her gün sırayla suladılar. Yazın fidan ilk çiçeğini açtı.","Fidanı kim getirdi?|Öğretmen|Müdür|Çocuklar|Bahçıvan","Fidan ne zaman çiçek açtı?|Yazın|Kışın|Hemen|Sonbaharda"]],
[["Kaplumbağa Toto, ormandaki koşu yarışına katılmak istedi. Arkadaşları güldü: \"Sen çok yavaşsın!\" Toto aldırmadı. Her sabah erkenden kalkıp çalıştı. Yarış günü birinci olamadı ama yolu bitirdi. Üstelik geçen yıla göre çok daha hızlıydı. Toto o gün en çok kendisiyle gurur duydu.","Arkadaşları Toto'ya neden güldü?|Yavaş olduğu için|Küçük olduğu için|Geç kaldığı için|Düştüğü için","Toto neden gurur duydu?|Kendini geliştirdiği için|Birinci olduğu için|Ödül aldığı için|Arkadaşlarını yendiği için","Bu metinden ne öğreniriz?|Çalışan kendini geliştirir|Yarışmak kötüdür|Hep birinci olmalıyız|Yavaş olan vazgeçmeli"],
["Eskiden buzdolabı yoktu. İnsanlar yiyecekleri bozulmasın diye farklı yollar bulmuştu. Sebzeleri güneşte kuruttular, balığı tuzladılar, meyveden reçel yaptılar. Bazı köylerde kışın toplanan kar, derin kuyularda saklanırdı. Yazın bu kar hem serinletir hem de yiyecekleri soğuk tutardı.","Balığı saklamak için ne yaparlardı?|Tuzlarlardı|Kuruturlardı|Reçel yaparlardı|Kaynatırlardı","Kar nerede saklanırdı?|Derin kuyularda|Buzdolabında|Çatıda|Nehirde","Metnin konusu nedir?|Eskiden yiyeceklerin saklanması|Karın nasıl yağdığı|Reçel tarifi|Köy evleri"],
["Mert, parkta oturan yaşlı bir adamın gözlüğünü düşürdüğünü gördü. Adam gözlüğünü ararken Mert koşup onu yerden aldı. Adam teşekkür edip cebinden bir düdük çıkardı. \"Bunu ben yaptım,\" dedi. Mert düdüğü üfleyince ağaçtaki kuşlar da ötmeye başladı.","Yaşlı adam ne düşürdü?|Gözlüğünü|Düdüğünü|Şapkasını|Anahtarını","Adam düdüğü nereden almış?|Kendisi yapmış|Pazardan almış|Parkta bulmuş|Mert vermiş","Mert nasıl bir çocuk?|Yardımsever|Bencil|Korkak|Dalgın"],
["Penguenler uçamayan kuşlardır. Kanatları onları havada taşımaz ama suda kürek gibi iş görür. Soğuk günlerde yüzlercesi birbirine sokulur. Ortadakiler ısınınca kenara, kenardakiler ortaya geçer. Böylece kimse uzun süre üşümez.","Penguenler kanatlarını ne için kullanır?|Yüzmek için|Uçmak için|Yuva yapmak için|Savaşmak için","Penguenler neden yer değiştirir?|Hepsi ısınabilsin diye|Oyun oynamak için|Yiyecek bulmak için|Uyumak için","Bu davranış neye örnektir?|Yardımlaşmaya|Yarışmaya|Kavgaya|Saklanmaya"],
["Defne'nin büyükannesi her mektubunun sonuna küçük bir çiçek resmi çizerdi. Bir gün gelen mektupta resim yoktu. Defne merak edip büyükannesini aradı. Büyükannesi parmağını incitmiş, mektubu komşusuna yazdırmıştı. Defne o akşam ona kocaman bir çiçek çizip gönderdi.","Defne büyükannesini neden aradı?|Mektupta resim olmadığı için|Mektup gelmediği için|Doğum günü olduğu için|Çiçek istediği için","Mektubu kim yazmıştı?|Komşusu|Büyükannesi|Defne|Postacı","Defne ne gönderdi?|Bir çiçek resmi|Bir ilaç|Bir kitap|Bir kutu şeker"],
["Güneş battıktan sonra gökyüzü hemen kararmaz. Güneş ufkun altına inse de ışığı bir süre daha havaya çarpıp bize ulaşır. Bu zamana alacakaranlık denir. Yazın alacakaranlık daha uzun sürer. Yarasalar en çok bu saatlerde avlanmaya çıkar.","Alacakaranlık ne zamandır?|Güneş battıktan hemen sonra|Öğle vakti|Gece yarısı|Sabah kahvaltısında","Alacakaranlık ne zaman daha uzundur?|Yazın|Kışın|Yağmurda|Her zaman aynı","Hangi hayvan bu saatte avlanır?|Yarasa|Arı|Tavuk|Kelebek"],
["Okulun bahçesindeki çeşme günlerdir damlıyordu. Kimse önemsemedi. Efe altına bir kova koydu. Akşam baktığında kova dolmuştu! Kovayı sınıfa götürüp arkadaşlarına gösterdi. Ertesi gün çeşme tamir edildi. Artan su ile de çiçekler sulandı.","Efe kovayı neden sınıfa götürdü?|Boşa giden suyu göstermek için|Su içmek için|Yerleri yıkamak için|Oyun oynamak için","Kovadaki suyu ne yaptılar?|Çiçekleri suladılar|İçtiler|Döktüler|Sattılar","Metnin ana fikri nedir?|Küçük damlalar bile önemlidir|Kovalar çok faydalıdır|Çeşmeler hep bozulur|Çiçekler su sevmez"]],
[["Bir köyde herkesin kullandığı tek bir kuyu vardı. Kuyunun ipi eskimişti ama herkes, \"Nasıl olsa biri değiştirir,\" diye düşünüyordu. Bir sabah ip koptu, kova kuyunun dibine düştü. O gün bütün köy susuz kaldı. Yaşlı değirmenci kendi ipini getirip kovayı çıkardı ve şöyle dedi: \"Herkesin olan işi hiç kimse yapmazsa, o iş sonunda herkesin derdi olur.\" Ertesi hafta köylüler, kuyunun bakımını sırayla yapmaya karar verdi.","İp neden değiştirilmemişti?|Herkes başkasından beklediği için|İp bulunamadığı için|İp yeni olduğu için|Kuyu kullanılmadığı için","Değirmencinin sözü neyi anlatır?|Ortak işlerde sorumluluk almayı|Su içmenin faydasını|İp yapmanın zorluğunu|Yaşlılara saygıyı","Köylüler sonunda ne yaptı?|Bakım için sıra oluşturdu|Yeni kuyu kazdı|Köyden taşındı|Değirmenciye para verdi"],
["Ahtapotların üç kalbi vardır. İkisi kanı solungaçlara, üçüncüsü vücudun geri kalanına gönderir. İlginç olan, ahtapot yüzerken bu üçüncü kalbin durmasıdır. Bu nedenle yüzmek onu çabuk yorar ve ahtapotlar çoğunlukla deniz tabanında sürünerek ilerlemeyi seçer. Tehlike anında ise suyu hızla fışkırtıp geriye doğru kaçarlar. Renk değiştirme yetenekleri de onları düşmanlarından gizler.","Ahtapotlar neden çoğunlukla sürünür?|Yüzmek onları yorduğu için|Yüzmeyi bilmedikleri için|Kolları kısa olduğu için|Soğuktan korundukları için","Tehlike anında ne yaparlar?|Su fışkırtıp geriye kaçarlar|Kuma yumurta bırakırlar|Yüzeye çıkarlar|Üç kalbi de durdururlar","Metne göre hangisi söylenemez?|Ahtapotun iki kalbi vardır|Ahtapot renk değiştirebilir|Yüzerken bir kalp durur|Ahtapot deniz tabanında gezer"],
["Selin, resim yarışmasına katılmak için günlerce uğraştı. Tam bitirmek üzereyken kardeşi su bardağını devirdi ve boyalar birbirine karıştı. Selin önce ağladı. Sonra kâğıda uzun uzun baktı. Akan maviler bir şelaleye, dağılan yeşiller bir ormana benziyordu. Birkaç fırça darbesiyle resmi tamamladı. Yarışmada ödül almadı, ama o resim hâlâ odasının duvarında asılı.","Resim neden bozuldu?|Kardeşi su döktüğü için|Selin yanlış boya seçtiği için|Yağmurda kaldığı için|Kâğıt yırtıldığı için","Selin'in tutumunu en iyi hangisi anlatır?|Aksiliği fırsata çevirmek|Çabuk vazgeçmek|Suçlu aramak|Yarıştan korkmak","Resim neden hâlâ duvarda olabilir?|Selin için değerli bir anı olduğu için|Ödül kazandığı için|Kardeşi istediği için|Çok pahalı olduğu için"],
["Kâğıt bulunmadan önce insanlar taşlara, kil tabletlere ve hayvan derilerine yazdı. Bunların kimi çok ağır, kimi çok pahalıydı. Yaklaşık iki bin yıl önce Çin'de bitki liflerinden ince yapraklar üretildi. Kâğıt hafifti, ucuzdu ve kolay taşınıyordu. Bilgi artık yalnızca saraylarda değil, sıradan evlerde de saklanabiliyordu. Böylece okuma yazma bilenlerin sayısı zamanla arttı.","Kil tabletlerin sorunu neydi?|Ağır olmaları|Çok küçük olmaları|Suda yüzmeleri|Çabuk yanmaları","Kâğıt okuryazarlığı neden artırdı?|Bilgiye ulaşmayı kolaylaştırdığı için|Saraylarda saklandığı için|Pahalı olduğu için|Çinliler istediği için","Metin en çok neyi anlatır?|Kâğıdın bilginin yayılmasına etkisini|Çin'in tarihini|Bitkilerin yetişmesini|Sarayların yapısını"],
["Futbol takımının en kısa boylu oyuncusu Kerem'di. Antrenör onu çoğunlukla yedekte bırakıyordu. Kerem, maçları kenarda izlerken rakiplerin hareketlerini defterine yazmaya başladı. Final maçında takım zor durumdayken defterini antrenöre gösterdi: \"Sol kanat her seferinde aynı yöne dönüyor.\" Antrenör taktiği değiştirdi ve takım kazandı. O günden sonra Kerem hem oyuncu hem de takımın gözlemcisi oldu.","Kerem kenarda ne yapıyordu?|Rakipleri gözlemleyip not alıyordu|Uyuyordu|Taraftarla konuşuyordu|Su dağıtıyordu","Takım nasıl kazandı?|Kerem'in notlarıyla taktik değişince|Kerem gol atınca|Rakip oyuncu sakatlanınca|Hakem maçı bitirince","Kerem'in en güçlü yönü hangisi?|Dikkatli gözlem yapması|Uzun boylu olması|Hızlı koşması|Şanslı olması"],
["Çöller yalnızca kumdan ibaret değildir. Kimi çöller taşlık, kimi çöller buzla kaplıdır. Bir yerin çöl sayılması için sıcak olması gerekmez, çok az yağış alması yeterlidir. Bu yüzden Antarktika da dünyanın en büyük çölü kabul edilir. Çöl bitkileri suyu gövdelerinde depolar, hayvanlar ise çoğu zaman gece ortaya çıkar.","Bir yerin çöl sayılması neye bağlıdır?|Çok az yağış almasına|Çok sıcak olmasına|Kumlu olmasına|Hayvan olmamasına","Antarktika neden çöl sayılır?|Çok az yağış aldığı için|Kumla kaplı olduğu için|Çok sıcak olduğu için|İnsan yaşamadığı için","Metne göre hangisi doğrudur?|Buzla kaplı çöller vardır|Bütün çöller kumludur|Çölde bitki yetişmez|Çöl hayvanları gündüz avlanır"]],
[["Bir ressam, ömrünün son yıllarında hep aynı ağacı çizdi. Öğrencileri bunun nedenini sorduğunda, \"Aynı ağacı çizmiyorum,\" dedi. \"Sabahki ışıkla akşamki ışık bir değil. Dünkü ben ile bugünkü ben de bir değilim.\" Öğrenciler o güne kadar yeniliği hep başka yerlerde aramıştı. Oysa ressam, insanın bakışı değiştiğinde en tanıdık şeyin bile yeniden keşfedilebileceğini gösteriyordu. Son tablosunda ağacın yaprakları yoktu, yalnızca gölgesi vardı.","Ressam neden \"aynı ağacı çizmiyorum\" diyor?|Işık ve kendisi sürekli değiştiği için|Her gün başka ağaç seçtiği için|Ağaç kesildiği için|Öğrencileri kandırmak için","Metnin ana düşüncesi hangisidir?|Bakış değişince tanıdık olan da yenilenir|Ressamlar yalnız ağaç çizmelidir|Yenilik uzak yerlerdedir|Yaşlılıkta resim yapılmaz","Öğrencilerin yanılgısı neydi?|Yeniliği hep başka yerlerde aramak|Ressamı dinlememek|Ağacı yanlış çizmek|Gölgeyi görmemek"],
["Uzmanlara göre dikkatimiz bir kas gibidir: Kullanıldıkça güçlenir, sürekli bölündükçe zayıflar. Telefonumuza gelen her bildirim, yaptığımız işten kopmamıza neden olur. Asıl kayıp, bildirime baktığımız birkaç saniye değildir. Aynı yoğunluğa geri dönmek dakikalar alabilir. Bu yüzden ders çalışırken telefonu sessize almak yetmez, onu başka bir odaya koymak daha etkilidir. Çünkü göz önünde duran telefon, çalmasa bile aklımızın bir köşesini meşgul eder.","Yazara göre asıl zaman kaybı nedir?|Eski yoğunluğa dönmek için geçen süre|Bildirime bakılan saniyeler|Telefonu şarj etmek|Başka odaya gitmek","Telefon neden başka odaya konmalıdır?|Görünmesi bile dikkati dağıttığı için|Sesi çok yüksek olduğu için|Şarjı bittiği için|Zarar gördüğü için","Dikkat neden kasa benzetilmiştir?|Çalıştırıldıkça güçlendiği için|Vücudun içinde olduğu için|Ağrıdığı için|Yaşla büyüdüğü için"],
["Kasabanın saat kulesi yıllardır beş dakika geriydi. Yabancılar bunu kusur sanır, kasabalılar gülümserdi. Anlatılana göre eski saatçi, trene yetişemeyen bir askerin annesiyle vedalaşamadığını görmüş ve saati bilerek geri almıştı. O günden sonra tren görevlisi de treni kule saatine göre kaldırır olmuştu. Yeni gelen belediye başkanı saati düzelttirmek istediğinde itiraz eden kimse çıkmadı. Yalnızca ertesi sabah, istasyonda vedasını yarım bırakan insanlar vardı.","Saatçi saati neden geri aldı?|İnsanlar vedalaşmaya vakit bulsun diye|Saati tamir edemediği için|Treni kaçırdığı için|Başkan istediği için","Metnin son cümlesi neyi sezdirir?|Kusur sanılan şeyin değerli olduğunu|Trenin bozulduğunu|Saatin yine geri kaldığını|Başkanın sevildiğini","Kasabalılar neden gülümserdi?|Gecikmenin anlamını bildikleri için|Saat komik göründüğü için|Yabancıları sevmedikleri için|Treni kaçırdıkları için"],
["Bal arıları, buldukları çiçeklerin yerini kovandakilere dans ederek anlatır. Arı, dansın ortasında düz bir çizgide titreyerek ilerler. Bu çizginin yönü çiçeğin güneşe göre yönünü, titreşimin süresi ise uzaklığını bildirir. Hava bulutluysa bile arılar güneşin yerini sezebilir. Araştırmacılar, deneyimli arıların dansını izleyemeyen genç arıların daha çok hata yaptığını gözlemledi. Demek ki dansın bir bölümü doğuştan gelse de bir bölümü öğreniliyor.","Titreşimin süresi neyi bildirir?|Çiçeğin uzaklığını|Çiçeğin rengini|Güneşin sıcaklığını|Kovanın yerini","Araştırmanın vardığı sonuç nedir?|Dansın bir bölümü öğrenilir|Dans tümüyle doğuştandır|Genç arılar dans etmez|Bulutlu havada dans edilmez","Çizginin yönü neye göre belirlenir?|Güneşe göre|Rüzgâra göre|Kovanın kapısına göre|Aya göre"],
["Şehirde yaşayanların çoğu, sessizliği bir eksiklik gibi görür. Boş bir odada bile televizyonu açar, yürürken kulaklık takarız. Oysa zihin, dışarıdan gelen ses azaldığında dinlenmekle kalmaz, dağınık düşünceleri de birleştirir. Uzun süredir çözemediğimiz bir sorunun cevabını duşta ya da yürürken bulmamız bu yüzden şaşırtıcı değildir. Sessizlik boşluk değil, düşüncenin çalışma odasıdır.","Yazar sessizliği neye benzetiyor?|Düşüncenin çalışma odasına|Boş bir kutuya|Bir eksikliğe|Televizyona","Cevaplar neden yürürken aklımıza gelebilir?|Zihin düşünceleri birleştirdiği için|Hızlı hareket ettiğimiz için|Müzik dinlediğimiz için|Yorulduğumuz için","Yazarın amacı nedir?|Sessizliğin değerini göstermek|Şehirleri övmek|Kulaklık tanıtmak|Televizyonu savunmak"],
["Eski bir denizci, torununa bir pusula hediye etti. İbresi kırıktı. Çocuk hayal kırıklığını saklayamadı: \"Bu hiçbir yeri göstermiyor ki!\" Yaşlı adam gülümsedi. \"Ben denizde yolumu kaybettiğimde de böyleydi,\" dedi. \"O gün yıldızlara bakmayı, dalganın yönünü okumayı öğrendim. Çalışsaydı yalnızca ona güvenecektim.\" Çocuk pusulayı cebine koydu. Yıllar sonra kendisi de kaptan olduğunda onu köprü üstüne astı.","Denizci kırık pusulayı neden değerli buluyor?|Ona kendi başına yol bulmayı öğrettiği için|Çok pahalı olduğu için|Tamir edilebileceği için|Babasından kaldığı için","Metinden hangi yargı çıkarılabilir?|Eksiklikler yeni beceriler kazandırabilir|Araçlar hiç işe yaramaz|Denizcilik kolay bir iştir|Hediyeler yeni olmalıdır","Torunun pusulayı asması neyi gösterir?|Dedesinin dersini anladığını|Pusulanın onarıldığını|Yolunu kaybettiğini|Süs eşyası sevdiğini"]]
].map(b=>b.map(([m,...s])=>({m,s:s.map(x=>x.split('|'))})));
