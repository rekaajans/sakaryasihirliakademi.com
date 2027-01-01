"""Oyun sayfalarının SEO bölümü: <title>, açıklama, paylaşım etiketleri, yapılandırılmış veri ve oyun ekranının altındaki bilgi metni.
Oyunların kendisine dokunmaz; yalnızca <!--SEO--> ... <!--/SEO--> ve <!--BILGI--> ... <!--/BILGI--> arasını yazar.
Tek başına: python3 _kaynak/oyunlar_seo.py   (sayfalar.py de her derlemede çağırır)"""
import html, json, os, re

SITE = "https://sakaryasihirliakademi.com"
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = "1"  # bilgi.css önbellek sürümü

ORTAK_SSS = [
    ("Oyunlar ücretsiz mi, üyelik gerekiyor mu?", "Oyunların tamamı ücretsizdir; üyelik, e-posta ya da şifre istenmez. Çocuk bir takma ad ve sınıfını seçip oynamaya başlar."),
    ("Telefonda ve tablette çalışıyor mu?", "Evet. Oyunlar telefon, tablet ve bilgisayarın tarayıcısında açılır, uygulama indirmek gerekmez."),
    ("Çocuğumun gerçek adı görünür mü?", "Gerçek ad istenmez. Yarış tablosunda takma ad, sınıf ve puan herkese açık görünür; bu yüzden çocuğunuzun adını ve soyadını yazmamasını öneririz."),
]

