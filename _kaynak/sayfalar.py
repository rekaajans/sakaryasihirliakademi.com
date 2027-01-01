# -*- coding: utf-8 -*-
"""Tüm sayfaları üretir. Depo kökünde çalıştırın:  python3 _kaynak/sayfalar.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sablon import *

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def yaz(key, html):
    path = url(key)
    hedef = os.path.join(KOK, path.strip("/"), "index.html") if path.strip("/") else os.path.join(KOK, "index.html")
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    with open(hedef, "w", encoding="utf-8") as f:
        f.write(html)
    print("yazıldı:", hedef.replace(KOK, ""))


# =====================================================================
# ANA SAYFA
# =====================================================================
def ana_sayfa():
    planets = "".join(
        f'<a href="{url(p[0])}" class="planet" style="--a:{i*72}deg;--c:{p[3]}"><span>{ic(p[5])}<em>{p[1].replace("Sihirli ","")}</em></span></a>'
        for i, p in enumerate(PROGS))
    cards_txt = {
        "matematik-ozel-dersi": "Matematik öğretmenimizle birebir ve küçük grup dersler. Ezber yok, mantık var.",
        "ogrenci-koclugu": "Kişiye özel çalışma planı, haftalık takip ve verimli ders çalışma alışkanlığı.",
        "sihirli-okuma": "Okuma hızını ve anlama oranını ölçen, seviye seviye geliştiren hızlı okuma programı.",
        "sihirli-dikkat": "13 bilişsel alanı ölçen, 158 etkinlikle kişisel çalışma listesi oluşturan sistem.",
        "sihirli-bilsem": "1–3. sınıflar için merak uyandıran, düşündüren özgün beceri etkinlikleri.",
    }
    cards = "".join(
        f'''<a href="{url(p[0])}" class="card tilt reveal" style="--c:{p[3]}">
        <div class="card-ic">{ic(p[5])}</div><h3>{p[2]}</h3><p>{cards_txt[p[0]]}</p>
        <span class="more">Sayfayı incele {ic("i-arrow")}</span></a>''' for p in PROGS)

    show = [
        ("matematik-ozel-dersi", "Matematik korkulacak değil, <span class=\"u\">keşfedilecek</span> bir dünya.",
         "Eğitmenimiz bir matematik öğretmeni. Önce eksik halkaları buluyor, sonra konuyu öğrencinin anlayacağı dilde, adım adım tamamlıyoruz.",
         ["Seviye tespitiyle başlayan kişisel ders planı", "İlkokuldan liseye okul derslerine destek", "LGS ve YKS matematik hazırlığı"]),
        ("ogrenci-koclugu", "Doğru plan, düzenli takip, <span class=\"u\">kalıcı başarı.</span>",
         "Çok çalışmak her zaman yetmez; doğru çalışmak gerekir. Hedef koyuyor, haftalık planı birlikte hazırlıyor ve her adımda öğrencinin yanında oluyoruz.",
         ["Kişiye özel haftalık çalışma programı", "Verimli çalışma teknikleri ve zaman yönetimi", "Deneme analizi ve veli iş birliği"]),
        ("sihirli-okuma", "Daha hızlı oku, <span class=\"u\">daha iyi anla.</span>",
         "Göz egzersizleri, okuma oyunları ve zamanlı alıştırmalarla okuma hızı ve anlama oranı birlikte gelişir. Her egzersizden sonra skor, her hafta gelişim grafiği.",
         ["Başlangıç, Orta, İleri ve Profesyonel seviyeler", "Kelime/dakika ve anlama yüzdesi ölçümü", "Sınavlarda zamana karşı avantaj"]),
        ("sihirli-dikkat", "Ölç. Yönlendir. <span class=\"u\">Takip et.</span>",
         "13 bilişsel alanı ölçen bataryalarla çocuğunuzun güçlü ve gelişime açık yönlerini görüyor, ihtiyacına göre kişisel etkinlik listesi hazırlıyoruz.",
         ["3 ölçme bataryası, 158 etkinlik", "1–12. sınıf, sınıf düzeyine uygun içerik", "Etiket yok, uydurma skor yok"]),
        ("sihirli-bilsem", "Merak et. Dene. <span class=\"u\">Keşfet.</span>",
         "1–3. sınıf öğrencileri için örüntü, görsel düşünme ve problem çözme becerilerini oyun tadında geliştiren özgün etkinlikler.",
         ["1–3. sınıflara özel beceri etkinlikleri", "Örüntü, mantık ve görsel-uzamsal düşünme", "Hata yapmaktan korkmadan keşfetme"]),
    ]
    rows = ""
    for i, (slug, h, t, bl) in enumerate(show):
        p = PROG[slug]
        vis = f'<img src="/assets/logo/{p[6]}.svg" alt="{p[2]}" class="lg-d"><img src="/assets/logo/{p[6]}-beyaz.svg" alt="" class="lg-l">' if p[6] else f'<div class="sc-ic">{ic(p[5])}</div><b>{p[2]}</b>'
        li = "".join(f"<li>{ic('i-check')}{x}</li>" for x in bl)
        rows += f'''<div class="srow{' rev' if i % 2 else ''}" style="--c:{p[3]};--c2:{p[4]}">
      <a href="{url(slug)}" class="svis reveal" aria-label="{p[2]}">
        <div class="svis-in">{vis}</div>
        <span class="sh1"></span><span class="sh2"></span><span class="sh3"></span>
      </a>
      <div class="stxt reveal">
        <span class="tag">{p[2]}</span>
        <h3>{h}</h3>
        <p>{t}</p>
        <ul class="feats">{li}</ul>
        <a href="{url(slug)}" class="btn btn-c">Detaylı incele {ic("i-arrow","ic")}</a>
      </div>
    </div>'''

    why = [
        ("i-target", "Önce ölçüyoruz", "Tahminle değil; seviye testleri ve bilişsel ölçümlerle başlıyoruz."),
        ("i-user", "Kişiye özel plan", "Her çocuğun hızı farklı. Planı çocuğa göre kuruyoruz, çocuğu plana uydurmuyoruz."),
        ("i-layers", "Beş program tek çatı", "Matematik, koçluk, okuma, dikkat ve Bilsem birbirini destekleyecek şekilde bir arada."),
        ("i-trend", "Görünür gelişim", "Skorlar, grafikler ve düzenli geri bildirimle gelişimi birlikte izliyoruz."),
        ("i-heart", "Etiket yok, baskı yok", "Çocuklara “yetersiz” damgası vurmuyoruz; her denemeyi öğrenme fırsatı sayıyoruz."),
        ("i-users", "Veliyle iş birliği", "Veliyi sürecin her adımında bilgilendiriyor, evde yapılabilecekleri birlikte planlıyoruz."),
    ]
    why_html = "".join(f'<div class="icard tilt reveal"><div class="card-ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in why)

    body = f"""<section class="hero" id="top">
  <canvas id="stars"></canvas>
  <div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div>
  <div class="container hero-in">
    <div class="hero-text">
      <h1 class="kicker reveal">Sihirli Akademi Sakarya · Hızlı Okuma, Dikkat Eğitimi, Bilsem ve Matematik</h1>
      <p class="h1 reveal">Çocuğunuzun<br><span class="rotator" id="rotator"><span>okuma hızını</span></span><br>sihirli bir dokunuşla geliştiriyoruz.</p>
      <p class="lead reveal">Matematik özel dersi, öğrenci koçluğu, Sihirli Okuma, Sihirli Dikkat ve Sihirli Bilsem programları tek çatı altında. Ölçüyoruz, planlıyoruz, birlikte büyüyoruz.</p>
      <div class="hero-cta reveal">
        <a href="#programlar" class="btn btn-gold magnetic">Programları Keşfet {ic('i-arrow','ic')}</a>
        <a href="{wa_link('Merhaba, Sihirli Akademi hakkında bilgi almak istiyorum.')}" target="_blank" rel="noopener" class="btn btn-ghost btn-wa magnetic">{ic('i-wa','ic')} WhatsApp'tan Yaz</a>
      </div>
    </div>
    <div class="orbit-wrap reveal">
      <div class="orbit-ring r1"></div><div class="orbit-ring r2"></div>
      <div class="orbit-core"><img src="/assets/logo/akademi-beyaz.svg" alt=""></div>
      <div class="orbit">{planets}</div>
    </div>
  </div>
  <a href="#programlar" class="scroll-hint" aria-label="Aşağı kaydır"><span></span></a>
</section>

<div class="mq-kap"><div class="marquee" aria-hidden="true"><div class="marquee-track">
  {''.join('<span>' + w + '</span><i>✦</i>' for w in ['Matematik','Öğrenci Koçluğu','Hızlı Okuma','Dikkat','Bilsem','Özgüven','Merak et. Dene. Keşfet.']*2)}
</div></div></div>

<section class="section" id="programlar">
  <div class="container">
    {sec_head('Programlarımız', 'Beş program, <span class="hl">tek hedef:</span> mutlu ve başarılı çocuklar', 'Her çocuk farklıdır. Önce tanıyor, sonra ona en uygun programı birlikte seçiyoruz.')}
    <div class="cards">{cards}</div>
  </div>
</section>

<section class="section showcase">
  <div class="container">
    {sec_head('Yakından tanıyın', 'Her program, <span class="hl">ayrı bir dünya</span>')}
    {rows}
  </div>
</section>

<section class="stats">
  <div class="container stats-in">
    <div class="stat reveal"><b data-count="5">0</b><span>program tek çatı altında</span></div>
    <div class="stat reveal"><b data-count="158">0</b><span>Sihirli Dikkat etkinliği</span></div>
    <div class="stat reveal"><b data-count="13">0</b><span>ölçülen bilişsel alan</span></div>
    <div class="stat reveal"><b data-count="4">0</b><span>okuma seviyesi</span></div>
  </div>
</section>

<section class="section">
  <div class="container">
    {sec_head('Neden Sihirli Akademi?', 'Fark, <span class="hl">yaklaşımda</span>')}
    <div class="igrid">{why_html}</div>
  </div>
</section>

<section class="section soft" id="surec">
  <div class="container">
    {sec_head('Nasıl çalışıyoruz?', 'Dört adımda <span class="hl">sihirli yolculuk</span>')}
    <div class="steps">
      <div class="step reveal"><b>01</b><h3>Tanışma</h3><p>Veli ve öğrenciyle ön görüşme yapıyor, beklentileri dinliyoruz.</p></div>
      <div class="step reveal"><b>02</b><h3>Ölçüm</h3><p>Seviye testleri ve bilişsel ölçümlerle güçlü ve gelişime açık yönleri görüyoruz.</p></div>
      <div class="step reveal"><b>03</b><h3>Kişisel plan</h3><p>Sonuçlara göre programı ve çalışma planını çocuğunuza özel hazırlıyoruz.</p></div>
      <div class="step reveal"><b>04</b><h3>Takip</h3><p>Düzenli ölçüm ve geri bildirimle gelişimi izliyor, veliyi her adımda bilgilendiriyoruz.</p></div>
    </div>
  </div>
</section>

{faq([
    ("Hangi yaş gruplarıyla çalışıyorsunuz?", "Programa göre değişir. Sihirli Bilsem 1–3. sınıflar, Sihirli Dikkat 1–12. sınıflar içindir. Matematik özel dersi, öğrenci koçluğu ve Sihirli Okuma ilkokuldan liseye kadar öğrencilere açıktır."),
    ("Hangi programın çocuğuma uygun olduğunu nasıl anlarım?", "Ön görüşmede çocuğunuzu tanıyor, gerekirse kısa bir seviye ölçümü yapıyoruz. Ardından size en uygun programı ya da program birleşimini öneriyoruz."),
    ("Birden fazla programa birlikte katılınabilir mi?", "Evet. Programlar birbirini tamamlar; örneğin matematik dersi alan bir öğrenci işlem hızını Sihirli Dikkat ile, paragraf hızını Sihirli Okuma ile destekleyebilir."),
    ("Sihirli platformlar için program indirmek gerekiyor mu?", "Hayır. Sihirli Okuma, Sihirli Dikkat ve Sihirli Bilsem tarayıcıda çalışır; kurulum gerekmez. Öğrenci hesapları kurumumuz üzerinden açılır."),
    ("Ücretler ne kadar?", "Ücretler seçilen programa ve ders sayısına göre değişir. Güncel bilgi için bizi arayabilir ya da WhatsApp'tan yazabilirsiniz."),
])}

