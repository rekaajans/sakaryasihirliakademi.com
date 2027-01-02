# Blog ve sıralama planı: Sihirli Akademi Sakarya

Son güncelleme: 22 Aralık 2026

## Hedef kelimeler ve bunları taşıyan ana sayfalar

Kural: Her hedef kelime **tek bir ana sayfaya** aittir. Blog yazıları bu kelimeyi başlıkta birebir hedeflemez. Uzun kuyruk konuları işler ve ana sayfaya bu kelimeyle bağlantı verir. Aynı kelimeyi iki sayfada hedeflemek (kannibalizasyon) iki sayfayı da zayıflatır.

| Hedef kelime | Ana sayfa | Blogdan bağlantı metni |
|---|---|---|
| sakarya hızlı okuma / sakarya hızlı okuma kursu | /sihirli-okuma/ | "Sakarya hızlı okuma kursu" |
| sakarya dikkat eğitimi | /sihirli-dikkat/ | "Sakarya dikkat eğitimi" |
| sakarya bilsem (kursu / hazırlık) | /sihirli-bilsem/ | "Sakarya Bilsem hazırlık" |
| sakarya matematik özel ders | /matematik-ozel-dersi/ | "Sakarya matematik özel ders" |
| sakarya eğitim koçluğu | /ogrenci-koclugu/ | "Sakarya eğitim koçluğu" |

## Yayındaki yazılar

1. Sakarya'da Özel Ders Merkezi Nasıl Seçilir? (/blog/sakarya-ozel-ders/)
2. TYT Matematik Nasıl Çalışılır? Adım Adım Plan
3. Sakarya'da Dikkat Eğitimi: Aile Rehberi
4. Anlayarak Hızlı Okuma Teknikleri: Çocuk Rehberi

## Distribb'in planladığı ve yazılmadan kalan konular (kopya)

| Distribb ID | Anahtar kelime | Tür | Arama niyeti | Konu kümesi | Distribb tarihi |
|---|---|---|---|---|---|
| 149853 | dikkat geliştirme oyunları | Liste | Karşılaştırma | Dikkat geliştirme ve bilişsel beceriler | 22.12.2026 |
| 149857 | bilsem deneme sınavı | Kaynak rehberi | - | - | 24.12.2026 |
| 149855 | ders çalışma programı nasıl hazırlanır | Nasıl yapılır | - | - | 29.12.2026 |
| 149854 | çarpım tablosu oyunları | Liste | - | - | 31.12.2026 |
| 150106 | sakarya hızlı okuma kursu | Liste (Satın alma niyeti) | Satın alma | - | 05.01.2027 |
| 150209 | eğitim koçluğu | Liste | - | - | 07.01.2027 |
| 150237 | zeka oyunları | Liste | - | - | 12.01.2027 |

Not: 150106 "sakarya hızlı okuma kursu" yazısı **yazılmayacak**. Bu kelime /sihirli-okuma/ sayfasının; blogda aynı kelimeyi hedeflemek sayfayla yarışır. Ayrıca liste türü rakip kurumları tanıtmayı gerektirir.

## Distribb yazım kuralları (kendi yazılarımızda da geçerli)

- Uzunluk: yaklaşık 2.400–3.500 kelime. Gerekmiyorsa daha kısa da olabilir; konu tam işlensin.
- Her H2'nin benzersiz bir id'si olacak, başta `<nav class="table-of-contents">`, sonda 4–6 soruluk SSS (h3 + p).
- En az 2 güvenilir kaynağa bağlantı (MEB, ÖSYM, üniversite). Rakip, pazar yeri ya da alakasız siteye bağlantı yok.
- İlk kurum adı ve sondaki çağrı /iletisim/ adresine bağlanacak. 3 iç bağlantı.
- Uydurma istatistik, öğrenci hikâyesi, veli yorumu ya da MEB onayı yok. Garanti dili yok. Dikkat eğitimi teşhis ya da tedavi değildir.
- Kapak: `_kaynak/kapak/kapak.py`, insan figürü yok.

## Günlük yazı takvimi (yerel kelimelere destek)

Her gün sıradaki işaretsiz satır yazılır ve `_kaynak/yazi_yayinla.py` ile yayınlanır. Araç, satırın Durum sütununu otomatik doldurur. Kurallar: `_kaynak/YAZI-REHBERI.md`.