SAYFA = {
"": dict(
    ad="Eğitici Oyunlar", gorsel="oyunlar",
    title="Eğitici Oyunlar: Ücretsiz Zekâ, Dikkat ve Okuma Oyunları",
    desc="İlkokul ve ortaokul için 27 ücretsiz eğitici oyun: Bilsem zekâ oyunları, dikkat oyunları ve okuma oyunları. Üyelik ve indirme yok, tarayıcıda hemen oyna.",
    h1="Ücretsiz eğitici oyunlar: zekâ, dikkat ve okuma",
    giris=["Sihirli Akademi'nin eğitici oyunları, 1-8. sınıf öğrencileri için hazırlanmış 27 kısa oyundan oluşur. Oyunlar üç dünyaya ayrılır: Bilsem'e ilgi duyan ilkokul öğrencileri için zekâ oyunları, odaklanma için dikkat oyunları ve okuma becerisi için okuma oyunları.",
           "Hepsi tarayıcıda açılır. Üyelik, indirme ve ücret yoktur. Sorular seçilen sınıfa göre değişir, seviye ilerledikçe zorlaşır."],
    dunya=[("bilsem/", "Zekâ Adaları: Bilsem oyunları", "1, 2 ve 3. sınıf. Örüntü, matris, küp sayma, döndürme, ayna, hafıza ve şifre soruları.", "Bilsem oyunlarını aç"),
           ("dikkat/", "Dikkat Galaksisi: dikkat oyunları", "1-8. sınıf. Farkı bul, sayı avı, labirent, gölge bulma, sıra hatırlama ve kural değiştirme.", "Dikkat oyunlarını aç"),
           ("okuma/", "Kitap Diyarı: okuma oyunları", "1-8. sınıf. Harf ve hece çalışmaları, kelime avı, göz takibi, eş ve zıt anlam, okuduğunu anlama.", "Okuma oyunlarını aç")],
    bolum=[("Hangi oyunla başlamalı?", "<ul><li><b>Harfleri karıştıran ya da heceleyerek okuyan çocuk:</b> <a href=\"/oyunlar/okuma/\">Kitap Diyarı</a>'ndaki Harf Avı ve Hece Treni.</li><li><b>Ödev başında çabuk dağılan çocuk:</b> <a href=\"/oyunlar/dikkat/\">Dikkat Galaksisi</a>'ndeki Farkı Bul ve Dur Geç.</li><li><b>Mantık ve şekil sorularını seven çocuk:</b> <a href=\"/oyunlar/bilsem/\">Zekâ Adaları</a>'ndaki Örüntü ve Matris.</li></ul>"),
           ("Oyunlardan nasıl verim alınır?", "<p>Uzun tek bir oturum yerine 10-15 dakikalık kısa oturumları tercih edin. Çocuğunuz yanlış yaptığında doğru cevabı söylemeden önce “Nasıl düşündün?” diye sorun. Ekran süresini sınırlı tutun ve oyunu kâğıt kalemle yapılan etkinliklerle dengeleyin. Ekransız fikirler için <a href=\"/blog/dikkat-gelistirme-oyunlari/\">evde 10 dakikalık dikkat etkinlikleri</a> yazımıza bakabilirsiniz.</p>")],
    sss=[("Oyunlar hangi sınıflar için uygun?", "Zekâ Adaları 1, 2 ve 3. sınıflar içindir. Dikkat Galaksisi ve Kitap Diyarı 1. sınıftan 8. sınıfa kadar oynanabilir; sorular seçilen sınıfa göre değişir.")],
    prog=None),
"bilsem": dict(
    ad="Zekâ Adaları", gorsel="oyun-bilsem", sinif="1, 2 ve 3. sınıf", yas="6-9", tema="Bilsem hazırlık, mantık ve görsel zekâ",
    title="Bilsem Oyunları: 1, 2, 3. Sınıf Ücretsiz Zekâ Oyunları",
    desc="1, 2 ve 3. sınıflar için ücretsiz Bilsem zekâ oyunları: örüntü, matris, küp sayma, döndürme, ayna, hafıza ve şifre. 5 seviye ve süreli deneme, üyeliksiz.",
    h1="Bilsem oyunları: 1, 2 ve 3. sınıflar için zekâ oyunları",
    giris=["Zekâ Adaları, Bilsem sürecine ilgi duyan ilkokul öğrencileri için hazırlanmış dokuz zekâ oyunudur. Örüntü, matris, küp sayma ve zihinde döndürme gibi soru türleriyle çocuk mantık yürütmeye ve şekilleri zihninde canlandırmaya alışır.",
           "Oyun ücretsizdir ve tarayıcıda açılır. Süre ve zorluk seçilen sınıfa göre ayarlanır; küçük sınıflara daha fazla süre verilir."],
    oyun=[("Örüntü", "Sıranın nasıl ilerlediğini bulup soru işaretine gelecek kartı seçer. Kural bulmayı çalıştırır."),
          ("Matris", "Tablonun satır ve sütunlarındaki gizli kurala göre boş kutuyu tamamlar."),
          ("Küp Sayma", "Üç boyutlu küp kulesinde görünmeyen küpleri de hesaba katarak toplamı bulur."),
          ("Döndürme", "Bir şekli zihninde çevirir ve dönmüş hâlini tanır."),
          ("Görünüm", "Küp kulesinin önden, yandan ya da üstten nasıl görüneceğini hayal eder."),
          ("Ayna", "Resmin aynadaki yansımasını seçer. Yön ve simetri algısını çalıştırır."),
          ("Hafıza", "Yanan taşların sırasını aklında tutar ve aynı sırayla dokunur."),
          ("Dikkat", "Birbirine benzeyen kutular arasında farklı olanı bulur."),
          ("Şifre", "Şekillerin yerine geçen gizli sayıları işlemlerden çıkarır.")],
    bolum=[("Bilsem çalışmasında oyunlar nasıl kullanılır?", "<p>Bilsem geliştirici oyunlar, kısa ve düzenli kullanıldığında daha yararlıdır. Günde 10 dakika bir oyun oynayıp ardından çocuğa “Nasıl buldun?” diye sormak iyi bir başlangıçtır. Haftalık düzen için <a href=\"/blog/bilseme-nasil-calisilir/\">Bilsem'e nasıl çalışılır?</a>, ekransız seçenekler için <a href=\"/blog/bilsem-gelistirici-oyunlar/\">Bilsem geliştirici oyunlar</a> yazımıza bakın.</p>"),
           ("Seviyeler ve deneme sınavı", "<p>Her oyunda beş seviye vardır ve yeni seviye, sorulardan yeterince doğru yapınca açılır. Soru türlerini karışık çözmek isteyenler süreli deneme bölümünü kullanabilir. Denemeyi nasıl yorumlayacağınızı <a href=\"/blog/bilsem-deneme-sinavi/\">Bilsem deneme sınavı</a> yazımızda anlattık.</p>"),
           ("Gerçek Bilsem sınavının yerine geçer mi?", "<p>Hayır. Zekâ Adaları MEB'in resmî uygulaması değildir ve sonucu öngörmez. Amacı, çocuğun benzer soru türleriyle eğlenerek tanışmasıdır. Resmî süreci <a href=\"/blog/bilsem-sinavi-nedir-surec-nasil-isler/\">Bilsem sınavı nedir, süreç nasıl işler?</a> yazısında, güncel tarihleri <a href=\"/sihirli-bilsem/\">Sihirli Bilsem</a> sayfasında bulabilirsiniz.</p>")],
    sss=[("Bilsem oyunları kaçıncı sınıflar için?", "İlkokul 1, 2 ve 3. sınıflar içindir. Çocuk sınıfını seçtiğinde soruların zorluğu ve süresi ona göre değişir.")],
    prog=("/sihirli-bilsem/", "Sakarya'da Bilsem hazırlık", "Oyunların ötesinde düzenli ve takip edilen bir çalışma isterseniz, Sakarya'daki merkezimizde Sihirli Bilsem programını uyguluyoruz.")),
"dikkat": dict(
    ad="Dikkat Galaksisi", gorsel="oyun-dikkat", sinif="1-8. sınıf", yas="6-14", tema="Dikkat, odaklanma ve görsel tarama",
    title="Dikkat Oyunları: 1-8. Sınıf Ücretsiz Online Oyna",
    desc="1-8. sınıflar için ücretsiz online dikkat oyunları: farkı bul, sayı avı, labirent, gölge bulma, dur geç ve sıra hatırlama. Üyelik yok, tarayıcıda hemen oyna.",
    h1="Online dikkat oyunları: 1-8. sınıflar için",
    giris=["Dikkat Galaksisi, ilkokul ve ortaokul öğrencileri için hazırlanmış dokuz online dikkat oyunudur. Her gezegen dikkatin başka bir yönünü çalıştırır: aranan şeyi kalabalıkta bulmak, acele etmeden beklemek, sırayı akılda tutmak ya da değişen kurala uymak gibi.",
           "Oyunlar ücretsizdir, üyelik gerekmez. Birinci sınıf öğrencisi ile sekizinci sınıf öğrencisine aynı sorular gelmez; zorluk sınıfa ve seviyeye göre artar."],
    oyun=[("Farkı Bul", "İki resim arasındaki tek farkı arar. Ayrıntıya bakma ve karşılaştırma ister."),
          ("Sayı Avı", "Karışık tablodaki sayıları sırayla bulur. Görsel taramayı çalıştırır."),
          ("Hedefi Yakala", "Örneğin aynısı olan her şeye dokunur, benzerlerine aldanmaz."),
          ("Dur Geç", "Doğru şekil gelince dokunur, yanlış şekil gelince bekler. Acele tepkiyi durdurmayı çalıştırır."),
          ("Renk Oyunu", "İlk gördüğüne aldanmadan soruda istenen cevabı seçer."),
          ("Gölge Bul", "Renkli resmin gölgesini kenarlarına ve yönüne bakarak bulur."),
          ("Labirent", "Roketi gezegene götürecek yolu önce gözüyle takip eder."),
          ("Sıra Bende", "Resimlerin geliş sırasını aklında tutar, bazen sondan başa tekrar eder."),
          ("Kural Değişti", "Kural değiştikçe yeni kurala uyar. Zihinsel esnekliği çalıştırır.")],
    bolum=[("Dikkat oyunları ne işe yarar?", "<p>Bu oyunlar çocuğa bir işe odaklanma, sıra takip etme ve kurala uyma alıştırması yaptırır. Günlük hayattaki etkisi için uyku, düzenli çalışma ve ekransız etkinlikler de gerekir. Evde yapılacaklar için <a href=\"/blog/dikkat-gelistirme-oyunlari/\">malzemesiz dikkat geliştirme oyunları</a> ve <a href=\"/blog/odev-basinda-dikkati-dagilan-cocuk/\">ödev başında dikkati dağılan çocuk</a> yazılarımızı okuyabilirsiniz.</p>"),
           ("Oyun sonucu tanı koyar mı?", "<p>Hayır. Puanlar yalnızca oyundaki başarıyı gösterir; dikkat eksikliği tanısı koymaz ve uzman değerlendirmesinin yerini almaz. Dikkat sorunları okulu ve günlük yaşamı belirgin biçimde etkiliyorsa bir çocuk ve ergen ruh sağlığı uzmanına danışın.</p>")],
    sss=[("Dikkat oyunları kaç yaş için uygun?", "Oyunlar 1. sınıftan 8. sınıfa kadar, yaklaşık 6-14 yaş için hazırlandı. Okumaya yeni başlayan çocuklar için yönergeler sesli de okunur.")],
    prog=("/sihirli-dikkat/", "Sakarya'da dikkat eğitimi", "Dikkatin hangi alanda desteklenmesi gerektiğini ölçerek ilerlemek isterseniz, Sakarya'daki merkezimizde Sihirli Dikkat programını uyguluyoruz.")),
"okuma": dict(
    ad="Kitap Diyarı", gorsel="oyun-okuma", sinif="1-8. sınıf", yas="6-14", tema="Okuma, kelime bilgisi ve okuduğunu anlama",
    title="Okuma Oyunları: 1-8. Sınıf Hece, Kelime ve Anlama",
    desc="1-8. sınıflar için ücretsiz okuma oyunları: harf avı, hece birleştirme, kelime avı, göz takibi, eş ve zıt anlam, cümle kurma ve okuduğunu anlama. Üyelik yok.",
    h1="Okuma oyunları: heceden okuduğunu anlamaya",
    giris=["Kitap Diyarı, 1-8. sınıf öğrencileri için hazırlanmış dokuz okuma oyunudur. Okumaya yeni geçen çocuk harf ve hecelerle çalışır; büyük sınıflar kelime gruplarını bir bakışta okumayı, eş ve zıt anlamlıları ve metin sorularını dener.",
           "Oyundaki bütün metinler özgün yazıldı ve kelimeler sınıf düzeyine göre seçildi. Oynamak ücretsizdir, üyelik gerekmez."],
    oyun=[("Harf Avı", "b ile d, m ile n gibi karışan harfleri ayırt eder. Büyük sınıflarda benzer kelimeleri arar."),
          ("Hece Treni", "İpucunu okuyup heceleri doğru sıraya dizer ve kelimeyi kurar."),
          ("Kelime Avı", "Harflerin arasına gizlenmiş kelimeyi bulup parmağıyla çizer."),
          ("Şimşek Kelime", "Bir an görünüp kaybolan yazıyı tanır. Kelimeyi bir bakışta okumayı çalıştırır."),
          ("Göz Takibi", "Yıldızı yalnızca gözüyle izler, durduğu yerlerdeki yazıları birleştirir."),
          ("Eş ve Zıt", "Kelimenin eş ya da zıt anlamlısını seçer. Kelime dağarcığını çalıştırır."),
          ("Cümle Kur", "Karışık kelimeleri anlamlı bir cümleye dönüştürür."),
          ("Eksik Kelime", "Boşluğa anlamca en uygun kelimeyi yerleştirir."),
          ("Oku Anla", "Kısa bir metin okur ve sorusunu cevaplar. Okuduğunu anlamayı çalıştırır.")],
    bolum=[("Sınıfa göre hangi oyun?", "<ul><li><b>1-2. sınıf:</b> Harf Avı, Hece Treni ve Kelime Avı. Heceleyerek okuyan çocuk için <a href=\"/blog/hece-hece-okuyan-cocuk/\">hece hece okuyan çocuk</a> yazısına da bakın.</li><li><b>3-4. sınıf:</b> Eş ve Zıt, Cümle Kur ve Oku Anla.</li><li><b>5-8. sınıf:</b> Şimşek Kelime, Göz Takibi ve Oku Anla.</li></ul>"),
           ("Bu oyunlar hızlı okuma kazandırır mı?", "<p>Oyunlar kelimeyi çabuk tanıma ve satırı gözle takip etme gibi becerilere alıştırma sağlar; tek başına hızlı okuma eğitimi değildir. Çocuğunuzun başlangıç noktasını <a href=\"/blog/okuma-hizi-nasil-olculur/\">okuma hızı nasıl ölçülür?</a> yazısındaki yöntemle evde bulabilirsiniz.</p>")],
    sss=[("Okuma oyunları kaçıncı sınıflar için?", "1. sınıftan 8. sınıfa kadar oynanabilir. Kelimeler ve metinler dört düzeye ayrılır: 1-2, 3-4, 5-6 ve 7-8. sınıf.")],
    prog=("/sihirli-okuma/", "Sakarya'da hızlı okuma kursu", "Okuma hızını ve anlamayı ölçerek ilerleyen bir program isterseniz, Sakarya'daki merkezimizde Sihirli Okuma eğitimi veriyoruz.")),
}