{contact_block(sid="iletisim-form")}
"""
    return page("home", "Sihirli Akademi Sakarya | Hızlı Okuma, Dikkat, Bilsem, Matematik",
                "Sakarya'da hızlı okuma kursu, dikkat eğitimi, Bilsem hazırlık, matematik özel ders ve eğitim koçluğu. Adapazarı, Serdivan, Erenler ve tüm ilçelerden öğrencilere.",
                body)


# =====================================================================
# MATEMATİK
# =====================================================================
def matematik():
    s = "matematik-ozel-dersi"
    body = phero(s, 'Sakarya Matematik Özel Ders<br><span class="grad">Korku değil, keşif.</span>',
                 "Sakarya'daki kurumumuzda matematik öğretmenimizle; öğrencinin seviyesine, öğrenme hızına ve hedefine göre planlanan birebir ve küçük grup dersler.",
                 ["Birebir & küçük grup", "İlkokuldan liseye", "LGS / YKS hazırlık", "Düzenli veli bilgilendirme"],
                 "<span>Matematik Özel Dersi</span>")
    body += intro(
        "Matematikte zorlanmanın sebebi çoğu zaman <span class=\"hl\">küçük bir eksik halkadır.</span>",
        ["Matematik birbirine bağlı halkalardan oluşan bir zincir gibidir. Kesirleri tam oturtmamış bir öğrenci oran-orantıda, oran-orantıda zorlanan bir öğrenci problemlerde takılır. Zamanla bu küçük boşluklar büyür ve öğrenci “ben matematiği yapamıyorum” demeye başlar.",
         "Sihirli Akademi'de derse başlamadan önce öğrencinin seviyesini ölçüyor, eksik halkaları tek tek buluyoruz. Ardından konuları doğru sırayla, öğrencinin anlayacağı dilde ve bol örnekle tamamlıyoruz. Amacımız sadece not yükseltmek değil; öğrencinin matematiğe karşı özgüvenini yeniden kazanmasıdır.",
         "Eğitmenimiz bir matematik öğretmeni. Her ders; anlatım, birlikte çözüm ve bağımsız uygulama aşamalarıyla ilerler. Öğrenci dersten “anladım” diyerek değil, “yapabiliyorum” diyerek çıkar."],
        "Derslerimizin üç ilkesi",
        ["<b>Anlamadan geçmek yok:</b> Bir konu oturmadan bir sonrakine geçmiyoruz.",
         "<b>Her ders bir başarı hissi:</b> Kolaydan zora, öğrencinin başarabileceği adımlarla ilerliyoruz.",
         "<b>Ölçülen gelişim:</b> Düzenli kontrol testleriyle ilerlemeyi somut olarak görüyoruz."])
    body += grid_cards("Kimler için?", "Her sınıf düzeyine <span class=\"hl\">uygun destek</span>", None, [
        ("i-shapes", "İlkokul (1–4. sınıf)", "Sayı hissi, dört işlem, çarpım tablosu ve problem okuma becerisi. Sağlam temel, sonraki tüm yılları kolaylaştırır."),
        ("i-layers", "Ortaokul (5–8. sınıf)", "Kesirler, ondalık sayılar, oran-orantı, cebir ve geometri. 8. sınıfta LGS matematik hazırlığı."),
        ("i-award", "Lise (9–12. sınıf)", "Okul derslerine destek, yazılılara hazırlık ve YKS (TYT-AYT) matematik çalışmaları."),
        ("i-trend", "Zorlanan & ileri gitmek isteyen", "Eksiklerini kapatmak isteyen öğrenciler kadar, seviyesinin üstüne çıkmak isteyen meraklı öğrenciler de."),
    ], cls="who4")
    body += grid_cards("Neler kazandırır?", "Matematikle <span class=\"hl\">barışan</span> öğrenciler", None, [
        ("i-layers", "Sağlam temel", "Eksik konular doğru sırayla tamamlanır; yeni konular sağlam bir zemine oturur."),
        ("i-search", "Problem çözme stratejisi", "Soruyu okuma, verileri ayırma, yol seçme ve sonucu kontrol etme alışkanlığı."),
        ("i-zap", "İşlem hızı ve doğruluk", "Zihinden işlem pratikleriyle hem hızlanır hem dikkatsizlik hataları azalır."),
        ("i-clock", "Sınav taktikleri", "Süre yönetimi, soru seçimi ve deneme analizleriyle sınavda soğukkanlılık."),
        ("i-smile", "Matematik özgüveni", "“Yapamıyorum” düşüncesinin yerini “deneyebilirim” cesareti alır."),
        ("i-calendar", "Düzenli çalışma alışkanlığı", "Ödev ve tekrar düzeniyle matematik günlük rutinin parçası olur."),
    ], soft=True)
    body += timeline("Nasıl işliyor?", "Dersten derse <span class=\"hl\">planlı ilerleme</span>", [
        ("Tanışma ve seviye tespiti", "Öğrenciyle tanışıyor, kısa bir seviye testiyle güçlü ve eksik konuları belirliyoruz."),
        ("Kişisel ders planı", "Tespit edilen eksiklere ve hedefe (okul, LGS, YKS) göre konu sırasını ve ders sıklığını planlıyoruz."),
        ("Ders: anlat, birlikte çöz, uygula", "Her konu kısa anlatım, öğretmenle birlikte çözüm ve öğrencinin tek başına uygulamasıyla pekişir."),
        ("Ödev ve tekrar", "Konuya özel ödevler ve aralıklı tekrarlarla öğrenilen bilgi kalıcı hale gelir."),
        ("Kontrol testleri ve deneme analizi", "Belirli aralıklarla yapılan testlerle gelişimi ölçüyor, planı güncelliyoruz."),
        ("Veli bilgilendirme", "Gelişimi ve dikkat edilmesi gerekenleri veliyle düzenli olarak paylaşıyoruz."),
    ])
    body += grid_cards("Ders seçenekleri", "Size uygun <span class=\"hl\">ders düzeni</span>", "Ders düzenini öğrencinin ihtiyacına ve hedefine göre ön görüşmede birlikte belirliyoruz.", [
        ("i-user", "Birebir ders", "Tüm dikkat öğrencide. Öğrencinin kendi hızında, kendi eksiklerine odaklanan en verimli düzen."),
        ("i-users", "Küçük grup dersi", "Benzer seviyedeki öğrencilerle, birbirinden öğrenmenin ve motivasyonun gücüyle."),
        ("i-target", "Sınav dönemi programı", "LGS ve YKS öncesinde yoğun tekrar, deneme çözümü ve eksik kapatma odaklı çalışma."),
    ], cls="who3")
    body += demo("Zihnini ısıt: <span class=\"hl\">Hızlı Matematik</span>",
                 "İşlem hızı, matematik başarısının görünmeyen kahramanıdır. Bu küçük oyunla kaç soruyu üst üste doğru yapabildiğini dene. Çocuğunuzla birlikte oynayın, kim daha uzun seri yapacak?<br><br>Merkezimizde işlem hızını ve doğruluğunu ayrıca <a href='/sihirli-dikkat/'>Sihirli Dikkat</a>'in <b>İşlem Bataryası</b> ile ölçebiliyoruz.",
                 game_math())
    body += tips("Matematiği evde <span class=\"hl\">sevdirmenin</span> yolları", [
        ("i-shapes", "Günlük hayatta matematik", "Alışverişte para üstünü, mutfakta ölçüleri, yolculukta kalan süreyi birlikte hesaplayın."),
        ("i-heart", "“Ben de sevmezdim” demeyin", "Bu cümle çocuğa matematiğin zor ve kaçınılmaz bir yük olduğu mesajını verir."),
        ("i-clock", "Kısa ama her gün", "Haftada bir uzun çalışma yerine her gün 15–20 dakikalık düzenli pratik çok daha etkilidir."),
        ("i-refresh", "Hata = öğrenme fırsatı", "Yanlış cevaba kızmak yerine “nerede farklı düşündün?” diye sorun."),
        ("i-search", "Ezber yerine “neden?”", "Formülün nereden geldiğini merak etmek, unutmayı zorlaştırır."),
        ("i-award", "Çabayı övün", "“Ne kadar akıllısın” yerine “ne kadar sabırla uğraştın” demek, zor sorulara karşı direnci artırır."),
    ])
    body += faq([
        ("Dersler nerede yapılıyor?", f"Dersler kurumumuzda, {ADRES2.split(',')[0]} içinde ({ADRES1}) yapılmaktadır."),
        ("Haftada kaç ders gerekiyor?", "Öğrencinin seviyesine, eksiklerine ve hedefine göre değişir. Ders sıklığını ön görüşmedeki seviye tespitinin ardından birlikte belirliyoruz."),
        ("Birebir mi, grup mu daha iyi?", "Belirgin eksikleri olan ya da kendi hızında ilerlemesi gereken öğrenciler için birebir ders; benzer seviyede arkadaşlarıyla motive olan öğrenciler için küçük grup dersleri uygundur."),
        ("Ödev veriliyor mu?", "Evet. Her dersin ardından konuyu pekiştirecek, öğrencinin seviyesine uygun ödevler veriyor ve bir sonraki derste birlikte kontrol ediyoruz."),
        ("Çocuğumun gelişimini nasıl takip edeceğim?", "Kontrol testlerinin sonuçlarını ve öğretmen gözlemlerini düzenli olarak sizinle paylaşıyoruz."),
    ])
    body += rehberler("Matematik", "Matematik çalışmaya dair <span class=\"hl\">yazılar</span>")
    body += others(s)
    body += contact_block("matematik-ozel-dersi", "Matematikle barışmaya <span class=\"hl\">bugün</span> başlayın.")
    return page(s, "Sakarya Matematik Özel Ders | LGS, YKS | Sihirli Akademi",
                "Sakarya'da matematik özel ders: matematik öğretmenimizle birebir ve küçük grup dersler, ilkokuldan liseye destek, LGS ve YKS matematik hazırlığı.",
                body)


# =====================================================================
# ÖĞRENCİ KOÇLUĞU
# =====================================================================
def kocluk():
    s = "ogrenci-koclugu"
    body = phero(s, 'Sakarya Eğitim Koçluğu<br><span class="grad">Doğru plan, kalıcı başarı.</span>',
                 "Sakarya'da öğrenci ve eğitim koçluğu: öğrenciye ne çalışacağını değil, nasıl çalışacağını öğreten; hedef koyan, planlayan ve her hafta yanında olan bir yol arkadaşlığı.",
                 ["Kişisel haftalık plan", "Birebir görüşmeler", "Deneme analizi", "Veli iş birliği"],
                 "<span>Öğrenci Koçluğu</span>")
    body += intro(
        "Çok çalışmak yetmez, <span class=\"hl\">doğru çalışmak</span> gerekir.",
        ["Pek çok öğrenci saatlerce masa başında oturduğu halde istediği sonucu alamaz. Sorun çoğu zaman bilgi eksikliği değil; plansızlık, dağınık çalışma, erteleme ve motivasyon kaybıdır.",
         "Öğrenci koçluğu tam da bu noktada devreye girer. Koç; öğretmenin yerini almaz, öğrencinin öğrenme yolculuğunu düzenler. Hedefi netleştirir, gerçekçi bir plan kurar, planın uygulanmasını takip eder ve yolda karşılaşılan engellere birlikte çözüm arar.",
         "Koçluk sürecinde öğrencimiz zamanla kendi planını yapabilen, kendi eksiğini fark edebilen ve kendi kendini motive edebilen bir öğrenciye dönüşür. Bizim için en büyük başarı, öğrencinin bize ihtiyacının azalmasıdır."],
        "Koçluk neyi değiştirir?",
        ["Belirsiz hedefler yerine <b>ölçülebilir hedefler</b>",
         "Dağınık çalışma yerine <b>haftalık plan</b>",
         "Erteleme yerine <b>küçük ve düzenli adımlar</b>",
         "Kaygı yerine <b>kontrol hissi</b>",
         "Tek başına mücadele yerine <b>öğrenci–koç–veli iş birliği</b>"])
    body += grid_cards("Kimler için?", "Bu cümleler size <span class=\"hl\">tanıdık geliyorsa</span>", None, [
        ("i-clock", "“Ders çalışmaya bir türlü başlayamıyor”", "Ertelemeyi küçük, başlanabilir adımlara bölerek kırıyoruz."),
        ("i-refresh", "“Çok çalışıyor ama sonuç alamıyor”", "Çalışma yöntemini inceliyor, verimsiz alışkanlıkların yerine etkili teknikler koyuyoruz."),
        ("i-target", "“Sınav yılındayız, plan yok”", "LGS ve YKS hazırlığında konu dağılımını, deneme takvimini ve tekrarları planlıyoruz."),
        ("i-phone", "“Telefon her şeyin önüne geçiyor”", "Dikkat dağıtıcıları yönetmek için birlikte kurallar ve rutinler oluşturuyoruz."),
        ("i-heart", "“Sınavda heyecandan bildiklerini yapamıyor”", "Sınav kaygısıyla başa çıkma yollarını ve sınav günü rutinini birlikte çalışıyoruz."),
        ("i-smile", "“Motivasyonu çok düştü”", "Küçük başarıları görünür kılarak öğrencinin kendine olan inancını yeniden inşa ediyoruz."),
    ])
    body += grid_cards("Neler kazandırır?", "Okulda ve hayatta işe yarayan <span class=\"hl\">beceriler</span>", None, [
        ("i-calendar", "Planlama", "Haftalık ve günlük plan yapma, plana sadık kalma ve gerektiğinde planı güncelleme."),
        ("i-clock", "Zaman yönetimi", "Okul, ödev, tekrar, sosyal hayat ve dinlenme arasında dengeyi kurma."),
        ("i-pen", "Verimli çalışma teknikleri", "Aktif hatırlama, aralıklı tekrar, not alma ve soru çözüm stratejileri."),
        ("i-shield", "Öz disiplin", "Dış baskıyla değil, kendi hedefleri için çalışan bir öğrenci olma."),
        ("i-heart", "Kaygı yönetimi", "Sınav öncesi ve sınav anında sakin kalabilme becerisi."),
        ("i-target", "Hedef belirleme", "Büyük hedefleri ulaşılabilir küçük adımlara bölebilme."),
    ], soft=True)
    body += timeline("Nasıl işliyor?", "Koçluk sürecimiz <span class=\"hl\">adım adım</span>", [
        ("Tanışma ve hedef belirleme", "Öğrencinin hedeflerini, ilgi alanlarını ve beklentilerini dinliyor; gerçekçi ve ölçülebilir hedefler koyuyoruz."),
        ("Mevcut durum analizi", "Çalışma alışkanlıklarını, zaman kullanımını, okul notlarını ve varsa deneme sonuçlarını birlikte inceliyoruz."),
        ("Kişiye özel haftalık program", "Okul programına, sosyal hayata ve öğrencinin enerjisine uygun, uygulanabilir bir haftalık plan hazırlıyoruz."),
        ("Düzenli takip görüşmeleri", "Planın ne kadar uygulandığını konuşuyor, takıldığı yerleri buluyor ve bir sonraki haftayı birlikte kuruyoruz."),
        ("Deneme ve gelişim analizi", "Deneme sonuçlarını konu konu analiz ediyor, eksik listesini plana yansıtıyoruz."),
        ("Veli görüşmeleri", "Gelişimi veliyle paylaşıyor, evde öğrenciyi nasıl destekleyebileceğini birlikte planlıyoruz."),
    ])
    body += grid_cards("Birlikte öğrendiğimiz teknikler", "Bilimsel temelli <span class=\"hl\">çalışma yöntemleri</span>", "Koçluk görüşmelerinde öğrencimize, öğrenme araştırmalarında etkili bulunan bu teknikleri kendi derslerine uygulamayı öğretiyoruz.", [
        ("i-clock", "Pomodoro tekniği", "25 dakika odaklı çalışma, 5 dakika mola. Dört turdan sonra uzun mola. Başlamayı kolaylaştırır, yorgunluğu azaltır."),
        ("i-refresh", "Aralıklı tekrar", "Konuyu öğrendikten sonra artan aralıklarla (1 gün, 1 hafta, 1 ay) tekrar etmek unutmayı ciddi ölçüde azaltır."),
        ("i-search", "Aktif hatırlama", "Tekrar okumak yerine kitabı kapatıp hatırlamaya çalışmak, bilgiyi çok daha kalıcı kılar."),
        ("i-users", "Anlatarak öğrenme", "Konuyu birine anlatır gibi sade bir dille açıklayabilmek, gerçekten anlaşılıp anlaşılmadığını gösterir."),
        ("i-pen", "Hata defteri", "Yanlış yapılan soruları nedeniyle birlikte not almak, aynı hatanın tekrarını önler."),
        ("i-layers", "Karışık çalışma", "Farklı konu ve soru tiplerini karıştırarak çalışmak, sınavdaki gerçek duruma hazırlar."),
    ], cls="who3", soft=True)
    body += demo("Bir koçluk haftası <span class=\"hl\">nasıl görünür?</span>",
                 "Koçluk programımızda her öğrencinin kendine ait, gerçekçi bir haftalık planı olur. Görevler küçük ve net; ilerleme görünür. Hafta sonunda yapılan koç görüşmesinde neyin işe yaradığını, neyin değişmesi gerektiğini birlikte konuşuruz.",
                 game_plan())
    body += tips("Evde çalışma ortamını <span class=\"hl\">destekleyin</span>", [
        ("i-home", "Sabit bir çalışma yeri", "Her gün aynı masada çalışmak, beynin “çalışma moduna” daha hızlı geçmesini sağlar."),
        ("i-phone", "Telefon başka odada", "Çalışma süresince telefonun göz önünde olmaması bile odaklanmayı artırır."),
        ("i-moon", "Uyku önceliklidir", "Öğrenilen bilgiler uykuda pekişir. Düzenli uyku, ekstra bir saat çalışmaktan daha değerlidir."),
        ("i-award", "Sonucu değil çabayı övün", "Not yerine emeği takdir etmek, çocuğun zorluklar karşısında pes etmemesini sağlar."),
        ("i-users", "Karşılaştırma yapmayın", "Her çocuğun yolculuğu farklıdır. Kıyaslamak motivasyonu düşürür."),
        ("i-calendar", "Planı birlikte görün", "Haftalık planı buzdolabına asmak, tüm ailenin aynı hedefe odaklanmasına yardımcı olur."),
    ])
    body += faq([
        ("Koçluk ile özel ders arasındaki fark nedir?", "Özel ders belirli bir dersin konularını öğretir. Koçluk ise öğrencinin tüm dersleri nasıl planlayacağını, nasıl çalışacağını ve motivasyonunu nasıl koruyacağını düzenler. İkisi birbirini tamamlar."),
        ("Hangi sınıflara koçluk veriyorsunuz?", "Ortaokul ve lise öğrencilerine; özellikle LGS ve YKS'ye hazırlanan öğrencilere koçluk desteği veriyoruz. İlkokulun son sınıflarında da çalışma alışkanlığı kazandırmaya yönelik destek sunuyoruz."),
        ("Görüşmeler ne sıklıkla yapılıyor?", "Takip görüşmeleri düzenli aralıklarla yapılır. Görüşme sıklığını öğrencinin ihtiyacına göre ön görüşmede birlikte belirliyoruz."),
        ("Veli olarak benim rolüm ne?", "Veli sürecin önemli bir parçasıdır. Düzenli bilgilendirme yapıyor, evde öğrenciyi nasıl destekleyebileceğinizi birlikte planlıyoruz."),
        ("Sonuçları ne zaman görürüz?", "Her öğrenci farklıdır. Çalışma düzenindeki değişim genellikle ilk haftalardan itibaren fark edilir; akademik sonuçlar ise düzenli uygulamayla zaman içinde ortaya çıkar."),
    ])
    body += rehberler("Koçluk", "Verimli ders çalışmaya dair <span class=\"hl\">yazılar</span>")
    body += others(s)
    body += contact_block("ogrenci-koclugu", "Planlı bir başlangıç için <span class=\"hl\">bize yazın.</span>")
    return page(s, "Sakarya Eğitim Koçluğu | Öğrenci Koçluğu | Sihirli Akademi",
                "Sakarya'da eğitim koçluğu ve öğrenci koçluğu: kişiye özel çalışma programı, verimli ders çalışma teknikleri, deneme analizi, LGS ve YKS koçluğu.",
                body)


# =====================================================================
# SİHİRLİ OKUMA
# =====================================================================
def okuma():
    s = "sihirli-okuma"
    body = phero(s, 'Sihirli Okuma Sakarya<br><span class="grad">Hızlı Okuma Kursu</span>',
                 "Daha hızlı oku, daha iyi anla. Sihirli Okuma'nın Sakarya bayisi olarak; okuma hızını ve okuduğunu anlama seviyesini ölçen, göz egzersizleri, oyunlar ve zamanlı alıştırmalarla adım adım geliştiren hızlı okuma eğitimi veriyoruz.",
                 ["4 seviye", "Kelime/dakika ölçümü", "Anlama yüzdesi", "Haftalık gelişim grafiği"],
                 "<span>Sihirli Okuma</span>")
    body += intro(
        "Hızlı okuma, sadece hız değil; <span class=\"hl\">akıllı okumadır.</span>",
        ["Okuma, tüm derslerin anahtarıdır. Matematik problemi de, fen sorusu da, Türkçe paragrafı da önce okunur ve anlaşılır. Yavaş okuyan ya da okuduğunu anlamakta zorlanan bir öğrenci, bilgisi olduğu halde sınavda zamana yenilebilir.",
         "Sihirli Okuma; okuma hızını ve anlama oranını ölçen, bu iki beceriyi birlikte geliştiren bir hızlı okuma platformudur. Öğrenci kısa bir seviye belirleme testiyle başlar; sistem onu Başlangıç, Orta, İleri veya Profesyonel seviyeye yerleştirir. Ardından odak egzersizleri, göz alanı genişletme çalışmaları, anlama testleri ve zamanlı okuma alıştırmalarıyla ilerler.",
         "Hızlı okuma yalnızca gözü hızlandırmak değildir. Metni taramak, anahtar kelimeleri yakalamak, ana fikri hızla bulmak ve gereksiz ayrıntılara takılmamak da bu becerinin parçasıdır. Sihirli Okuma'da hız ve anlama her zaman birlikte ölçülür.",
         "Sihirli Akademi, Sihirli Okuma'nın Sakarya bayisidir. Kurumumuz Adapazarı'nda, Alya İş Merkezi'nde; Sakarya'nın 16 ilçesinin tamamından öğrenci kabul ediyoruz. Her öğrenciyle önce bir ön görüşme yapıyor, okumasını dinliyor ve seviye belirleme testinin sonucuna göre hangi seviyeden başlayacağını birlikte belirliyoruz."],
        "Her egzersizden sonra ölçülenler",
        ["<b>Okuma hızı</b> (kelime/dakika)", "<b>Anlama yüzdesi</b>", "<b>Günlük skor</b>",
         "Kişisel skor tablosu ve <b>haftalık grafikler</b>", "Her aşama sonunda <b>Seviye Testi</b>"])
    lv = [("1", "Başlangıç", "Göz egzersizleri ve odak çalışmalarıyla temel okuma alışkanlıkları oturtulur."),
          ("2", "Orta", "Göz alanı genişler, kelime kelime okumanın yerini kelime grupları alır."),
          ("3", "İleri", "Zamanlı okuma ve anlama testleriyle hız ile anlama arasında denge kurulur."),
          ("4", "Profesyonel", "Uzun ve zor metinlerde yüksek hız ve yüksek anlamayla akıcı okuma.")]
    lv_html = "".join(f'<div class="lvl reveal"><b>{n}</b><h3>{t}</h3><p>{d}</p></div>' for n, t, d in lv)
    body += f"""<section class="section soft">
  <div class="container">
    {sec_head('Seviyeler', 'Dört seviyede <span class="hl">adım adım</span> gelişim', 'Öğrenci seviye belirleme testine göre uygun seviyeden başlar. Her aşamanın sonunda yapılan Seviye Testi, bir sonraki seviyeye geçişi belirler.')}
    <div class="levels-big">{lv_html}</div>
  </div>