Öncelik hızlı okuma kümesinde (site sahibinin isteği, 18.12 ve 22.12.2026): "sakarya hızlı okuma" en çok aranan ve en çok iş getiren kelime. Takvim her üç yazıdan ikisi hızlı okuma olacak şekilde dizildi. Diğer kümelerdeki yazılar da konu uygun düştüğünde /sihirli-okuma/ sayfasına bir bağlantı verir. Hızlı okuma yazıları başlıkta "sakarya hızlı okuma kursu" kelimesini hedeflemez; /sihirli-okuma/ sayfasına bu bağlantı metniyle bağlanır. Her yazı ilgili ana sayfaya hedef kelimeyle bağlanır.

| # | Konu | Küme / ana sayfa | Durum |
|---|---|---|---|
| 1 | Dikkat geliştirme oyunları: evde 10 dakikalık etkinlikler | Dikkat | ✅ 2026-12-16 /blog/dikkat-gelistirme-oyunlari/ |
| 2 | Hızlı okumaya kaç yaşında başlanır? İlkokul velisi için rehber | Hızlı okuma | ✅ 2026-12-17 /blog/hizli-okumaya-kac-yasinda-baslanir/ |
| 3 | Bilsem sınavı nedir, süreç nasıl işler? (güncel MEB kılavuzuna göre) | Bilsem | ✅ 2026-12-18 /blog/bilsem-sinavi-nedir-surec-nasil-isler/ |
| 4 | Okuduğunu anlamayan çocuk: nedenleri ve evde yapılabilecekler | Hızlı okuma | ✅ 2026-12-19 /blog/okudugunu-anlamayan-cocuk/ |
| 5 | Çarpım tablosu oyunları: ezber yerine kavrayarak | Matematik | ✅ 2026-12-20 /blog/carpim-tablosu-oyunlari/ |
| 6 | Hece hece okuyan çocuk: akıcı okumaya geçiş için evde yapılabilecekler | Hızlı okuma | ✅ 2026-12-21 /blog/hece-hece-okuyan-cocuk/ |
| 7 | Hızlı okuma eğitimi nasıl işler? Bir programın aşamaları | Hızlı okuma | ✅ 2026-12-22 /blog/hizli-okuma-egitimi-nasil-isler/ |
| 8 | Okuma hızı nasıl ölçülür? Dakikadaki kelime ve anlama oranı | Hızlı okuma | ✅ 2026-12-23 /blog/okuma-hizi-nasil-olculur/ |
| 9 | Ders çalışma programı nasıl hazırlanır? Haftalık şablon | Koçluk | ✅ 2026-12-24 /blog/ders-calisma-programi-nasil-hazirlanir/ |
| 10 | LGS paragraf soruları ve okuma hızı | Hızlı okuma | ✅ 2026-12-25 /blog/lgs-paragraf-sorulari-ve-okuma-hizi/ |
| 11 | Sesli okuma mı, sessiz okuma mı? Sınıf düzeyine göre hangisi | Hızlı okuma | ✅ 2026-12-26 /blog/sesli-okuma-mi-sessiz-okuma-mi/ |
| 12 | Ödev başında dikkati dağılan çocuk: veliler için pratik öneriler | Dikkat | ✅ 2026-12-27 /blog/odev-basinda-dikkati-dagilan-cocuk/ |
| 13 | Okurken geri dönmek: göz sıçramaları ve geri dönüşler | Hızlı okuma | ✅ 2026-12-28 /blog/okurken-geri-donmek-goz-sicramalari/ |
| 14 | İçinden seslendirerek okuma: ne kadar azaltılabilir? | Hızlı okuma | ✅ 2026-12-29 /blog/icinden-seslendirerek-okuma/ |
| 15 | Bilsem deneme sınavı: ne işe yarar, nasıl değerlendirilir? | Bilsem | ✅ 2026-12-30 /blog/bilsem-deneme-sinavi/ |
| 16 | Kelime gruplarıyla okuma: göz açıklığı nasıl gelişir? | Hızlı okuma | ✅ 2026-12-31 /blog/kelime-gruplariyla-okuma-goz-acikligi/ |
| 17 | Sınavda süre yetmiyor: okuma hızının payı | Hızlı okuma | ✅ 2027-01-01 /blog/sinavda-sure-yetmiyor-okuma-hizi/ |
| 57 | Bilsem örüntü soruları nasıl çözülür? Örnekli anlatım (oyun: /oyunlar/bilsem/ Örüntü) | Bilsem | ✅ 2027-01-02 /blog/bilsem-oruntu-sorulari/ |
| 18 | LGS matematik nasıl çalışılır? Konu konu plan | Matematik |
| 58 | Bilsem küp sayma soruları: görünmeyen küpler nasıl sayılır? (oyun: Küp Sayma, Görünüm) | Bilsem |
| 19 | Sınıf düzeyine göre okuma akıcılığı: evde nasıl ölçülür? | Hızlı okuma |
| 59 | Bilsem matris soruları: satır ve sütun kuralı nasıl bulunur? (oyun: Matris) | Bilsem |
| 20 | Kitap okumayı sevmeyen çocuğa okuma alışkanlığı kazandırmak | Hızlı okuma |
| 60 | Hece ve kelime oyunları: 1. sınıfta okumayı oyunla pekiştirmek (oyun: /oyunlar/okuma/) | Hızlı okuma |
| 21 | Eğitim koçluğu nedir, kimlere uygundur? | Koçluk |
| 61 | Şekil döndürme ve ayna soruları: uzamsal düşünme nasıl gelişir? (oyun: Döndürme, Ayna) | Bilsem |
| 22 | Yarıyıl tatilinde evde okuma ve matematik rutini | Hızlı okuma |
| 62 | Bilsem tablet sınavına evde nasıl hazırlanılır? Ekranda soru çözme alışkanlığı (oyun: /oyunlar/bilsem/) | Bilsem |
| 23 | Kelime dağarcığı ve okuma hızı: birbirini nasıl etkiler? | Hızlı okuma |
| 63 | Farkı bul oyunları ne işe yarar? Sınıfa göre görsel dikkat çalışmaları (oyun: /oyunlar/dikkat/) | Dikkat |
| 24 | Ekran süresi ve dikkat: aile için dengeli düzen | Dikkat |
| 64 | Bilsem şifre ve sembol soruları: adım adım çözüm (oyun: Şifre) | Bilsem |
| 25 | LGS Türkçe: uzun soru köklerini hızlı ve doğru okumak | Hızlı okuma |
| 65 | Çocuklar için hafıza oyunları: çalışma belleğini destekleyen etkinlikler (oyun: Hafıza, Sıra Bende) | Dikkat |
| 26 | Ders çalışırken göz atma ve tarama teknikleri | Hızlı okuma |
| 27 | Bilsem'e hazırlık evde nasıl desteklenir? | Bilsem | ✅ 2027-01-01 /blog/bilseme-nasil-calisilir/ |
| 66 | Bilsem 1. sınıf çalışma: küçük yaşta soru türleriyle tanışmak | Bilsem |
| 28 | Yetişkinler için hızlı okuma: üniversite öğrencisi ve çalışanlar | Hızlı okuma |
| 29 | Hızlı okuma ve not alma: okuduğunu özetlemek | Hızlı okuma |
| 30 | Matematik korkusu: çocuğun özgüvenini geri kazanmak | Matematik |
| 31 | Hızlı okuma ve göz egzersizleri: doğru bilinen yanlışlar | Hızlı okuma |
| 32 | 4. sınıf öğrencisi için okuma çalışması | Hızlı okuma |
| 33 | LGS'ye kalan sürede çalışma planı | Koçluk |
| 34 | Okurken satır atlayan, parmakla takip eden çocuk (gerekirse göz muayenesine yönlendirme) | Hızlı okuma |
| 35 | Ortaokulda ders kitabı okuma: 5-8. sınıfta uzun metinlerle baş etmek | Hızlı okuma |
| 36 | Zeka oyunları ve dikkat: hangi oyun hangi beceriyi çalıştırır? | Dikkat | ✅ 2027-01-01 /blog/bilsem-gelistirici-oyunlar/ |
| 37 | TYT Türkçe paragraf soruları ve okuma hızı | Hızlı okuma |
| 38 | Ana fikir nasıl bulunur? Okuduğunu anlama için adım adım yöntem | Hızlı okuma |
| 39 | Öğretmen gözlemi ve Bilsem'e aday gösterilme süreci | Bilsem |
| 40 | Okuma hızı ile anlama dengesi: hızlanırken anlamayı kaybetmemek | Hızlı okuma |
| 41 | Ekranda okuma ile kâğıtta okuma arasındaki fark | Hızlı okuma |
| 42 | Kesirler neden zor gelir? Evde somut örneklerle | Matematik |
| 43 | Odaklanarak okuma: okurken dikkat neden dağılır? | Hızlı okuma |
| 44 | Hızlı okuma eğitiminden sonra kazanım nasıl kalıcı olur? | Hızlı okuma |
| 45 | Sınav kaygısı: veliler için öneriler | Koçluk |
| 46 | Hızlı okuma hakkında velilerin en çok sorduğu 10 soru | Hızlı okuma |
| 47 | Lise öğrencisi için hızlı okuma: ders yükü ve okuma | Hızlı okuma |
| 48 | Dikkat eksikliği mi, dikkat dağınıklığı mı? (uzmana yönlendirme) | Dikkat |
| 49 | Okuma hızını evde artırmak için 4 haftalık plan | Hızlı okuma |
| 50 | Bilsem hazırlığında yapılan 7 hata | Bilsem |
| 51 | Birebir özel ders mi, grup dersi mi? | Matematik |
| 52 | YKS'ye hazırlanan lise öğrencisine haftalık plan | Koçluk |
| 53 | Sihirli Okuma, Dikkat ve Bilsem: hangi program kime uygun? | Ana sayfa |
| 54 | 5. sınıfa geçişte matematikte temel konular | Matematik |
| 55 | Odaklanma için ders çalışma ortamı nasıl düzenlenir? | Dikkat / Koçluk |
| 56 | Bilsem sonrası: tanılanan öğrencide süreç nasıl ilerler? | Bilsem |