def veri(k, s):
    adres = f"{SITE}/oyunlar/" + (k + "/" if k else "")
    gorsel = f"{SITE}/assets/img/oyun/{s['gorsel']}.jpg"
    kurum = {"@type": "EducationalOrganization", "@id": SITE + "/#kurum", "name": "Sihirli Akademi Sakarya", "url": SITE + "/"}
    yol = [("Ana Sayfa", SITE + "/"), ("Eğitici Oyunlar", SITE + "/oyunlar/")] + ([(s["ad"], adres)] if k else [])
    g = [kurum, {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": a, "item": u} for i, (a, u) in enumerate(yol)]}]
    if k:
        g.append({"@type": ["VideoGame", "WebApplication"], "@id": adres + "#oyun", "name": s["ad"], "url": adres, "image": gorsel,
                  "description": s["desc"], "inLanguage": "tr", "applicationCategory": "GameApplication", "operatingSystem": "Web",
                  "gamePlatform": "Web tarayıcı", "genre": "Eğitici oyun", "isAccessibleForFree": True,
                  "offers": {"@type": "Offer", "price": "0", "priceCurrency": "TRY"},
                  "typicalAgeRange": s["yas"], "educationalLevel": s["sinif"], "about": s["tema"],
                  "audience": {"@type": "EducationalAudience", "educationalRole": "student"},
                  "publisher": {"@id": SITE + "/#kurum"}})
    else:
        g.append({"@type": "CollectionPage", "@id": adres, "url": adres, "name": s["title"], "description": s["desc"],
                  "inLanguage": "tr", "image": gorsel, "publisher": {"@id": SITE + "/#kurum"},
                  "mainEntity": {"@type": "ItemList", "itemListElement": [
                      {"@type": "ListItem", "position": i + 1, "name": a, "url": adres + u} for i, (u, a, _, _) in enumerate(s["dunya"])]}})
    g.append({"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": c}} for q, c in s["sss"] + ORTAK_SSS]})
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False).replace("</", "<\\/")