</section>"""
    body += grid_cards("Egzersiz türleri", "Göz, odak ve anlama için <span class=\"hl\">çok yönlü çalışma</span>", None, [
        ("i-target", "Odak egzersizleri", "Dikkati metne toplamayı ve dağılmadan okumayı kolaylaştıran çalışmalar."),
        ("i-eye", "Göz alanı genişletme", "Gözün tek bakışta daha fazla kelime görmesini sağlayan egzersizler."),
        ("i-refresh", "Göz kası egzersizleri", "Göz hareketlerini hızlandıran ve okurken yorulmayı azaltan çalışmalar."),
        ("i-clock", "Zamanlı okuma", "Süre tutularak yapılan okuma alıştırmalarıyla hızın ölçülmesi ve artırılması."),
        ("i-search", "Anlama testleri", "Okunan metne ilişkin sorularla anlama oranının ölçülmesi."),
        ("i-smile", "Okuma oyunları", "Okumayı bir oyuna dönüştüren, çocukların keyifle yaptığı etkinlikler."),
    ])
    body += grid_cards("Kimler için?", "Okuyan her öğrenciye <span class=\"hl\">uygun</span>", None, [
        ("i-book", "İlkokul öğrencileri", "Okumayı söktükten sonra akıcı, doğru ve anlayarak okuma alışkanlığı kazanmak isteyenler."),
        ("i-layers", "Ortaokul öğrencileri", "Uzun paragraf sorularında zaman kaybeden, LGS'ye hazırlanan öğrenciler."),
        ("i-award", "Lise öğrencileri", "TYT Türkçe ve uzun metinli sorularda hız ve anlama avantajı arayanlar."),
        ("i-heart", "Okumaktan sıkılanlar", "Okumayı yavaş ve yorucu bulduğu için kitaptan uzaklaşan çocuklar."),
    ], cls="who4", soft=True)
    body += f"""<section class="section exam">
  <div class="container exam-in">
    <div class="reveal">
      <span class="eyebrow">Sınav avantajı</span>
      <h2>Sınavda süre, <span class="hl">okuma hızıyla</span> kazanılır.</h2>
      <p>Sınavlarda öğrencilerin en çok zorlandığı konu zamandır. Özellikle paragraf sorularında süre hızla tükenir. Okuma hızı arttığında aynı metni okumak için harcanan süre kısalır; kazanılan zaman daha fazla soruya ve kontrol etmeye ayrılabilir.</p>
      <p>Hızlı okuma eğitimi alan öğrenciler soruyu daha çabuk analiz eder, gereksiz ayrıntılara takılmadan ana fikri yakalar. Metni tarama, anahtar kelimeyi bulma ve şıkları hızla eleme gibi stratejiler, hız kadar önemlidir.</p>
    </div>
    <div class="exam-cards">
      <div class="xc reveal">{ic('i-clock')}<b>Zaman</b><span>Paragraf sorularında daha az süre</span></div>
      <div class="xc reveal">{ic('i-search')}<b>Strateji</b><span>Tarama, anahtar kelime, eleme</span></div>
      <div class="xc reveal">{ic('i-target')}<b>Odak</b><span>Uzun metinlerde dağılmadan okuma</span></div>
      <div class="xc reveal">{ic('i-trend')}<b>Gelişim</b><span>Haftalık grafiklerle görünür ilerleme</span></div>
    </div>
  </div>