## İlk 3 sıra için blog dışı işler (etki sırasıyla)

1. **Google İşletme Profili:** Onay, 16 ilçe hizmet bölgesi, hizmetler, fotoğraflar, düzenli gerçek veli yorumları. "sakarya X" aramalarında harita kutusu en üstte çıkar.
2. **Sihirli genel merkezinin bayi sayfalarından bağlantı:** sihirliokuma.com, sihirlidikkat.com, sihirlibilsem.com.tr.
3. **Tutarlı ad, adres, telefon:** Yandex, Apple, Bing, ÖğretmenBulun, Superprof, Facebook, Instagram.
4. **Yerel bahsetmeler:** Yerel basın bülteni, okul ve veli semineri.
5. **Search Console:** Ayda bir sorgu ve sıralama kontrolü; 4–15. sıradaki sayfalar için içerik güçlendirme.

## Oyun sayfalarının hedef kelimeleri (blog yazıları bunlarla yarışmasın, bağlantı versin)

| Sayfa | Hedef |
|---|---|
| /oyunlar/ | eğitici oyunlar, ücretsiz eğitici oyunlar |
| /oyunlar/bilsem/ | bilsem oyunları, bilsem oyunu, bilsem zekâ oyunları, bilsem online oyun |
| /oyunlar/dikkat/ | dikkat oyunları, online dikkat oyunları |
| /oyunlar/okuma/ | okuma oyunları, hece oyunu, kelime avı |