def bas(k, s):
    e = lambda x: html.escape(x, quote=True)
    adres = f"{SITE}/oyunlar/" + (k + "/" if k else "")
    return f"""<!--SEO-->
<title>{e(s['title'])}</title>
<meta name="description" content="{e(s['desc'])}">
<link rel="canonical" href="{adres}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="Sihirli Akademi Sakarya">
<meta property="og:title" content="{e(s['title'])}"><meta property="og:description" content="{e(s['desc'])}"><meta property="og:url" content="{adres}">
<meta property="og:image" content="{SITE}/assets/img/oyun/{s['gorsel']}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(s['ad'])} oyun ekranı">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/oyunlar/ortak/bilgi.css?v={V}">
<script type="application/ld+json">{veri(k, s)}</script>
<!--/SEO-->"""


def bilgi(k, s):
    yol = '<a href="/">Ana Sayfa</a> › ' + (f'<a href="/oyunlar/">Eğitici Oyunlar</a> › <span>{s["ad"]}</span>' if k else "<span>Eğitici Oyunlar</span>")
    o = [f'<!--BILGI-->\n<main id="bilgi">\n<a class="b-in" href="#bilgi">Veliler için: oyunlar hakkında <span aria-hidden="true">↓</span></a>\n<div class="b-ic">\n<nav class="b-yol" aria-label="Sayfa yolu">{yol}</nav>\n<h1>{s["h1"]}</h1>']
    o += [f"<p>{p}</p>" for p in s["giris"]]
    if k:
        o.append(f'<h2>{s["ad"]}\'{"ndeki" if k == "dikkat" else "ndaki"} 9 oyun</h2>\n<ol class="b-oy">' + "".join(f"<li><h3>{a}</h3><p>{t}</p></li>" for a, t in s["oyun"]) + "</ol>")
    else:
        o.append('<h2>Üç oyun dünyası</h2>\n<div class="b-du">' + "".join(f'<div><h3><a href="{u}">{a}</a></h3><p>{t}</p><a href="{u}">{l}</a></div>' for u, a, t, l in s["dunya"]) + "</div>")
    o += [f"<h2>{b}</h2>\n{m}" for b, m in s["bolum"]]
    o.append("<h2>Sık sorulan sorular</h2>\n" + "".join(f"<details><summary>{q}</summary><p>{c}</p></details>" for q, c in s["sss"] + ORTAK_SSS))
    if k:
        u, a, t = s["prog"]
        o.append(f'<div class="b-pr"><h2>{a}</h2><p>{t}</p><a class="b-dg" href="{u}">Programı incele</a> <a href="/iletisim/">İletişim ve adres</a></div>')
        o.append('<h2>Diğer oyunlar</h2>\n<ul>' + "".join(f'<li><a href="/oyunlar/{x}/">{SAYFA[x]["ad"]}</a>: {SAYFA[x]["tema"]} ({SAYFA[x]["sinif"]})</li>' for x in ("bilsem", "dikkat", "okuma") if x != k) + "</ul>")
    else:
        o.append('<div class="b-pr"><h2>Sakarya\'da yüz yüze eğitim</h2><p>Oyunlarda sevdiği alanı düzenli bir programla sürdürmek isteyen öğrencilere Sakarya\'daki merkezimizde <a href="/sihirli-okuma/">hızlı okuma</a>, <a href="/sihirli-dikkat/">dikkat eğitimi</a> ve <a href="/sihirli-bilsem/">Bilsem hazırlık</a> programları uyguluyoruz.</p><a class="b-dg" href="/iletisim/">İletişim ve adres</a></div>')
    o.append('<p class="b-alt">© Sihirli Akademi Sakarya · <a href="/blog/">Blog</a> · <a href="/gizlilik/">Gizlilik ve KVKK</a></p>\n</div>\n</main>\n<!--/BILGI-->')
    return "\n".join(o)