</section>"""
    body += timeline("Nasıl işliyor?", "Sihirli Okuma'da <span class=\"hl\">yolculuk</span>", [
        ("Seviye belirleme testi", "Öğrenci giriş yapar ve kısa bir seviye belirleme testi çözer. Sistem okuma hızı ve anlama oranına göre seviyeyi belirler."),
        ("Seviyeye yerleşme", "Öğrenci Başlangıç, Orta, İleri veya Profesyonel seviyeye yerleşir ve kendisine uygun bölümlerle çalışmaya başlar."),
        ("Egzersizler", "Odak egzersizleri, göz alanı genişletme, anlama testleri ve zamanlı alıştırmalarla bölüm bölüm ilerler."),
        ("Skor ve grafik", "Her egzersizden sonra hız, anlama yüzdesi ve günlük skor hesaplanır; kişisel skor tablosu ve haftalık grafiklerle gelişim izlenir."),
        ("Seviye testi", "Her aşamanın sonunda yapılan Seviye Testi ile seviye yeniden hesaplanır ve öğrenci bir üst basamağa geçer."),
    ])
    body += demo("Okuma hızını <span class=\"hl\">hisset</span>",
                 "Kelimeler ekranın ortasında tek tek belirecek. Kaydırıcıyla hızı artırarak kaç kelime/dakikada hâlâ anlayabildiğini dene. Sihirli Okuma'daki egzersizler, gözün ve zihnin bu hıza adım adım alışmasını sağlar.",
                 game_read())
    body += tips("Okuma alışkanlığı için <span class=\"hl\">evde yapabilecekleriniz</span>", [
        ("i-book", "Her gün birlikte okuyun", "Günde 15–20 dakikalık ortak okuma saati, en güçlü alışkanlıklardan biridir."),
        ("i-heart", "İlgi alanına göre kitap", "Dinozor, uzay, futbol… Çocuğun sevdiği konudaki kitaplar okumayı keyfe dönüştürür."),
        ("i-users", "Okuduğunu anlattırın", "Okuma sonrası “en çok neyi sevdin?” sorusu, anlamayı ve ifade becerisini güçlendirir."),
        ("i-phone", "Ekranı dengeleyin", "Okuma saatinde ekranların kapalı olması, odaklanmayı kolaylaştırır."),
        ("i-home", "Evde okuma köşesi", "Rahat bir minder ve ulaşılabilir bir kitaplık, okumayı davetkâr hale getirir."),
        ("i-award", "Örnek olun", "Kitap okuyan ebeveynin çocuğu, okumayı doğal bir alışkanlık olarak görür."),
    ])
    body += f"""<section class="section">
  <div class="container narrow">
    {sec_head('Eğitmen', 'Sakarya hızlı okuma kursu <span class="hl">kimden?</span>')}
    <div class="reveal">
      <p>Sihirli Akademi'nin kurucusu <b>Tuğçe Kasa</b>, matematik öğretmeni ve hızlı okuma eğitmenidir. 2013 yılında Sakarya Üniversitesi Fen Edebiyat Fakültesi Matematik Bölümü'nden mezun oldu. Okumanın tüm derslerin temeli olduğuna inanıyor; matematik problemlerinde de, paragraf sorularında da öğrencinin önce soruyu doğru ve zamanında okuyabilmesi gerektiğini düşünüyor.</p>
      <p>Hızlı okuma eğitiminde hızı tek başına hedef olarak görmüyoruz. Henüz hece hece okuyan bir çocukta önce akıcılığın oturması gerekir; akıcı okuyan bir öğrencide ise hız ve anlama birlikte geliştirilir. Hangi adımla başlanacağına çocuğu dinledikten sonra aileyle birlikte karar veriyoruz. <a href="/hakkimizda/">Hakkımızda</a> sayfasında kurumumuzu daha yakından tanıyabilirsiniz.</p>
    </div>
  </div>