Metinler `_kaynak/oyunlar_seo.py` içinde; oyun index.html dosyalarında SEO ve BILGI işaretleri arasını elle değiştirmeyin.
"Zekâ oyunları ve dikkat" yazısı /oyunlar/bilsem/ ve /oyunlar/dikkat/ sayfalarına bağlantı versin.

## Bilsem kelime kümesi (site sahibinin isteği, 01.01.2027)

| Kelime | Sayfa |
|---|---|
| bilsem oyunları, bilsem oyunu | /oyunlar/bilsem/ |
| bilsem geliştirici oyunlar, zekâ geliştirici oyunlar, bilsem etkinlikleri | /blog/bilsem-gelistirici-oyunlar/ |
| bilseme nasıl çalışılır, bilseme nasıl hazırlanılır, bilsem çalışma | /blog/bilseme-nasil-calisilir/ |
| bilsem örüntü / küp / matris / döndürme / şifre soruları | takvimde 57, 58, 59, 61, 64 |
| bilsem tablet sınavı, bilsem 1. sınıf çalışma | takvimde 62, 66 |

Parantez içinde oyun adı yazan satırlarda: yazı o oyuna bağlam içinde bağlantı versin, en az iki çözümlü özgün örnek içersin (örneklerin cevabı kontrol edilsin). Parantez içi başlığa yazılmaz. "Çıkmış soru" ifadesi kullanılmaz; MEB soruları yayımlamıyor.