def yaz():
    for k, s in SAYFA.items():
        f = os.path.join(KOK, "oyunlar", k, "index.html")
        h = open(f, encoding="utf-8").read()
        if "<!--SEO-->" not in h:  # ilk kurulum: eski etiketleri kaldır, yer işaretlerini ve ekran kabını koy
            h = re.sub(r"<title>.*?</title>\n?", "", h, flags=re.S)
            h = re.sub(r'<meta (name="description"|property="og:[^"]+")[^>]*>\n?', "", h)
            h = re.sub(r'<link rel="canonical"[^>]*>\n?', "", h)
            h = h.replace("</head>", "<!--SEO--><!--/SEO-->\n</head>", 1)
            h = h.replace('<header id="site">', '<div id="ekran">\n<header id="site">', 1)
            h = re.sub(r'(<div id="app">.*?</div>)\n(<script)', r"\1\n</div>\n<!--BILGI--><!--/BILGI-->\n\2", h, count=1, flags=re.S)
        h = re.sub(r"<!--SEO-->.*?<!--/SEO-->", lambda m: bas(k, s), h, flags=re.S)
        h = re.sub(r"<!--BILGI-->.*?<!--/BILGI-->", lambda m: bilgi(k, s), h, flags=re.S)
        assert h.count('id="ekran"') == 1 and h.count('id="bilgi"') == 1, f
        open(f, "w", encoding="utf-8").write(h)
        print(f"yazıldı: /oyunlar/{k} ({len(s['title'])} / {len(s['desc'])} karakter)")


if __name__ == "__main__":
    yaz()