</section>"""
    body += oyun_kutu("sihirli-okuma")
    body += rehberler("Hızlı okuma", "Hızlı okuma ve okuduğunu anlama <span class=\"hl\">üzerine</span>",
                      "Velilere yönelik, evde de uygulanabilecek önerilerle hazırladığımız yazılar.")
    body += faq([
        ("Sakarya'da hızlı okuma kursu nerede?", "Sihirli Akademi, Adapazarı'nda Cumhuriyet Mahallesi Çalım Sokak No: 1, Alya İş Merkezi Kat: 2 D: 25 adresindedir. Serdivan, Erenler, Arifiye ve Sapanca'dan kısa sürede ulaşılır; Sakarya'nın 16 ilçesinin tamamından öğrenci kabul ediyoruz."),
        ("Hızlı okuma kursuna başlamadan önce ne yapılıyor?", "Önce bir ön görüşme yapıyor ve çocuğun okumasını dinliyoruz. Ardından seviye belirleme testiyle okuma hızı ve anlama oranı ölçülür; öğrenci Başlangıç, Orta, İleri veya Profesyonel seviyeden başlar."),
        ("Hece hece okuyan çocuk hızlı okumaya başlayabilir mi?", "Hece hece okuyan bir çocukta önce akıcı okumanın oturması gerekir. Bu durumda hızdan önce doğru ve akıcı okumayı destekleyen çalışmalar öne çıkar. Çocuğunuzun hangi aşamada olduğunu ön görüşmede birlikte değerlendiriyoruz."),
        ("Hızlı okuma LGS ve TYT'de işe yarar mı?", "Paragraf ve uzun soru köklerinde süre önemli bir etkendir. Okuma hızı ve anlama birlikte geliştiğinde öğrenci metni daha kısa sürede okuyup soruya daha fazla zaman ayırabilir. Sınav sonucu birçok etkene bağlıdır; hızlı okuma bunlardan biridir."),
        ("Hızlı okuma, anlamayı düşürmez mi?", "Sihirli Okuma'da hız ve anlama her zaman birlikte ölçülür. Her egzersizden sonra okuma hızının yanında anlama yüzdesi de hesaplanır; amaç ikisini birlikte geliştirmektir."),
        ("Öğrencinin okuma seviyesi nasıl geliştiriliyor?", "Okuma metinleri, göz kası egzersizleri ve oyunlarla. Öğrenci kendi seviyesine uygun bölümlerle çalışır ve her aşama sonunda Seviye Testi'ne girer."),
        ("Puan sistemi nasıl çalışıyor?", "Sistem, öğrencinin okuma metinlerindeki performansına göre otomatik olarak bir değerlendirme sonucu oluşturur. Kişisel skor tablosu ve haftalık grafiklerde gelişim görülür."),
        ("Kaç yaşında başlanabilir?", "Okumayı sökmüş ve temel okuma becerisini kazanmış öğrenciler başlayabilir. Uygunluğu ön görüşmede birlikte değerlendiriyoruz."),
        ("Ne kadar sürede gelişim görülür?", "Her öğrencinin başlangıç noktası ve ilerleme hızı farklıdır; en belirleyici etken düzenli çalışmaktır. Gelişim, haftalık grafiklerde hız ve anlama yüzdesi olarak somut biçimde izlenir."),
    ])
    body += others(s)
    body += contact_block("sihirli-okuma", "Seviye testine <span class=\"hl\">bugün</span> kayıt olun.")
    return page(s, "Sakarya Hızlı Okuma Kursu | Sihirli Okuma | Sihirli Akademi",
                "Sakarya hızlı okuma kursu: Sihirli Okuma Sakarya bayisi. Okuma hızı ve okuduğunu anlama eğitimi, 4 seviye, göz egzersizleri ve haftalık gelişim takibi.",
                body)


# =====================================================================
# SİHİRLİ DİKKAT
# =====================================================================
def dikkat():
    s = "sihirli-dikkat"
    body = phero(s, 'Sihirli Dikkat Sakarya<br><span class="grad">Dikkat Eğitimi</span>',
                 "Ölç. Yönlendir. Takip et. Sihirli Dikkat'in Sakarya bayisi olarak; dikkat ve bilişsel becerileri ölçen, çocuğun ihtiyacına göre kişisel etkinlik listesi hazırlayan ve gelişimi takip eden eğitim platformu.",
                 ["13 bilişsel alan", "158 etkinlik", "3 ölçme bataryası", "1–12. sınıf"],
                 "<span>Sihirli Dikkat</span>")
    body += intro(
        "Rastgele etkinlik değil, <span class=\"hl\">ölçüme dayalı</span> kişisel plan.",
        ["Her çocuğun dikkat, bellek ve düşünme becerileri farklı gelişir. Biri işlem hızında çok iyiyken çalışma belleğinde zorlanabilir; bir diğeri sözel becerilerde öne çıkarken planlama becerisini geliştirmeye ihtiyaç duyabilir.",
         "Sihirli Dikkat, bu farkları görmemizi sağlar. Çocuk önce ölçme bataryalarını çözer. Sonuçlara göre en çok desteğe ihtiyaç duyduğu alanlar belirlenir ve ona özel bir etkinlik listesi açılır. Böylece çalışma listesi rastgele değil, ölçüm sonuçlarına göre oluşur. Güçlü alanları olan çocuklar için de çalışma önerileri hazırlanır.",
         "Platform tarayıcıda çalışır; indirme, kurulum veya uygulama mağazası gerekmez. Tüm etkinlikler Türkçedir ve 1–12. sınıf aralığını kapsar; çocuğa yalnızca kendi sınıf düzeyine uygun etkinlikler önerilir."],
        "Sihirli Dikkat'in ilkeleri",
        ["<b>Uydurma skor yok:</b> Ölçülmemiş bir beceri için puan üretilmez.",
         "<b>Etiket yok:</b> Çocuk sonuçlarını sayısal not yerine yıldızlar ve destekleyici ifadelerle görür.",
         "<b>Ekran süresine saygı:</b> Kısa oturumlar, sonsuz akış yok.",
         "<b>Geçmiş silinmez:</b> Tekrar ölçümlerde değişim izlenebilir.",
         "<b>Gizlilik:</b> Sonuçları yalnızca çocuğun öğretmeni ve bağlı kurumu görür."])
    bat = [("01", "Akademik Seviye Analizi", "Matematikte sınıf düzeyine göre ölçüm yapar.", "10 bölüm", "i-sigma"),
           ("02", "Bilişsel Gelişim Bataryası", "13 bilişsel alanı ölçer. Üç kısa oturuma bölünmüştür; yarım kalırsa kaldığı yerden devam edilir.", "23 bölüm · 3 oturum", "i-layers"),
           ("03", "İşlem Bataryası", "Dört işlem, ritmik sayma ve çarpım tablosunda işlem hızı ile doğruluğunu ölçer.", "7 bölüm", "i-zap")]
    bat_html = "".join(f'<div class="bat tilt reveal"><span class="bn">{n}</span><div class="card-ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p><em>{m}</em></div>' for n, t, d, m, i in bat)
    body += f"""<section class="section soft">
  <div class="container">
    {sec_head('1. Adım: Ölç', 'Üç ölçme <span class="hl">bataryası</span>', 'Tamamlanan ölçüm sonuçları kalıcı olarak kaydedilir; tekrar ölçümlerde geçmiş silinmez.')}
    <div class="bats">{bat_html}</div>
  </div>
</section>"""
    groups = [
        ("Temel İşlevler", [("Dikkat", "Bir işe odaklanabilme ve odağı sürdürebilme."), ("İşlem Hızı", "Basit bilgileri hızlı ve doğru işleyebilme."), ("Motor", "Göz-el koordinasyonu ve hareket kontrolü.")]),
        ("Yönetici İşlevler", [("Akışkan Zeka / Akıl Yürütme", "Yeni bir problemde ilişki kurup sonuca ulaşabilme."), ("Planlama & Strateji", "Hedefe giden adımları önceden düşünebilme."), ("İnhibisyon (Ketleme)", "Ani tepkileri durdurup doğru olanı seçebilme."), ("Bilişsel Esneklik", "Kurallar değiştiğinde yeni duruma uyum sağlayabilme.")]),
        ("Depolama ve Bellek", [("Çalışma Belleği", "Bilgiyi aklında tutup aynı anda üzerinde çalışabilme."), ("Görsel Bellek", "Gördüklerini hatırlayabilme."), ("Sözel Bellek", "Duyduğu ve okuduğu bilgileri hatırlayabilme.")]),
        ("Kristalize Zeka", [("Sözel Kavrama", "Kelimeleri ve sözel ilişkileri anlayabilme."), ("Okuma", "Okuduğunu anlama ve yorumlama."), ("Nicel Bilgi", "Sayılar ve matematiksel kavramlarla ilgili bilgi.")]),
    ]
    g_html = ""
    for gname, items in groups:
        li = "".join(f"<li><b>{a}</b><span>{d}</span></li>" for a, d in items)
        g_html += f'<div class="agroup reveal"><h3>{gname}</h3><ul>{li}</ul></div>'
    body += f"""<section class="section">
  <div class="container">
    {sec_head('Ölçülen beceriler', '13 bilişsel alan, <span class="hl">4 ana grup</span>', 'Bilişsel Gelişim Bataryası bu alanları ölçer; etkinlikler de aynı alanlara yönelik hazırlanmıştır. Matematik alanında sayı hissi, işlem stratejileri ve matematiksel düşünme çalışmaları da yer alır.')}
    <div class="agroups">{g_html}</div>
  </div>
</section>"""
    body += timeline("Nasıl işliyor?", "Ölç, yönlendir, <span class=\"hl\">takip et</span>", [
        ("Ölç", "Çocuk Bilişsel Gelişim Bataryası'nı üç kısa oturumda çözer; ardından İşlem Bataryası ve gerekiyorsa Akademik Seviye Analizi gelir."),
        ("Yönlendir", "Sonuçlara göre en çok desteğe ihtiyaç duyulan en fazla üç alan seçilir ve her alan için en fazla altı etkinlikten oluşan kişisel bir liste açılır."),
        ("Çalış", "Çocuk kendi kullanıcı adı ve şifresiyle tarayıcıdan giriş yapar ve listesindeki etkinlikleri kısa oturumlarla çalışır."),
        ("Takip et", "Öğretmen ödev verir (örneğin bir etkinliği üç kez çalışmak), son tarih koyar ve çalışma süresini izler. Haftalık gelişim takip edilir."),
        ("Tekrar ölç", "Belirli aralıklarla yapılan tekrar ölçümlerle değişim görülür; ölçüm geçmişi silinmediği için gelişim karşılaştırılabilir."),
    ])
    body += demo("Dikkatini <span class=\"hl\">test et</span>",
                 "Bu tablo, dikkat ve görsel tarama becerisini çalıştıran klasik bir etkinliktir. 1'den 16'ya kadar sayıları sırayla ve olabildiğince hızlı bul. Tekrar karıştırıp süreni geliştirmeyi dene!<br><br><small>Bu örnek, Sihirli Dikkat platformundaki ölçümlerin yerine geçmez; yalnızca eğlenceli bir denemedir.</small>",
                 game_schulte())
    body += tips("Dikkati destekleyen <span class=\"hl\">günlük alışkanlıklar</span>", [
        ("i-moon", "Düzenli uyku", "Yeterli ve düzenli uyku, dikkat ve belleğin en temel yakıtıdır."),
        ("i-target", "Tek seferde tek iş", "Ödev yaparken televizyon ve telefonun kapalı olması, odaklanmayı kolaylaştırır."),
        ("i-clock", "Kısa çalışma blokları", "Uzun ve yorucu oturumlar yerine kısa, molalı çalışmalar daha verimlidir."),
        ("i-shapes", "Dikkat oyunları", "Yap-boz, hafıza kartları, farkı bul ve strateji oyunları dikkati eğlenerek çalıştırır."),
        ("i-heart", "Hareket ve doğa", "Açık havada oyun ve fiziksel aktivite, zihnin dinlenmesine ve toparlanmasına yardım eder."),
        ("i-phone", "Ekran süresine sınır", "Hızlı akan ekran içerikleri yerine sakin etkinliklere zaman ayırın."),
    ])
    body += faq([
        ("Sihirli Dikkat bir tanı aracı mı?", "Hayır. Sihirli Dikkat bir eğitim ve gelişim aracıdır; tıbbi tanı koymaz, tedavi iddiası taşımaz ve uzman değerlendirmesinin yerini almaz. Ölçüm sonuçları yalnızca eğitsel bir çıktıdır."),
        ("Program indirmek gerekiyor mu?", "Hayır. Her şey tarayıcıda, çocuğun kullanıcı adı ve şifresiyle açılır. Kurulum, uygulama mağazası veya eklenti gerekmez."),
        ("Ölçüm yarıda kalırsa ne olur?", "Batarya kaldığı yerden devam eder. Ancak oturumlar arası ilerleme tarayıcıda tutulduğu için cihaz değişirse batarya baştan çözülür. Tamamlanan ölçüm sonucu kalıcı olarak saklanır."),
        ("Sonuçları kim görebilir?", "Yalnızca çocuğun öğretmeni ve bağlı olduğu kurum, yani kurumumuz. Öğretmen sadece kendi öğrencilerini görür."),
        ("Hesap nasıl açılıyor?", "Öğrenci hesapları yetkili kurumlar üzerinden açılır. Sakarya bayisi olarak hesabı kurumumuz tanımlar. Hesaplar süreli açılır ve süre dolunca kendiliğinden kapanır."),
        ("Çocuğum her alanda iyiyse ne olacak?", "Güçlü performans gösteren çocuklar için de çalışma önerileri hazırlanır; böylece güçlü yönler daha da desteklenir."),
    ])
    body += oyun_kutu("sihirli-dikkat")
    body += rehberler("Dikkat", "Dikkat ve odaklanmaya dair <span class=\"hl\">yazılar</span>")
    body += others(s)
    body += contact_block("sihirli-dikkat", "Ölçüm için <span class=\"hl\">randevu alın.</span>")
    return page(s, "Sakarya Dikkat Eğitimi | Sihirli Dikkat | Sihirli Akademi",
                "Sakarya dikkat eğitimi: Sihirli Dikkat Sakarya bayisi. 13 bilişsel alanı ölçen bataryalar, 158 etkinlik ve kişiye özel çalışma listesi. 1–12. sınıf.",
                body)


# =====================================================================
# SİHİRLİ BİLSEM
# =====================================================================
def bilsem():
    s = "sihirli-bilsem"
    body = phero(s, 'Sihirli Bilsem Sakarya<br><span class="grad">Bilsem Hazırlık</span>',
                 "Merak et. Dene. Keşfet. Sihirli Bilsem'in Sakarya bayisi olarak 1–3. sınıf öğrencileri için örüntü, görsel düşünme, mantık ve problem çözme becerilerini oyun tadında geliştiren özgün beceri etkinlikleri.",
                 ["1–3. sınıf", "Özgün beceri etkinlikleri", "Oyunla öğrenme", "Her deneme bir öğrenme fırsatı"],
                 "<span>Sihirli Bilsem</span>")
    body += intro(
        "Merakı besleyen, <span class=\"hl\">düşündüren</span> etkinlikler.",
        ["İlkokulun ilk yılları, çocukların düşünme becerilerinin en hızlı geliştiği dönemdir. Bu yaşta şekiller arasında ilişki kurmak, örüntüleri fark etmek, bir bütünü parçalarına ayırmak ve farklı yollar denemek; ileride tüm derslerde işe yarayacak temel becerilerdir.",
         "Sihirli Bilsem, 1–3. sınıf öğrencileri için hazırlanmış özgün beceri geliştirme etkinlikleri sunar. Etkinlikler çocuğu sınav kaygısına sokmadan, merakını ve keşfetme isteğini harekete geçirecek şekilde tasarlanmıştır. Burada yanlış yapmak bir başarısızlık değil; her yeni deneme, yeni bir öğrenme fırsatıdır.",
         "Önemli bir not: Sihirli Bilsem resmî sınav uygulaması değildir. BİLSEM tanılama sürecini Millî Eğitim Bakanlığı yürütür. Bizim amacımız, çocuğun düşünme becerilerini eğlenceli ve dengeli bir şekilde geliştirmesine destek olmaktır."],
        "Sihirli Bilsem ile çocuğunuz",
        ["Örüntüleri ve ilişkileri <b>fark etmeyi</b> öğrenir",
         "Şekilleri zihninde <b>döndürmeyi ve birleştirmeyi</b> dener",
         "Problemlere <b>farklı yollardan</b> yaklaşır",
         "Hata yapmaktan <b>korkmadan</b> keşfeder",
         "Düşünmeyi bir <b>oyun gibi</b> sever"])
    body += grid_cards("Çalıştığımız beceriler", "Küçük zihinler için <span class=\"hl\">büyük beceriler</span>", None, [
        ("i-shapes", "Örüntü ve ilişki", "Şekil, renk ve sayı dizilerindeki kuralı bulup devamını tahmin etme."),
        ("i-refresh", "Görsel-uzamsal düşünme", "Şekilleri zihinde döndürme, katlama ve parçaları birleştirme."),
        ("i-search", "Görsel dikkat", "Benzer görseller arasındaki farkları ve ayrıntıları yakalama."),
        ("i-layers", "Parça-bütün ilişkisi", "Bir bütünü oluşturan parçaları ve eksik parçayı bulma."),
        ("i-sigma", "Sayısal akıl yürütme", "Sayılar arasındaki ilişkileri keşfetme ve basit kuralları uygulama."),
        ("i-bulb", "Mantık ve problem çözme", "Verilen ipuçlarından sonuca ulaşma ve farklı çözüm yolları deneme."),
    ], soft=True)
    body += grid_cards("Kimler için?", "1–3. sınıflara <span class=\"hl\">özel</span>", None, [
        ("i-star", "1. sınıf", "Okula yeni başlayan, meraklı ve oyunla öğrenmeyi seven çocuklar."),
        ("i-star", "2. sınıf", "Düşünme becerilerini güçlendirmek ve yeni şeyler keşfetmek isteyenler."),
        ("i-star", "3. sınıf", "Örüntü, mantık ve görsel düşünme etkinliklerine ilgi duyan öğrenciler."),
        ("i-heart", "Meraklı çocuklar", "“Neden?” ve “Nasıl?” sorularını hiç bırakmayan, bulmacalarla oynamayı seven çocuklar."),
    ], cls="who4")
    body += f"""<section class="section info-sec">
  <div class="container info-in">
    <div class="reveal">
      <span class="eyebrow">Velilere bilgi</span>
      <h2>BİLSEM tanılama süreci <span class="hl">genel olarak</span> nasıl işler?</h2>
      <p>Bilim ve Sanat Merkezleri (BİLSEM), Millî Eğitim Bakanlığı'na bağlı, özel yetenekli öğrencilerin yeteneklerini geliştirmeyi amaçlayan kurumlardır. Tanılama süreci son yıllarda ilkokul 1, 2 ve 3. sınıf öğrencileri için genel zihinsel, resim ve müzik yetenek alanlarında yürütülmektedir.</p>
      <p class="note" style="--c:#3B82F6">Tarihler ve ayrıntılar her yıl MEB'in yayımladığı “BİLSEM Öğrenci Tanılama ve Yerleştirme Kılavuzu” ile belirlenir. Güncel bilgi için mutlaka kılavuzu ve okulunuzu takip edin.</p>
    </div>
    <ol class="mini-steps">
      <li class="reveal"><b>1</b><div><h3>Aday gösterme</h3><p>Öğrenci, gözlemlerine dayanarak sınıf öğretmeni tarafından aday gösterilir.</p></div></li>
      <li class="reveal"><b>2</b><div><h3>Ön değerlendirme</h3><p>Aday öğrenciler tablet üzerinden grup tarama uygulamasına katılır.</p></div></li>
      <li class="reveal"><b>3</b><div><h3>Bireysel değerlendirme</h3><p>Ön değerlendirmede başarılı olan öğrenciler yüz yüze bireysel değerlendirmeye alınır.</p></div></li>
      <li class="reveal"><b>4</b><div><h3>Sonuç ve kayıt</h3><p>Değerlendirme sonuçlarına göre BİLSEM'e kayıt hakkı kazanan öğrenciler belirlenir.</p></div></li>
    </ol>
  </div>
</section>"""
    body += f"""<section class="section info-sec" id="bilsem-takvimi">
  <div class="container info-in">
    <div class="reveal">
      <span class="eyebrow">Sakarya'daki veliler için</span>
      <h2>2026-2027 BİLSEM <span class="hl">takvimi</span></h2>
      <p>Sakarya'da da tanılama, MEB'in ülke genelinde uyguladığı takvime göre yapılır. Süreç bu yıl ilkokul 1, 2 ve 3. sınıf öğrencilerini kapsıyor; genel zihinsel, resim ve müzik yetenek alanlarında yürütülüyor. Uygulama yerini ve saatini öğrenmek için e-Okul'da yayımlanan giriş belgesini kontrol edin.</p>
      <p class="note" style="--c:#3B82F6">Tarihler MEB'in <a href="https://orgm.meb.gov.tr/www/2026-2027-bilsem-ogrenci-tanilama-ve-yerlestirme-kilavuzu-yayimlandi/icerik/3701/tr" target="_blank" rel="noopener">2026-2027 BİLSEM Öğrenci Tanılama ve Yerleştirme Kılavuzu</a>'ndan alınmıştır. Değişiklik olabileceği için kılavuzu ve okulunuzun duyurularını takip edin. Sürecin ayrıntılı anlatımı: <a href="/blog/bilsem-sinavi-nedir-surec-nasil-isler/">Bilsem sınavı nedir, süreç nasıl işler?</a></p>
    </div>
    <ol class="mini-steps">
      <li class="reveal"><b>1</b><div><h3>21 Aralık 2026 – 26 Şubat 2027</h3><p>Ön değerlendirme uygulamaları (tablet üzerinden grup tarama).</p></div></li>
      <li class="reveal"><b>2</b><div><h3>5 Mart 2027</h3><p>Bireysel değerlendirmeye katılmaya hak kazanan öğrencilerin ilanı. İtirazlar 8–15 Mart 2027.</p></div></li>
      <li class="reveal"><b>3</b><div><h3>12 Nisan – 25 Haziran 2027</h3><p>Bireysel değerlendirme uygulamaları. Giriş belgeleri 6 Nisan 2027'de yayımlanır.</p></div></li>
      <li class="reveal"><b>4</b><div><h3>9 Temmuz 2027</h3><p>Kayıt hakkı kazanan öğrencilerin ilanı. Kayıtlar 9–27 Ağustos 2027.</p></div></li>
    </ol>
  </div>
</section>"""
    body += timeline("Nasıl işliyor?", "Sihirli Akademi'de <span class=\"hl\">Bilsem yolculuğu</span>", [
        ("Tanışma", "Çocuğu ve ailesini tanıyor, çocuğun ilgi alanlarını ve beklentileri dinliyoruz."),
        ("Beceri gözlemi", "Basit ve eğlenceli etkinliklerle çocuğun hangi becerilerde rahat, hangilerinde desteğe ihtiyaç duyduğunu gözlemliyoruz."),
        ("Etkinlik programı", "Çocuğun yaşına ve sınıfına uygun, dengeli bir etkinlik programı oluşturuyoruz."),
        ("Keşfet ve geliş", "Örüntü, görsel düşünme ve mantık etkinlikleriyle düzenli çalışıyor, her denemeyi bir öğrenme fırsatına çeviriyoruz."),
        ("Geri bildirim", "Çocuğun gelişimini ve evde yapılabilecek destekleyici etkinlikleri veliyle düzenli olarak paylaşıyoruz."),
    ])
    body += demo("Örüntüyü <span class=\"hl\">bulabilir misin?</span>",
                 "Şekillerin, renklerin ve yönlerin belli bir kurala göre sıralandığı bu küçük bulmacada soru işaretinin yerine hangi şeklin gelmesi gerektiğini bul. Her doğru cevapta yeni bir bulmaca gelir!",
                 game_puzzle())
    body += tips("Meraklı bir zihin için <span class=\"hl\">evde yapabilecekleriniz</span>", [
        ("i-chat", "Sorularına kucak açın", "“Neden?” sorusunu sabırla dinleyin; cevabı birlikte araştırmak, cevabın kendisinden daha değerlidir."),
        ("i-refresh", "Hata yapmasına izin verin", "Denemekten korkmayan çocuk daha çok öğrenir. Yanlışları düzeltmek yerine “başka nasıl olabilir?” diye sorun."),
        ("i-shapes", "Akıl oyunları oynayın", "Tangram, yapı blokları, yap-boz ve basit strateji oyunları görsel ve mantıksal düşünmeyi destekler."),
        ("i-heart", "Baskı yapmayın", "BİLSEM bir yarış değildir. Çocuğun kendini değerli hissetmesi, her sonuçtan daha önemlidir."),
        ("i-search", "Doğada gözlem", "Yaprakların şekilleri, bulutlar, böcekler… Doğa, örüntü ve merak için en zengin sınıftır."),
        ("i-pen", "Çizmeye ve üretmeye alan", "Serbest resim, origami ve kendi oyununu icat etmek yaratıcılığı besler."),
    ])
    body += faq([
        ("Sihirli Bilsem, BİLSEM sınavı mı?", "Hayır. Sihirli Bilsem resmî sınav uygulaması değildir. 1–3. sınıf öğrencilerinin düşünme becerilerini geliştirmeye yönelik özgün etkinliklerden oluşan bir programdır."),
        ("BİLSEM'e başvuruyu kim yapar?", "Tanılama sürecinde öğrenciyi sınıf öğretmeni aday gösterir. Süreç ve tarihler her yıl MEB'in yayımladığı kılavuzla belirlenir."),
        ("Hangi sınıflar katılabilir?", "Sihirli Bilsem etkinlikleri 1–3. sınıf öğrencileri için hazırlanmıştır."),
        ("Sihirli Bilsem, BİLSEM'i kazanmayı garanti eder mi?", "Hayır, hiçbir program böyle bir garanti veremez. Sihirli Bilsem'in amacı çocuğun örüntü, görsel düşünme, mantık ve problem çözme becerilerini eğlenceli bir şekilde geliştirmektir."),
        ("Sakarya'da BİLSEM sınavı ne zaman?", "Sakarya'da da MEB'in ülke geneli takvimi geçerlidir. 2026-2027 döneminde ön değerlendirme uygulamaları 21 Aralık 2026 – 26 Şubat 2027, bireysel değerlendirmeler 12 Nisan – 25 Haziran 2027 arasında yapılır. Çocuğunuzun uygulama yeri ve saati e-Okul'daki giriş belgesinde yer alır."),
        ("Çocuğum BİLSEM'e aday gösterilmediyse yine katılabilir mi?", "Elbette. Etkinlikler BİLSEM sürecinden bağımsız olarak, düşünme becerilerini geliştirmek isteyen tüm 1–3. sınıf öğrencileri için uygundur."),
    ])
    body += oyun_kutu("sihirli-bilsem")
    body += rehberler("Bilsem", "Bilsem sürecine dair <span class=\"hl\">yazılar</span>")
    body += others(s)
    body += contact_block("sihirli-bilsem", "Keşif yolculuğuna <span class=\"hl\">bugün</span> başlayın.")
    return page(s, "Sakarya Bilsem Hazırlık Kursu | Sihirli Bilsem | Sihirli Akademi",
                "Sakarya Bilsem hazırlık: Adapazarı'nda 1–3. sınıflar için örüntü, mantık ve görsel düşünme etkinlikleri. 2026-2027 BİLSEM takvimi ve süreç rehberi.",
                body)


# =====================================================================
# İLETİŞİM
# =====================================================================
def iletisim():
    body = phero(None, 'İletişim<br><span class="grad">Sizi tanımak isteriz.</span>',
                 "Çocuğunuz için en uygun programı birlikte belirleyelim. Arayın, WhatsApp'tan yazın ya da Alya İş Merkezi'ndeki kurumumuza uğrayın.",
                 [TEL, "Alya İş Merkezi", "Adapazarı / Sakarya"],
                 "<span>İletişim</span>")
    body = body.replace('href="#basvuru"', 'href="#form-alani"')
    body += contact_block(None, "Bize <span class=\"hl\">ulaşın.</span>", sid="form-alani", profiller=True)
    body += f"""<section class="section">
  <div class="container">
    {sec_head('Programlarımız', 'Hangi program <span class="hl">ilginizi çekiyor?</span>')}
    <div class="ogrid">{prog_links()}</div>
  </div>
</section>"""
    return page("iletisim", "İletişim | Sihirli Akademi Sakarya",
                f"Sihirli Akademi Sakarya iletişim: {TEL}, {ADRES1} {ADRES2}.", body)


# =====================================================================
# HAKKIMIZDA
# =====================================================================
def hakkimizda():
    return hakkimizda_sayfasi({
        "title": "Hakkımızda | Tuğçe Kasa | Sihirli Akademi Sakarya",
        "desc": "Sihirli Akademi kurucusu Tuğçe Kasa: Sakarya Üniversitesi Matematik mezunu matematik öğretmeni, hızlı okuma ve anlama eğitmeni. Sakarya.",
        "h1": 'Hakkımızda<br><span class="grad">Her çocukta bir sihir var.</span>',
        "lead": "Sihirli Akademi; matematik öğretmenliğini hızlı okuma ve anlama eğitmenliğiyle buluşturan, Sakarya'da öğrencilerin öğrenme yolculuğuna eşlik eden bir eğitim merkezidir.",
        "facts": ["Matematik öğretmenliği", "Hızlı okuma ve anlama eğitmenliği", "Sihirli Okuma · Dikkat · Bilsem Sakarya bayisi"],
        "crumb": "Hakkımızda",
        "role": "Kurucu · Matematik Öğretmeni · Hızlı Okuma ve Anlama Eğitmeni",
        "jobtitle": "Matematik Öğretmeni, Hızlı Okuma ve Anlama Eğitmeni",
        "creds": [("i-award", "Sakarya Üniversitesi, Fen Edebiyat Fakültesi, Matematik Bölümü (2013)"),
                  ("i-sigma", "Matematik öğretmeni"),
                  ("i-book", "Hızlı okuma ve anlama eğitmeni")],
        "f_eyebrow": "Kurucumuzdan",
        "f_title": 'Ders anlatmanın ötesinde: <span class="hl">potansiyeli keşfetmek</span>',
        "paras": ["2013 yılında Sakarya Üniversitesi Fen Edebiyat Fakültesi Matematik Bölümü'nden mezun oldum. Uzun yıllardır edindiğim eğitim deneyimini matematik öğretmenliği ile hızlı okuma ve anlama eğitmenliği alanlarında birleştirerek öğrencilerin öğrenme yolculuğuna eşlik ediyorum.",
                  "Amacım yalnızca ders anlatmak veya sayfaları daha hızlı çevirtmek değil; her öğrencinin kendi potansiyelini keşfetmesini, okuduğunu derinlemesine anlayabilmesini ve özgüvenle adım atabilmesini sağlamak.",
                  "Analitik düşünme alışkanlığını güçlü odaklanma ve etkili okuma teknikleriyle buluşturarak, hem okul başarısına hem de sınav süreçlerine sağlam bir temel oluşturuyorum."],
        "sign": "Kurucu",
        "p_eyebrow": "Yaklaşımımız",
        "p_title": 'Üç beceri, <span class="hl">tek sonuç</span>',
        "p_sub": "Başarı tek bir dersten gelmez. Düşünmeyi, odaklanmayı ve okumayı birlikte güçlendirdiğimizde öğrenci kendine güvenmeye başlar.",
        "pillars": [("i-sigma", "#7C3AED", "Analitik düşünme", "Matematikle gelişen; problemi parçalara ayırma, ilişki kurma ve mantıkla sonuca ulaşma alışkanlığı."),
                    ("i-eye", "#2BB3A3", "Güçlü odaklanma", "Dikkati toplayıp sürdürebilmek; öğrenilen her şeyin kalıcı olmasının ön koşulu."),
                    ("i-book", "#E4572E", "Etkili okuma", "Hızlı ama derinlemesine okumak; soruyu doğru anlamak ve zamanı verimli kullanmak.")],
        "result": ("Özgüven", "Okulda ve sınavlarda sağlam bir temel, kendi potansiyelini keşfeden bir öğrenci."),
        "w_eyebrow": "Değerlerimiz",
        "w_title": 'Nasıl <span class="hl">çalışıyoruz?</span>',
        "why": [("i-target", "Önce ölçüyoruz", "Tahminle değil; seviye testleri ve bilişsel ölçümlerle başlıyoruz."),
                ("i-user", "Kişiye özel plan", "Her çocuğun hızı farklı. Planı çocuğa göre kuruyoruz."),
                ("i-heart", "Etiket yok, baskı yok", "Her denemeyi bir öğrenme fırsatı sayıyoruz."),
                ("i-trend", "Görünür gelişim", "Skorlar, grafikler ve düzenli geri bildirimle gelişimi birlikte izliyoruz."),
                ("i-users", "Veliyle iş birliği", "Veliyi her adımda bilgilendiriyor, evde yapılabilecekleri birlikte planlıyoruz."),
                ("i-smile", "Keyifle öğrenme", "Oyunlar ve etkinliklerle öğrenmeyi bir yük değil, bir keşif haline getiriyoruz.")],
        "o_eyebrow": "Ne yapıyoruz?",
        "o_title": 'Beş program, <span class="hl">tek çatı</span>',
        "o_sub": "Matematik özel dersi ve öğrenci koçluğunun yanında, üç eğitim platformunun Sakarya'daki temsilcisiyiz.",
        "dealer": "Sihirli Akademi; <b>Sihirli Okuma</b>, <b>Sihirli Dikkat</b> ve <b>Sihirli Bilsem</b> programlarının Sakarya bayisidir.",
        "contact_h": 'Tanışmak için <span class="hl">bize yazın.</span>',
    })

# =====================================================================
# TEŞEKKÜR ve GİZLİLİK
# =====================================================================
def tesekkurler():
    return tesekkur_sayfasi({
        "title": "Teşekkürler | Sihirli Akademi Sakarya",
        "desc": "Mesajınız bize ulaştı.",
        "h1": 'Teşekkürler!<br><span class="grad">Mesajınız bize ulaştı.</span>',
        "lead": "En kısa sürede sizi arayacağız. Beklemek istemezseniz hemen arayabilir ya da WhatsApp'tan yazabilirsiniz.",
        "s_eyebrow": "Bundan sonra", "s_title": 'Sizi neler <span class="hl">bekliyor?</span>',
        "adimlar": [("Sizi arıyoruz", "Mesajınızı inceleyip verdiğiniz telefon numarasından size dönüş yapıyoruz."),
                    ("Tanışma görüşmesi", "Çocuğunuzu ve beklentilerinizi dinliyor, sorularınızı yanıtlıyoruz."),
                    ("Seviye ölçümü", "Gerekirse kısa bir seviye ölçümüyle çocuğunuzun güçlü ve gelişime açık yönlerini görüyoruz."),
                    ("Kişisel plan", "Size en uygun programı ve çalışma planını birlikte belirliyoruz.")],
        "p_eyebrow": "Bu arada", "p_title": 'Programlarımızı <span class="hl">yakından tanıyın</span>',
    })


def gizlilik():
    return gizlilik_sayfasi({
        "title": "Gizlilik Politikası ve KVKK Aydınlatma Metni | Sihirli Akademi Sakarya",
        "desc": "Sihirli Akademi Sakarya gizlilik politikası ve 6698 sayılı KVKK kapsamında aydınlatma metni.",
        "h1": 'Gizlilik Politikası<br><span class="grad">ve KVKK Aydınlatma Metni</span>',
        "lead": "Kişisel verilerinizi nasıl topladığımızı, hangi amaçla kullandığımızı ve haklarınızı açıkça anlatıyoruz.",
        "facts": ["6698 sayılı KVKK", "Veri sorumlusu: Sihirli Akademi Sakarya", "info@sakaryasihirliakademi.com"],
        "crumb": "Gizlilik Politikası",
        "tarih": "Son güncelleme: 1 Ocak 2027",
        "bolumler": [
            ("1. Veri sorumlusu", f"<p>Bu metin, 6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) kapsamında veri sorumlusu sıfatıyla <b>Sihirli Akademi Sakarya</b> tarafından hazırlanmıştır.</p><p>Adres: {ADRES1}, {ADRES2}<br>Telefon: {TEL}<br>E-posta: <a href=\"mailto:info@sakaryasihirliakademi.com\">info@sakaryasihirliakademi.com</a></p>"),
            ("2. Hangi verileri topluyoruz?", "<ul><li><b>Bilgi formu:</b> Veli adı soyadı, telefon numarası, öğrencinin sınıfı, ilgilenilen program ve mesajınız.</li><li><b>Site kullanım verileri:</b> Google Analytics aracılığıyla görüntülenen sayfalar, ziyaret süresi, cihaz ve tarayıcı bilgisi, yaklaşık konum ve site içindeki tıklamalar (telefon, WhatsApp, form gönderimi).</li><li><b>Teknik kayıtlar:</b> Güvenlik amacıyla sunucu tarafından tutulan IP adresi ve erişim zamanı.</li><li><b>Eğitici oyunlar:</b> Oyuncunun seçtiği takma ad, renk, sınıf ve oyun puanı. Ayrıntılar 10. maddededir.</li></ul><p>Sitemiz üzerinden öğrencilere ait kimlik bilgisi, sağlık verisi veya başka bir özel nitelikli kişisel veri toplamıyoruz.</p>"),
            ("3. Verilerinizi hangi amaçlarla işliyoruz?", "<ul><li>Bilgi talebinize dönüş yapmak ve ön görüşme planlamak,</li><li>Size uygun programı önerebilmek,</li><li>Sitemizin kullanımını ölçerek içeriğimizi ve hizmetlerimizi geliştirmek,</li><li>Sitemizin güvenliğini sağlamak ve kötüye kullanımı önlemek.</li></ul>"),
            ("4. Hukuki sebepler", "<p>Kişisel verileriniz KVKK'nın 5. maddesinde yer alan; bir sözleşmenin kurulmasıyla doğrudan ilgili olması, veri sorumlusunun meşru menfaati ve gerektiğinde açık rızanız hukuki sebeplerine dayanılarak, otomatik veya kısmen otomatik yollarla işlenmektedir.</p>"),
            ("5. Verilerin aktarılması", "<p>Bilgi formu aracılığıyla ilettiğiniz bilgiler, barındırma ve e-posta hizmeti aldığımız sunucular üzerinden tarafımıza ulaştırılır. Site kullanım verileri, Google Analytics hizmeti kapsamında Google LLC'ye aktarılır ve yurt dışındaki sunucularda işlenebilir. Verileriniz bunların dışında üçüncü kişilerle paylaşılmaz, satılmaz; yalnızca yasal bir zorunluluk halinde yetkili kamu kurumlarıyla paylaşılabilir.</p>"),
            ("6. Çerezler", "<p>Sitemizde, ziyaret istatistiklerini ölçmek için Google Analytics çerezleri <strong>yalnızca açık onayınızla</strong> kullanılır. İlk ziyaretinizde çıkan çubuktan onay verebilir ya da reddedebilirsiniz; reddederseniz bu çerezler hiç yüklenmez. Tercihinizi sayfanın altındaki “Çerez tercihleri” bağlantısından istediğiniz zaman değiştirebilirsiniz. Tercihlerinizi (çerez seçimi, koyu/açık tema) hatırlamak için tarayıcı depolaması kullanılır. Çerezleri tarayıcınızın ayarlarından da silebilir veya engelleyebilirsiniz; sitenin temel işlevleri çalışmaya devam eder.</p>"),
            ("7. Saklama süresi", "<p>Kişisel verileriniz, işlenme amacının gerektirdiği süre ve ilgili mevzuatta öngörülen süreler boyunca saklanır; bu sürelerin sonunda silinir, yok edilir veya anonim hale getirilir. Oyun yarış tablosundaki kayıtlar, 1 yıl boyunca oynanmazsa silinir.</p>"),
            ("8. Haklarınız", "<p>KVKK'nın 11. maddesi uyarınca; kişisel verilerinizin işlenip işlenmediğini öğrenme, işlenmişse buna ilişkin bilgi talep etme, işlenme amacını ve amacına uygun kullanılıp kullanılmadığını öğrenme, yurt içinde veya yurt dışında aktarıldığı üçüncü kişileri bilme, eksik veya yanlış işlenmişse düzeltilmesini, KVKK'da öngörülen şartlar çerçevesinde silinmesini veya yok edilmesini isteme, bu işlemlerin aktarıldığı üçüncü kişilere bildirilmesini isteme, münhasıran otomatik sistemlerle analiz edilmesi sonucu aleyhinize bir sonucun ortaya çıkmasına itiraz etme ve kanuna aykırı işleme nedeniyle zarara uğramanız halinde zararın giderilmesini talep etme haklarına sahipsiniz.</p>"),
            ("9. Başvuru", "<p>Haklarınıza ilişkin taleplerinizi <a href=\"mailto:info@sakaryasihirliakademi.com\">info@sakaryasihirliakademi.com</a> adresine e-posta göndererek ya da yukarıdaki adrese yazılı olarak iletebilirsiniz. Başvurunuz en geç 30 gün içinde ücretsiz olarak sonuçlandırılır.</p>"),
            ("10. Eğitici oyunlar ve yarış tablosu", "<p>Eğitici oyunlarımızda üyelik, gerçek ad, telefon veya e-posta istenmez. Oyuncu bir takma ad ve sınıf seçer.</p><ul><li><b>Herkese açık bilgiler:</b> Oyuncu eklendiğinde takma ad, renk, sınıf ve puan yarış tablosuna kaydedilir ve siteyi ziyaret eden herkes tarafından görülebilir. Çocuğunuzun takma ad olarak gerçek adını, soyadını veya okulunu yazmamasını rica ederiz.</li><li><b>Amaç:</b> Bu bilgiler yalnızca yarış tablosunu göstermek için kullanılır; reklam için kullanılmaz, üçüncü kişilere satılmaz.</li><li><b>Güvenlik:</b> Kötüye kullanımı önlemek için bağlantı adresinden (IP) üretilen bir özet, geçici olarak tutulur ve yarış kaydına eklenmez.</li><li><b>Cihazınızda kalanlar:</b> Oyundaki ilerleme ve ses tercihi kendi tarayıcınızda saklanır. Tarayıcı verilerini temizlerseniz silinir.</li><li><b>Tablodan çıkma:</b> Yarış tablosundaki “Beni yarıştan çıkar ve kaydımı sil” düğmesi kaydı siler. Düğmeye ulaşamıyorsanız veli olarak takma adı <a href=\"mailto:info@sakaryasihirliakademi.com\">info@sakaryasihirliakademi.com</a> adresine yazın, kaydı biz silelim.</li></ul>"),
            ("11. Değişiklikler", "<p>Bu metin gerektiğinde güncellenebilir. Güncel sürüm her zaman bu sayfada yayımlanır.</p>"),
        ],
    })


def site_haritasi():
    """sitemap.xml ve robots.txt üretir (her iki dil, hreflang eşleriyle)."""
    import datetime
    bugun = datetime.date.today().isoformat()
    anahtarlar = ["home", "hakkimizda"] + [p[0] for p in PROGS] + ["iletisim", "gizlilik"]
    satir = []
    for k in anahtarlar:
        for dil in ("tr", "en"):
            alt = "".join(
                f'\n    <xhtml:link rel="alternate" hreflang="{d}" href="{SITE}{url(k, d)}"/>' for d in ("tr", "en"))
            alt += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{url(k, "tr")}"/>'
            oncelik = "1.0" if k == "home" and dil == "tr" else ("0.8" if dil == "tr" else "0.6")
            satir.append(f"  <url>\n    <loc>{SITE}{url(k, dil)}</loc>\n    <lastmod>{bugun}</lastmod>\n    <priority>{oncelik}</priority>{alt}\n  </url>")
    for y in ("", "bilsem/", "dikkat/", "okuma/"):
        satir.append(f"  <url>\n    <loc>{SITE}/oyunlar/{y}</loc>\n    <lastmod>{bugun}</lastmod>\n    <priority>0.7</priority>\n  </url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "\n".join(satir) + "\n</urlset>\n")
    with open(os.path.join(KOK, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)
    robots = ("User-agent: *\n"
              "Allow: /\n"
              "Disallow: /_kaynak/\n"
              "Disallow: /form-gonder.php\n"
              "Disallow: /distribb-webhook.php\n\n"
              f"Sitemap: {SITE}/sitemap.xml\n"
              f"Sitemap: {SITE}/blog/sitemap.xml\n")
    with open(os.path.join(KOK, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)
    print("yazıldı: /sitemap.xml, /robots.txt")


def hata_sayfasi():
    """404 sayfası (iki dilli, arama motorlarına kapalı)."""
    body = f"""<section class="hero" style="min-height:auto"><canvas id="stars"></canvas><div class="blob b1"></div>
  <div class="container e404"><div>
    <b>404</b>
    <h1 style="font-size:clamp(1.6rem,4vw,2.4rem)">Bu sayfa sihirle kaybolmuş!</h1>
    <p>Aradığınız sayfa taşınmış ya da hiç var olmamış olabilir. / The page you are looking for could not be found.</p>
    <div class="hero-cta" style="justify-content:center"><a href="/" class="btn btn-gold">Ana Sayfa {ic('i-arrow','ic')}</a><a href="/en/" class="btn btn-ghost">English</a></div>
  </div></div></section>"""
    html = page("home", "Sayfa bulunamadı | Sihirli Akademi Sakarya", "Aradığınız sayfa bulunamadı.", body)
    html = html.replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"', 1)
    import re
    html = re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n', '', html)
    with open(os.path.join(KOK, "404.html"), "w", encoding="utf-8") as f:
        f.write(html)
    with open(os.path.join(KOK, ".htaccess"), "w", encoding="utf-8") as f:
        f.write(HTACCESS)
    print("yazıldı: /404.html, /.htaccess")


HTACCESS = """ErrorDocument 404 /404.html

# --- Tek adres: www'siz (Google'da kopya sayfa olmasın) ---
<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteCond %{HTTP_HOST} ^www\\.(.+)$ [NC]
  RewriteRule ^ https://%1%{REQUEST_URI} [R=301,L]
  # Kısa yorum adresi: /yorum -> Google İşletme Profili yorum penceresi (QR kodda bu adres var)
  RewriteRule ^yorum/?$ https://g.page/r/CVs8NndmoVnBEBM/review [R=302,L]
</IfModule>

# --- Sıkıştırma ---
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/plain text/css text/xml application/javascript text/javascript application/json application/xml image/svg+xml
</IfModule>

# --- Tarayıcı önbelleği (css/js ?v= sürümüyle yenilenir) ---
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresDefault "access plus 1 hour"
  ExpiresByType text/html "access plus 0 seconds"
  ExpiresByType text/css "access plus 1 year"
  ExpiresByType application/javascript "access plus 1 year"
  ExpiresByType text/javascript "access plus 1 year"
  ExpiresByType image/svg+xml "access plus 1 month"
  ExpiresByType image/png "access plus 1 month"
  ExpiresByType image/jpeg "access plus 1 month"
  ExpiresByType image/webp "access plus 1 month"
  ExpiresByType font/woff2 "access plus 1 year"
  ExpiresByType application/xml "access plus 1 hour"
</IfModule>
<IfModule mod_headers.c>
  <FilesMatch "\\.(css|js|woff2)$">
    Header set Cache-Control "public, max-age=31536000, immutable"
  </FilesMatch>
  <FilesMatch "\\.(svg|png|jpe?g|webp|ico)$">
    Header set Cache-Control "public, max-age=2592000"
  </FilesMatch>
</IfModule>
AddType font/woff2 .woff2
"""


def kucult():
    """style.css ve main.js'in küçültülmüş kopyalarını üretir."""
    import rcssmin, rjsmin
    for kaynak, hedef, fn in [("assets/css/style.css", "assets/css/style.min.css", rcssmin.cssmin),
                              ("assets/js/main.js", "assets/js/main.min.js", rjsmin.jsmin)]:
        with open(os.path.join(KOK, kaynak), encoding="utf-8") as f:
            veri = fn(f.read())
        with open(os.path.join(KOK, hedef), "w", encoding="utf-8") as f:
            f.write(veri)
        print("küçültüldü:", hedef, len(veri), "bayt")


def blog_sablonu():
    """Blog sayfaları için PHP şablonu (blog/_sablon.php). PHP __BASLIK__ vb. alanları doldurur."""
    import re
    html = page("blog", "__BASLIK__", "__ACIKLAMA__", "__GOVDE__")
    html = html.replace(f'href="{SITE}/blog/"', 'href="__KANONIK__"').replace(f'content="{SITE}/blog/"', 'content="__KANONIK__"')
    html = html.replace(f'content="{SITE}/assets/img/paylasim.jpg"', 'content="__GORSEL__"')
    html = re.sub(r'<link rel="alternate"[^>]*>\n', '', html)
    html = html.replace('<a href="/en/" hreflang="en" lang="en">EN</a>', '<a href="/en/" hreflang="en" lang="en" title="English">EN</a>')
    assert "\nHTML;" not in html
    with open(os.path.join(KOK, "blog", "_sablon.php"), "w", encoding="utf-8") as f:
        f.write("<?php\n// Otomatik üretilir: python3 _kaynak/sayfalar.py — elle düzenlemeyin.\nreturn <<<'HTML'\n" + html + "\nHTML;\n")
    print("yazıldı: /blog/_sablon.php")


def hepsi():
    kucult()
    yaz("home", ana_sayfa())
    yaz("matematik-ozel-dersi", matematik())
    yaz("ogrenci-koclugu", kocluk())
    yaz("sihirli-okuma", okuma())
    yaz("sihirli-dikkat", dikkat())
    yaz("sihirli-bilsem", bilsem())
    yaz("iletisim", iletisim())
    yaz("hakkimizda", hakkimizda())
    yaz("tesekkurler", tesekkurler())
    yaz("gizlilik", gizlilik())


if __name__ == "__main__":
    set_lang("tr")
    hepsi()
    import sayfalar_en
    set_lang("en")
    sayfalar_en.hepsi(yaz)
    site_haritasi()
    set_lang("tr")
    hata_sayfasi()
    blog_sablonu()
    import oyunlar_seo
    oyunlar_seo.yaz()
