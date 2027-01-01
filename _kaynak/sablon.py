# -*- coding: utf-8 -*-
"""Sihirli Akademi - ortak sayfa şablonu (Türkçe / İngilizce).
Sayfaları üretmek için depo kökünde:  python3 _kaynak/sayfalar.py
"""
import os
from urllib.parse import quote

SITE = "https://sakaryasihirliakademi.com"
TEL = "0 505 014 72 08"
TEL_LINK = "tel:+905050147208"
WA = "https://wa.me/905050147208"
MAPS = "https://maps.app.goo.gl/8sF2rT5x4kzHMf8g8"
GOOGLE_PROFIL = "https://share.google/ESgKjhQl07efk5lhc"  # Google İşletme Profili (25.12.2026 doğrulandı)
YANDEX = "https://yandex.com.tr/maps/org/65440781465/"
ADRES1 = "Cumhuriyet Mah. Çalım Sk. No: 1 Kat: 2 D: 25"
ADRES2 = "Alya İş Merkezi, Adapazarı / Sakarya"
V = "34"  # css/js önbellek sürümü
GTM = "GTM-5XNXSCZ3"  # Google etiketi (Analytics'in verdiği)

# Etkin dil: sayfalar üretilirken "tr" veya "en" yapılır
LANG = "tr"


def set_lang(l):
    global LANG
    LANG = l


def T(tr, en):
    """İki dilli metin: etkin dile göre birini döndürür."""
    return en if LANG == "en" else tr


PROGS = [
    # anahtar (tr adres), kısa ad, uzun ad, renk, açık renk, ikon, logo
    ("matematik-ozel-dersi", "Matematik", "Matematik Özel Dersi", "#7C3AED", "#EDE4FF", "i-sigma", None),
    ("ogrenci-koclugu", "Koçluk", "Öğrenci Koçluğu", "#16A34A", "#DCFCE7", "i-compass", None),
    ("sihirli-okuma", "Sihirli Okuma", "Sihirli Okuma", "#E4572E", "#FFE7DF", "i-book", "okuma"),
    ("sihirli-dikkat", "Sihirli Dikkat", "Sihirli Dikkat", "#2BB3A3", "#D5F5F1", "i-eye", "dikkat"),
    ("sihirli-bilsem", "Sihirli Bilsem", "Sihirli Bilsem", "#3B82F6", "#DFEBFF", "i-bulb", "bilsem"),
]
PROG = {p[0]: p for p in PROGS}

# İngilizce adresler ve adlar
EN = {
    "home": ("", "Home", "Home"),
    "iletisim": ("contact", "Contact", "Contact"),
    "hakkimizda": ("about", "About", "About Us"),
    "tesekkurler": ("thank-you", "Thank you", "Thank you"),
    "gizlilik": ("privacy", "Privacy", "Privacy Policy"),
    "blog": ("", "Blog", "Blog"),
    "matematik-ozel-dersi": ("math-tutoring", "Math", "Math Tutoring"),
    "ogrenci-koclugu": ("student-coaching", "Coaching", "Student Coaching"),
    "sihirli-okuma": ("sihirli-okuma", "Reading", "Speed Reading"),
    "sihirli-dikkat": ("sihirli-dikkat", "Attention", "Attention Training"),
    "sihirli-bilsem": ("sihirli-bilsem", "Bilsem", "Bilsem Skills"),
}
TR_URL = {"home": "/", "iletisim": "/iletisim/", "hakkimizda": "/hakkimizda/", "tesekkurler": "/tesekkurler/", "gizlilik": "/gizlilik/", "blog": "/blog/"}


def url(key, lang=None):
    lang = lang or LANG
    if lang == "en":
        slug = EN[key][0]
        return "/en/" + (slug + "/" if slug else "")
    return TR_URL.get(key, f"/{key}/")


def short(p):
    return EN[p[0]][1] if LANG == "en" else p[1]


def name(p):
    return EN[p[0]][2] if LANG == "en" else p[2]


ICONS = """
<symbol id="i-sigma" viewBox="0 0 24 24"><path d="M18 7V4H6l6 8-6 8h12v-3"/></symbol>
<symbol id="i-compass" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="M16.2 7.8l-2.1 6.3-6.3 2.1 2.1-6.3z"/></symbol>
<symbol id="i-book" viewBox="0 0 24 24"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></symbol>
<symbol id="i-eye" viewBox="0 0 24 24"><path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7z"/><circle cx="12" cy="12" r="3"/></symbol>
<symbol id="i-bulb" viewBox="0 0 24 24"><path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6M10 22h4"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></symbol>
<symbol id="i-chat" viewBox="0 0 24 24"><path d="M7.9 20A9 9 0 1 0 4 16.1L2 22z"/></symbol>
<symbol id="i-wa" viewBox="0 0 24 24"><path fill="currentColor" stroke="none" d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.18.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.7.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2-1.41.25-.7.25-1.29.18-1.41-.08-.13-.27-.2-.57-.35m-5.42 7.4h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.88 9.88m8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89a11.82 11.82 0 0 0-3.48-8.41z"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M5 12h14M12 5l7 7-7 7"/></symbol>
<symbol id="i-users" viewBox="0 0 24 24"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/></symbol>
<symbol id="i-user" viewBox="0 0 24 24"><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></symbol>
<symbol id="i-target" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></symbol>
<symbol id="i-trend" viewBox="0 0 24 24"><path d="M22 7 13.5 15.5 8.5 10.5 2 17"/><path d="M16 7h6v6"/></symbol>
<symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></symbol>
<symbol id="i-heart" viewBox="0 0 24 24"><path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/></symbol>
<symbol id="i-shapes" viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1"/><circle cx="17.5" cy="6.5" r="3.5"/><path d="M12.5 21l4.5-8 4.5 8z"/><rect x="3" y="14" width="7" height="7" rx="1"/></symbol>
<symbol id="i-zap" viewBox="0 0 24 24"><path d="M13 2 3 14h9l-1 8 10-12h-9z"/></symbol>
<symbol id="i-layers" viewBox="0 0 24 24"><path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5M2 12l10 5 10-5"/></symbol>
<symbol id="i-calendar" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></symbol>
<symbol id="i-award" viewBox="0 0 24 24"><circle cx="12" cy="8" r="6"/><path d="M15.5 13 17 22l-5-3-5 3 1.5-9"/></symbol>
<symbol id="i-smile" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="M8 14s1.5 2 4 2 4-2 4-2M9 9h.01M15 9h.01"/></symbol>
<symbol id="i-home" viewBox="0 0 24 24"><path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></symbol>
<symbol id="i-search" viewBox="0 0 24 24"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></symbol>
<symbol id="i-pen" viewBox="0 0 24 24"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></symbol>
<symbol id="i-moon" viewBox="0 0 24 24"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/></symbol>
<symbol id="i-refresh" viewBox="0 0 24 24"><path d="M21 12a9 9 0 1 1-3-6.7L21 8"/><path d="M21 3v5h-5"/></symbol>
<symbol id="i-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></symbol>
<symbol id="i-fb" viewBox="0 0 24 24"><path fill="currentColor" stroke="none" d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21z"/></symbol>
<symbol id="i-ig" viewBox="0 0 24 24"><rect x="2.5" y="2.5" width="19" height="19" rx="5.5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r="1" fill="currentColor" stroke="none"/></symbol>
<symbol id="i-star" viewBox="0 0 24 24"><path d="M12 2l3 6.5 7 .8-5.2 4.8 1.4 7L12 17.6 5.8 21.1l1.4-7L2 9.3l7-.8z"/></symbol>
"""


def ic(n, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c}><use href="#{n}"/></svg>'


def wa_link(msg):
    return f"{WA}?text={quote(msg)}"


def header(active):
    items = [("home", T("Ana Sayfa", "Home")), ("hakkimizda", T("Hakkımızda", "About"))] + [(p[0], short(p)) for p in PROGS]
    links = "\n".join(
        f'      <a href="{url(k)}"{" class=\"active\"" if k == active else ""}>{t}</a>' for k, t in items)
    tr_on = ' class="on"' if LANG == "tr" else ""
    en_on = ' class="on"' if LANG == "en" else ""
    return f"""<header class="nav" id="nav">
  <div class="topbar">
    <div class="container tb-in">
      <a href="{TEL_LINK}" class="tb-call">{ic('i-phone')}<span class="tb-lbl">{T('<span class="tb-h">Hemen </span>Ara', 'Call<span class="tb-h"> Now</span>')}</span><span class="tb-num">{TEL}</span></a>
      <div class="tools">
        <a href="/oyunlar/" class="oyun-l">{ic('i-shapes')}<span>{T('<i class="oy-uz">Eğitici </i>Oyunlar', '<i class="oy-uz">Educational </i>Games')}</span></a>
        <details class="ogiris">
          <summary>{ic('i-user')}<span class="og-uzun">{T('Öğrenci girişi', 'Student login')}</span><span class="og-kisa">{T('Giriş', 'Login')}</span></summary>
          <div class="og-menu">
            <a href="https://sihirliokuma.com/giris-yap" target="_blank" rel="noopener nofollow"><i style="--c:#E4572E"></i>Sihirli Okuma</a>
            <a href="https://sihirlidikkat.com/uygulama/giris" target="_blank" rel="noopener nofollow"><i style="--c:#2BB3A3"></i>Sihirli Dikkat</a>
            <a href="https://sihirlibilsem.com.tr/" target="_blank" rel="noopener nofollow"><i style="--c:#3B82F6"></i>Sihirli Bilsem</a>
          </div>
        </details>
        <div class="lang" role="group" aria-label="{T('Dil', 'Language')}">
          <a href="{url(active, 'tr')}" hreflang="tr" lang="tr"{tr_on}>TR</a>
          <a href="{url(active, 'en')}" hreflang="en" lang="en"{en_on}>EN</a>
        </div>
        <button class="theme-btn" id="themeBtn" type="button" aria-label="{T('Koyu / açık tema', 'Dark / light theme')}">{ic('i-sun', 't-sun')}{ic('i-moon', 't-moon')}</button>
      </div>
    </div>
  </div>
  <div class="container nav-in">
    <a href="{url('home')}" class="brand" aria-label="Sihirli Akademi">
      <img src="/assets/logo/akademi-beyaz.svg" class="logo-w" alt="Sihirli Akademi" width="140" height="63">
      <img src="/assets/logo/akademi-koyu.svg" class="logo-d" alt="" width="140" height="63">
    </a>
    <nav class="menu" id="menu">
{links}
      <a href="{url('iletisim')}" class="btn btn-gold btn-sm{' active' if active == 'iletisim' else ''}">{T('İletişim', 'Contact')}</a>
    </nav>
    <button class="burger" id="burger" aria-label="{T('Menüyü aç', 'Open menu')}"><span></span><span></span><span></span></button>
  </div>
</header>"""


FACEBOOK = "https://www.facebook.com/1527910343736187"
INSTAGRAM = [("sihirliakademi", "Sihirli Akademi"), ("sakaryasihirliokuma", "Sihirli Okuma"),
             ("sakaryasihirlidikkat", "Sihirli Dikkat"), ("sakaryasihirlibilsem", "Sihirli Bilsem")]


def footer():
    plinks = "\n".join(f'        <a href="{url(p[0])}">{name(p)}</a>' for p in PROGS)
    ig = "".join(f'<a href="https://www.instagram.com/{h}/" target="_blank" rel="noopener" title="{ad} Instagram">{ic("i-ig")}@{h}</a>' for h, ad in INSTAGRAM)
    return f"""<footer class="footer">
  <div class="container foot-in">
    <div>
      <img src="/assets/logo/akademi-beyaz.svg" alt="Sihirli Akademi" width="150" height="68">
      <p>{T('Sihirli Okuma, Sihirli Dikkat ve Sihirli Bilsem programlarının Sakarya bayisi. Matematik özel dersi ve öğrenci koçluğu.',
            'The Sakarya franchise of the Sihirli Okuma, Sihirli Dikkat and Sihirli Bilsem programs. Math tutoring and student coaching.')}</p>
      <div class="foot-logos">
        <img src="/assets/logo/okuma-beyaz.svg" alt="Sihirli Okuma" height="52">
        <img src="/assets/logo/dikkat-beyaz.svg" alt="Sihirli Dikkat" height="52">
        <img src="/assets/logo/bilsem-beyaz.svg" alt="Sihirli Bilsem" height="52">
      </div>
    </div>
    <div class="foot-col">
      <h4>{T('Programlar', 'Programs')}</h4>
{plinks}
    </div>
    <div class="foot-col">
      <h4>{T('İletişim', 'Contact')}</h4>
      <a href="{url('hakkimizda')}">{ic('i-user')} {T('Hakkımızda', 'About us')}</a>
      <a href="/blog/">{ic('i-pen')} {T('Blog', 'Blog (in Turkish)')}</a>
      <a href="/oyunlar/">{ic('i-shapes')} {T('Eğitici oyunlar', 'Educational games (in Turkish)')}</a>
      <a href="{TEL_LINK}">{ic('i-phone')} {TEL}</a>
      <a href="{WA}" target="_blank" rel="noopener">{ic('i-wa')} WhatsApp</a>
      <a href="{MAPS}" target="_blank" rel="noopener">{ic('i-pin')} {ADRES1}<br>{ADRES2}</a>
    </div>
  </div>
  <div class="container foot-ig" aria-label="{T('Sosyal medya', 'Social media')}">
    <span>{ic("i-ig")} {T('Bizi sosyal medyada takip edin', 'Follow us on social media')}</span>
    <div><a href="{FACEBOOK}" target="_blank" rel="noopener" title="Sihirli Akademi Facebook">{ic("i-fb")}Facebook</a>{ig}</div>
  </div>
  <div class="container copy">© <span id="yr">2026</span> Sihirli Akademi Sakarya · {T('Tüm hakları saklıdır.', 'All rights reserved.')} · <a href="{url('gizlilik')}">{T('Gizlilik Politikası ve KVKK', 'Privacy Policy')}</a> · <button type="button" class="cerez-ac" id="cerezAc">{T('Çerez tercihleri', 'Cookie settings')}</button>
    <span class="imza">{T('Web tasarım', 'Web design')}: <a href="https://rekaajans.com" target="_blank" rel="noopener" title="{T('Sakarya reklam ajansı', 'Advertising agency in Sakarya')}">Reka Ajans</a> · {T('Sakarya reklam ajansı', 'advertising agency in Sakarya')}</span></div>
</footer>
<div class="cerez" id="cerez" role="dialog" aria-live="polite" aria-label="{T('Çerez bildirimi', 'Cookie notice')}" hidden>
  <p>{T('Sitemizi geliştirmek için, onay vermeniz hâlinde ziyaret istatistiklerini ölçen Google Analytics çerezlerini kullanıyoruz. Onay vermezseniz bu çerezler kullanılmaz; site normal çalışır.', 'With your consent, we use Google Analytics cookies to measure visits and improve our site. If you decline, these cookies are not used and the site works normally.')} <a href="{url('gizlilik')}">{T('Ayrıntılar', 'Details')}</a></p>
  <div class="cerez-btn"><button type="button" class="btn btn-ghost-d" id="cerezHayir">{T('Reddet', 'Decline')}</button><button type="button" class="btn btn-gold" id="cerezEvet">{T('Kabul et', 'Accept')}</button></div>
</div>
<a href="{wa_link(T('Merhaba, bilgi almak istiyorum.', 'Hello, I would like to get some information.'))}" class="wa-float" target="_blank" rel="noopener" aria-label="WhatsApp">{ic('i-wa')}<span>{T('Bize yazın', 'Message us')}</span></a>"""


def sayfa_adi(key):
    if key == "home":
        return T("Ana Sayfa", "Home")
    if key == "iletisim":
        return T("İletişim", "Contact")
    if key == "hakkimizda":
        return T("Hakkımızda", "About Us")
    if key == "tesekkurler":
        return T("Teşekkürler", "Thank you")
    if key == "gizlilik":
        return T("Gizlilik Politikası", "Privacy Policy")
    if key == "blog":
        return "Blog"
    return name(PROG[key])


ILCELER = ["Adapazarı", "Serdivan", "Erenler", "Arifiye", "Sapanca", "Akyazı", "Hendek",
           "Karasu", "Kocaali", "Ferizli", "Söğütlü", "Karapürçek", "Geyve", "Pamukova",
           "Taraklı", "Kaynarca"]


def hizmet_alani():
    sak = {"@type": "AdministrativeArea", "name": "Sakarya"}
    return [sak] + [{"@type": "City", "name": i, "containedInPlace": sak} for i in ILCELER]


BOLGE_KW = {
    "sihirli-okuma": ("Hızlı okuma kursu", "Speed reading course"),
    "sihirli-dikkat": ("Dikkat eğitimi", "Attention training"),
    "sihirli-bilsem": ("Bilsem hazırlık", "BİLSEM preparation"),
    "matematik-ozel-dersi": ("Matematik özel ders", "Math tutoring"),
    "ogrenci-koclugu": ("Eğitim koçluğu", "Student coaching"),
}


def bolgeler(prog_key=None):
    kw = BOLGE_KW.get(prog_key)
    if kw:
        h = T(f"{kw[0]}: Sakarya'nın tüm ilçelerinden öğrencilere açık",
              f"{kw[1]} for students from every district of Sakarya")
    else:
        h = T("Sakarya'nın tüm ilçelerine hizmet veriyoruz", "Serving every district of Sakarya")
    p = T("Kurumumuz Adapazarı'nda, Alya İş Merkezi'nde. Serdivan, Erenler, Arifiye ve Sapanca'dan kısa sürede ulaşılıyor; "
          "Sakarya'nın 16 ilçesinin tamamından öğrenci kabul ediyoruz.",
          "Our centre is in Adapazarı, at Alya İş Merkezi, a short trip from Serdivan, Erenler, Arifiye and Sapanca. "
          "We welcome students from all 16 districts of Sakarya.")
    chips = "".join(f"<li>{i}</li>" for i in ILCELER)
    return f"""<div class="container"><div class="bolge reveal">
      <h3>{ic('i-pin')} {h}</h3>
      <p>{p}</p>
      <ul class="ilce">{chips}</ul>
    </div></div>"""


def yapisal_veri(key):
    """Google için yapılandırılmış veri (JSON-LD)."""
    import json
    org = {
        "@type": "EducationalOrganization", "@id": SITE + "/#kurum",
        "name": "Sihirli Akademi Sakarya", "url": SITE + "/",
        "logo": SITE + "/assets/img/logo-kare.png", "image": SITE + "/assets/img/paylasim.jpg",
        "telephone": "+905050147208", "email": "info@sakaryasihirliakademi.com",
        "address": {"@type": "PostalAddress", "streetAddress": ADRES1 + " Alya İş Merkezi",
                    "addressLocality": "Adapazarı", "addressRegion": "Sakarya", "addressCountry": "TR"},
        "areaServed": hizmet_alani(),
        "founder": {"@type": "Person", "name": "Tuğçe Kasa"},
        "hasMap": MAPS,
        "sameAs": [GOOGLE_PROFIL, YANDEX] + [f"https://www.instagram.com/{h}/" for h, _ in INSTAGRAM] + [FACEBOOK],
    }
    graf = [org]
    if key != "home":
        graf.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": sayfa_adi("home"), "item": SITE + url("home")},
            {"@type": "ListItem", "position": 2, "name": sayfa_adi(key), "item": SITE + url(key)}]})
    if key in PROG:
        graf.append({"@type": "Service", "name": sayfa_adi(key), "serviceType": sayfa_adi(key),
                     "url": SITE + url(key), "provider": {"@id": SITE + "/#kurum"},
                     "areaServed": hizmet_alani(),
                     "inLanguage": LANG})
    veri = {"@context": "https://schema.org", "@graph": graf}
    return '<script type="application/ld+json">' + json.dumps(veri, ensure_ascii=False) + '</script>'


def page(key, title, desc, body):
    path = url(key)
    full = SITE + path
    pr = PROG.get(key)
    mstyle = f' style="--c:{pr[3]};--c2:{pr[4]}"' if pr else ''
    return img_duzenle(f"""<!DOCTYPE html>
<html lang="{LANG}">
<head>
<meta charset="UTF-8">
<!-- Google Tag Manager -->
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('consent','default',{{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'}});gtag('js',new Date());
(function(w,d,i){{var ok=0;function y(){{if(ok)return;ok=1;gtag('consent','update',{{analytics_storage:'granted'}});w.dataLayer.push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var j=d.createElement('script');j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;d.head.appendChild(j);}}
w.gtmYukle=function(){{['pointerdown','keydown','scroll','touchstart'].forEach(function(e){{w.addEventListener(e,y,{{once:true,passive:true}});}});if(d.readyState==='complete')setTimeout(y,1500);else w.addEventListener('load',function(){{setTimeout(y,3500);}});}};
var c=null;try{{c=localStorage.getItem('cerez')}}catch(e){{}}if(c==='evet')w.gtmYukle();}})(window,document,'{GTM}');</script>
<!-- End Google Tag Manager -->
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<script>try{{var t=localStorage.getItem('tema');if(t)document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script>
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{full}">
<link rel="alternate" hreflang="tr" href="{SITE + url(key, 'tr')}">
<link rel="alternate" hreflang="en" href="{SITE + url(key, 'en')}">
<link rel="alternate" hreflang="x-default" href="{SITE + url(key, 'tr')}">
<meta name="theme-color" content="#0F1B3D">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{full}">
<meta property="og:locale" content="{T('tr_TR', 'en_US')}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:image" content="{SITE}/assets/img/paylasim.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="675">
<meta property="og:site_name" content="Sihirli Akademi Sakarya">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/montserrat-latin-ext.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/montserrat-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>{satir_ici_css()}</style>
{yapisal_veri(key)}
</head>
<body>
<!-- Google Tag Manager (noscript) -->
<!-- End Google Tag Manager (noscript) -->
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{ICONS}</defs></svg>
<div class="progress" id="progress"></div>
{header(key)}
<main{mstyle}>
{body}
</main>
{footer()}
<script src="/assets/js/main.min.js?v={V}" defer></script>
</body>
</html>
""")


SVG_BOYUT = {}


def satir_ici_css():
    """Küçültülmüş CSS'i sayfaya gömer: ayrı CSS isteği yok, ilk görüntü daha hızlı."""
    import os
    kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(kok, "assets/css/style.min.css"), encoding="utf-8") as f:
        return f.read().replace("</style", "<\\/style")


def img_duzenle(html):
    """Görsellere boyut ipucu ve tembel yükleme ekler (PageSpeed)."""
    import re, os
    kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def boyut(src):
        if src not in SVG_BOYUT:
            w = h = None
            try:
                t = open(os.path.join(kok, src.lstrip("/").split("?")[0]), encoding="utf-8").read(4000)
                m = re.search(r'viewBox="[\d.\-]+ [\d.\-]+ ([\d.]+) ([\d.]+)"', t)
                if m:
                    w, h = round(float(m.group(1))), round(float(m.group(2)))
            except OSError:
                pass
            SVG_BOYUT[src] = (w, h)
        return SVG_BOYUT[src]

    def duzelt(m):
        tag = m.group(0)
        src = re.search(r'src="([^"]+)"', tag).group(1)
        ust = 'logo-w' in tag or 'logo-d' in tag or 'pv-logo' in tag or 'data-ust' in tag
        ek = ""
        if "width=" not in tag and src.endswith(".svg"):
            w, h = boyut(src)
            if w:
                ek += f' width="{w}" height="{h}"'
                tag = re.sub(r'\sheight="\d+"', '', tag)
        if "loading=" not in tag:
            ek += ' fetchpriority="high"' if 'logo-w' in tag else ('' if ust else ' loading="lazy" decoding="async"')
        return tag[:-1] + ek + ">"
    html = re.sub(r'<div class="orbit-core"><img ', '<div class="orbit-core"><img data-ust ', html)
    return re.sub(r'<img\b[^>]*>', duzelt, html)


# ---------- Bölüm yardımcıları ----------

def sec_head(eyebrow, title, sub=None, light=False):
    s = f'<p>{sub}</p>' if sub else ""
    return f"""<div class="sec-head reveal">
      <span class="eyebrow{' light' if light else ''}">{eyebrow}</span>
      <h2>{title}</h2>
      {s}
    </div>"""


def phero(key, title_html, lead, facts, crumb):
    p = PROG.get(key)
    c = p[3] if p else "#D4A73A"
    if p and p[6]:
        visual = f'<img src="/assets/logo/{p[6]}-beyaz.svg" alt="{name(p)}" class="pv-logo">'
    elif p:
        visual = f'<div class="pv-icon">{ic(p[5])}</div><div class="pv-name">{name(p)}</div>'
    else:
        visual = '<img src="/assets/logo/akademi-beyaz.svg" alt="Sihirli Akademi" class="pv-logo">'
    facts_html = "".join(f"<span>{ic('i-star')}{f}</span>" for f in facts)
    nm = name(p) if p else "Sihirli Akademi"
    msg = T(f"Merhaba, {nm} hakkında bilgi almak istiyorum.", f"Hello, I would like to get information about {nm}.")
    return f"""<section class="hero phero" style="--c:{c}">
  <canvas id="stars"></canvas>
  <div class="blob b1" style="background:{c}"></div><div class="blob b3"></div>
  <div class="container phero-in">
    <div class="hero-text">
      <nav class="crumb reveal" aria-label="{T('Sayfa yolu', 'Breadcrumb')}"><a href="{url('home')}">{T('Ana Sayfa', 'Home')}</a><span>/</span>{crumb}</nav>
      <h1 class="reveal">{title_html}</h1>
      <p class="lead reveal">{lead}</p>
      <div class="hero-cta reveal">
        <a href="#basvuru" class="btn btn-gold magnetic">{T('Ön görüşme ayarla', 'Book a first meeting')} {ic('i-arrow','ic')}</a>
        <a href="{wa_link(msg)}" target="_blank" rel="noopener" class="btn btn-ghost btn-wa magnetic">{ic('i-wa','ic')} {T("WhatsApp'tan Sor", 'Ask on WhatsApp')}</a>
      </div>
      <div class="facts reveal">{facts_html}</div>
    </div>
    <div class="pvisual reveal" aria-hidden="true">
      <div class="pv-card">{visual}</div>
      <span class="pv-dot d1"></span><span class="pv-dot d2"></span><span class="pv-dot d3"></span>
      <span class="pv-ring"></span>
    </div>
  </div>
</section>"""


def intro(title, paras, box_title, box_items):
    ps = "".join(f"<p>{x}</p>" for x in paras)
    li = "".join(f"<li>{ic('i-check')}<span>{x}</span></li>" for x in box_items)
    return f"""<section class="section">
  <div class="container intro">
    <div class="intro-text reveal">
      <span class="eyebrow">{T('Program hakkında', 'About the program')}</span>
      <h2>{title}</h2>
      {ps}
    </div>
    <aside class="intro-box reveal">
      <h3>{box_title}</h3>
      <ul class="feats">{li}</ul>
    </aside>
  </div>
</section>"""


def grid_cards(eyebrow, title, sub, items, cls="who", soft=False):
    cards = "".join(
        f'<div class="icard tilt reveal"><div class="card-ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p></div>'
        for i, t, d in items)
    return f"""<section class="section{' soft' if soft else ''}">
  <div class="container">
    {sec_head(eyebrow, title, sub)}
    <div class="igrid {cls}">{cards}</div>
  </div>
</section>"""


def timeline(eyebrow, title, steps, sub=None):
    li = "".join(
        f'<li class="reveal"><b>{n:02d}</b><div><h3>{t}</h3><p>{d}</p></div></li>'
        for n, (t, d) in enumerate(steps, 1))
    return f"""<section class="section tl-sec">
  <div class="container narrow">
    {sec_head(eyebrow, title, sub)}
    <ol class="timeline">{li}</ol>
  </div>
</section>"""


def demo(title, text, widget):
    return f"""<section class="section demo-sec">
  <div class="container demo-in">
    <div class="reveal">
      <span class="eyebrow">{T('Hemen dene', 'Try it now')}</span>
      <h2>{title}</h2>
      <p class="demo-p">{text}</p>
    </div>
    <div class="prog-visual reveal">{widget}</div>
  </div>
</section>"""


def tips(title, items):
    cards = "".join(
        f'<div class="tip reveal"><div class="tip-ic">{ic(i)}</div><div><h3>{t}</h3><p>{d}</p></div></div>'
        for i, t, d in items)
    return f"""<section class="section soft">
  <div class="container">
    {sec_head(T('Veliler için', 'For parents'), title, T('Evde küçük dokunuşlar, büyük farklar yaratır.', 'Small touches at home make a big difference.'))}
    <div class="tips">{cards}</div>
  </div>
</section>"""


def faq(items, title=None, eyebrow=None):
    title = title or T("Sık sorulan sorular", "Frequently asked questions")
    eyebrow = eyebrow or T("SSS", "FAQ")
    d = "".join(f'<details class="reveal"><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    import json, re
    sss = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": re.sub("<[^>]+>", "", q),
         "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in items]}
    d += '<script type="application/ld+json">' + json.dumps(sss, ensure_ascii=False) + '</script>'
    return f"""<section class="section" id="sss">
  <div class="container narrow">
    {sec_head(eyebrow, title)}
    <div class="faq">{d}</div>
  </div>
</section>"""


def prog_links(exclude=None):
    return "".join(
        f'<a href="{url(p[0])}" class="ocard reveal" style="--c:{p[3]}"><span class="card-ic">{ic(p[5])}</span><b>{name(p)}</b>{ic("i-arrow","oa")}</a>'
        for p in PROGS if p[0] != exclude)


def rehberler(etiket, title, sub=None, adet=6):
    """blog-icerik/ içindeki bu etiketli yazılardan en yenileri (program sayfası > blog iç bağlantı merkezi)."""
    import json, glob, html as h
    kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ys = []
    for f in glob.glob(os.path.join(kok, "blog-icerik", "*.json")):
        try:
            y = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        if y.get("yayinda") and y.get("etiket") == etiket:
            ys.append(y)
    ys.sort(key=lambda y: y.get("tarih", ""), reverse=True)
    if not ys:
        return ""
    kart = ""
    for y in ys[:adet]:
        sl = y["slug"]
        g = (f'<img src="/assets/img/blog/{sl}.jpg" alt="" loading="lazy" width="1200" height="675">'
             if os.path.exists(os.path.join(kok, "assets", "img", "blog", sl + ".jpg")) else '<span class="bk-yer">✦</span>')
        kart += (f'<a href="/blog/{sl}/" class="bkart reveal"><div class="bk-img">{g}</div><div class="bk-ic">'
                 f'<h3>{h.escape(y["baslik"])}</h3><p>{h.escape(y.get("aciklama", ""))}</p><span class="more">Devamını oku →</span></div></a>')
    return f"""<section class="section rehber">
  <div class="container">
    {sec_head('Rehber yazılar', title, sub)}
    <div class="bgrid">{kart}</div>
  </div>
</section>"""


OYUN = {
    "sihirli-okuma": ("okuma", "Ücretsiz okuma oyunları", "Kitap Diyarı'nda hece birleştirme, kelime avı, göz takibi ve okuduğunu anlama dahil dokuz okuma oyunu var. 1-8. sınıflar için, üyelik gerekmez.", "Okuma oyunlarını oyna"),
    "sihirli-dikkat": ("dikkat", "Ücretsiz dikkat oyunları", "Dikkat Galaksisi'nde farkı bul, sayı avı, labirent ve sıra hatırlama dahil dokuz dikkat oyunu var. 1-8. sınıflar için, üyelik gerekmez.", "Dikkat oyunlarını oyna"),
    "sihirli-bilsem": ("bilsem", "Ücretsiz Bilsem oyunları", "Zekâ Adaları'nda örüntü, matris, küp sayma ve döndürme dahil dokuz zekâ oyunu var. 1, 2 ve 3. sınıflar için, üyelik gerekmez.", "Bilsem oyunlarını oyna"),
}


def oyun_kutu(key):
    """Program sayfasından ilgili oyuna görselli bağlantı."""
    k, b, t, l = OYUN[key]
    return f"""<section class="section oyun-kutu">
  <div class="container">
    <a href="/oyunlar/{k}/" class="ok-kart reveal"><img src="/assets/img/oyun/oyun-{k}.jpg" alt="{b}: oyun ekranı" loading="lazy" width="1200" height="630">
      <div><h2>{b}</h2><p>{t}</p><span class="btn btn-gold">{l}</span></div></a>
  </div>
</section>"""


def others(current):
    return f"""<section class="section others">
  <div class="container">
    {sec_head(T('Diğer programlar', 'Other programs'), T('Birlikte daha güçlü', 'Stronger together'))}
    <div class="ogrid">{prog_links(current)}</div>
  </div>
</section>"""


def contact_block(prog_key=None, heading=None, map_=True, sid="basvuru", profiller=False):
    heading = heading or T('Sihirli yolculuğa <span class="hl">bugün</span> başlayın.', 'Start the magic journey <span class="hl">today.</span>')
    opts = "".join(
        f"<option{' selected' if prog_key == p[0] else ''}>{name(p)}</option>" for p in PROGS)
    m = f"""<div class="container"><div class="map reveal">
      <iframe title="Sihirli Akademi" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Sihirli%20Akademi%2C%20Cumhuriyet%20Mah.%20%C3%87al%C4%B1m%20Sk.%20No%3A1%2C%20Adapazar%C4%B1%2C%20Sakarya&amp;output=embed&amp;hl={LANG}"></iframe>
    </div>""" + (f"""
    <div class="map-links reveal">
      <a class="btn btn-ghost btn-sm" href="{GOOGLE_PROFIL}" target="_blank" rel="noopener">{ic('i-pin')} {T('Google Haritalar', 'Google Maps')}</a>
      <a class="btn btn-ghost btn-sm" href="{YANDEX}" target="_blank" rel="noopener">{ic('i-pin')} {T('Yandex Haritalar', 'Yandex Maps')}</a>
    </div>""" if profiller else "") + """</div>""" if map_ else ""
    return f"""<section class="contact" id="{sid}">
  <div class="container contact-in">
    <div class="contact-info reveal">
      <span class="eyebrow light">{T('İletişim', 'Contact')}</span>
      <h2>{heading}</h2>
      <p>{T('Ön görüşme için bize ulaşın, çocuğunuza en uygun programı birlikte belirleyelim.', "Get in touch for a first meeting and let's choose the best program for your child together.")}</p>
      <a class="ci" href="{TEL_LINK}">{ic('i-phone')}<div><small>{T('Telefon', 'Phone')}</small><b>{TEL}</b></div></a>
      <a class="ci" href="{WA}" target="_blank" rel="noopener">{ic('i-wa')}<div><small>WhatsApp</small><b>{T('Hemen yazın', 'Message us now')}</b></div></a>
      <a class="ci" href="{MAPS}" target="_blank" rel="noopener">{ic('i-pin')}<div><small>{T('Adres', 'Address')}</small><b>{ADRES1}<br>{ADRES2}</b></div></a>
    </div>
    <form class="form wa-form reveal" action="/form-gonder.php" method="post" novalidate>
      <h3>{T('Bilgi formu', 'Information form')}</h3>
      <p>{T('Formu doldurun, en kısa sürede sizi arayalım.', "Fill in the form and we'll call you back as soon as possible.")}</p>
      <label>{T('Veli adı soyadı', "Parent's full name")}<input name="ad" required maxlength="80" autocomplete="name" placeholder="{T('Adınız Soyadınız', 'Your full name')}"></label>
      <label>{T('Telefon', 'Phone')}<input name="tel" type="tel" required maxlength="30" autocomplete="tel" inputmode="tel" placeholder="05xx xxx xx xx"></label>
      <label>{T('Öğrencinin sınıfı', "Student's grade")}<input name="sinif" maxlength="40" placeholder="{T('Örn. 4. sınıf', 'e.g. 4th grade')}"></label>
      <label>{T('İlgilendiğiniz program', 'Program of interest')}
        <select name="program">{opts}<option>{T('Henüz karar vermedim', 'Not decided yet')}</option></select>
      </label>
      <label>{T('Mesajınız', 'Your message')}<textarea name="mesaj" rows="3" maxlength="2000" placeholder="{T('Sormak istedikleriniz...', 'Your questions...')}"></textarea></label>
      <input type="text" name="web" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <input type="hidden" name="dil" value="{LANG}">
      <p class="form-msg" role="status" aria-live="polite"></p>
      <button class="btn btn-gold magnetic" type="submit"><span class="bt">{T('Gönder', 'Send')}</span> {ic('i-arrow','ic')}</button>
      <small class="form-note">{T("Bilgileriniz yalnızca size dönüş yapmak için kullanılır", 'Your details are used only to get back to you')} (<a href="{url('gizlilik')}">{T('Gizlilik ve KVKK', 'Privacy')}</a>). {T("Dilerseniz WhatsApp'tan da yazabilirsiniz.", 'You can also message us on WhatsApp.')}</small>
      <input type="hidden" name="sonra" value="{url('tesekkurler')}">
    </form>
  </div>
  {m}
  {bolgeler(prog_key)}
</section>"""


# ---------- Oyunlar ----------

def game_math():
    return f"""<div class="game" id="mathGame">
  <div class="game-head"><b>⚡ {T('Hızlı Matematik', 'Quick Math')}</b><span>{T('Seri', 'Streak')}: <b id="mStreak">0</b> · {T('En iyi', 'Best')}: <b id="mBest">0</b></span></div>
  <div class="game-q" id="mQ">7 × 8 = ?</div>
  <div class="game-opts" id="mOpts"></div>
  <div class="game-bar"><i id="mTime"></i></div>
  <p class="game-note">{T('Doğru cevaba tıkla, serini büyüt! Doğru bildikçe süre kısalır.', 'Tap the right answer to grow your streak! The timer gets shorter as you go.')}</p>
</div>"""


def game_plan():
    rows = T(
        [("Pzt", "Matematik · Kesirler tekrarı"), ("Sal", "Türkçe · 20 dk Sihirli Okuma"), ("Çar", "Fen · Konu özeti çıkar"),
         ("Per", "Matematik · 30 soru"), ("Cum", "Deneme sınavı"), ("Cmt", "Deneme analizi · Koç görüşmesi")],
        [("Mon", "Math · Review fractions"), ("Tue", "Reading · 20 min Sihirli Okuma"), ("Wed", "Science · Write a summary"),
         ("Thu", "Math · 30 questions"), ("Fri", "Practice exam"), ("Sat", "Exam review · Coach meeting")])
    li = "".join(f"<li><i></i><span>{d}</span>{t}</li>" for d, t in rows)
    return f"""<div class="planner" id="planner">
  <div class="pl-head">
    <div><small>{T('Örnek haftalık plan', 'Sample weekly plan')}</small><b>{T('7. sınıf öğrencisi', '7th grade student')}</b></div>
    <div class="ring"><svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="16"/><circle cx="20" cy="20" r="16" class="ring-fg" id="ringFg"/></svg><span id="ringTxt">0%</span></div>
  </div>
  <ul class="tasks" id="tasks">{li}</ul>
  <p class="game-note">{T('Görevlere tıklayarak işaretleyebilirsin.', 'Tap a task to tick it off.')}</p>
</div>"""


def game_read():
    return f"""<div class="reader">
  <div class="game-head"><b>👀 {T('Hızını Dene', 'Test Your Speed')}</b><span><b id="wpmVal">250</b> {T('kelime/dk', 'words/min')}</span></div>
  <div class="reader-screen"><div id="rWord">{T('Hazır mısın?', 'Ready?')}</div></div>
  <input type="range" id="wpm" min="150" max="700" step="50" value="250" aria-label="{T('Okuma hızı', 'Reading speed')}">
  <div class="reader-cta"><button class="btn btn-c btn-sm" id="rStart">▶ {T('Başlat', 'Start')}</button><small>{T('Kaydırıcıyla hızı artır, gözünü ekranın ortasından ayırma.', 'Use the slider to speed up and keep your eyes on the centre.')}</small></div>
</div>"""


def game_schulte():
    return f"""<div class="schulte">
  <div class="game-head"><b>🎯 {T('Dikkat Tablosu', 'Focus Grid')}</b><span>{T('Süre', 'Time')}: <b id="sTime">0.0</b> {T('sn', 's')}</span></div>
  <p class="game-note">{T("1'den 16'ya kadar sırayla tıkla!", 'Tap the numbers from 1 to 16 in order!')}</p>
  <div class="grid" id="sGrid"></div>
  <div class="reader-cta"><button class="btn btn-c btn-sm" id="sReset">↻ {T('Yeniden karıştır', 'Shuffle again')}</button><small id="sMsg">{T('Sıradaki', 'Next')}: <b>1</b></small></div>
</div>"""


def game_puzzle():
    return f"""<div class="puzzle">
  <div class="game-head"><b>🧩 {T('Sıradaki hangisi?', 'What comes next?')}</b><span>{T('Puan', 'Score')}: <b id="pScore">0</b></span></div>
  <div class="seq" id="pSeq"></div>
  <div class="opts" id="pOpts"></div>
  <p class="game-note" id="pMsg">{T('Örüntüyü bul, doğru şekli seç.', 'Find the pattern and pick the right shape.')}</p>
</div>"""


# ---------- Hakkımızda sayfası (iki dil ortak düzen) ----------

def hakkimizda_sayfasi(m):
    """m: dile göre metinler sözlüğü."""
    import json
    paras = "".join(f"<p>{x}</p>" for x in m["paras"])
    creds = "".join(f"<li>{ic(i)}<span>{t}</span></li>" for i, t in m["creds"])
    pillars = ""
    for n, (i, c, t, d) in enumerate(m["pillars"]):
        if n:
            pillars += '<span class="pl-op reveal">+</span>'
        pillars += f'<div class="pillar reveal" style="--c:{c}"><div class="card-ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p></div>'
    pillars += f'<span class="pl-op reveal">=</span><div class="pillar result reveal"><div class="card-ic">{ic("i-star")}</div><h3>{m["result"][0]}</h3><p>{m["result"][1]}</p></div>'
    why = "".join(f'<div class="icard tilt reveal"><div class="card-ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in m["why"])
    person = {
        "@context": "https://schema.org", "@type": "Person", "name": "Tuğçe Kasa",
        "jobTitle": m["jobtitle"],
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "Sakarya Üniversitesi"},
        "worksFor": {"@type": "EducationalOrganization", "name": "Sihirli Akademi Sakarya", "url": SITE + "/"},
        "url": SITE + url("hakkimizda"),
        "image": SITE + "/assets/img/tugce-kasa.jpg",
    }
    body = phero(None, m["h1"], m["lead"], m["facts"], f"<span>{m['crumb']}</span>")
    body += f"""<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>
<section class="section">
  <div class="container founder">
    <aside class="f-card reveal">
      <figure class="f-foto"><picture><source srcset="/assets/img/tugce-kasa.webp" type="image/webp"><img src="/assets/img/tugce-kasa.jpg" width="720" height="720" alt="{T('Tuğçe Kasa illüstrasyonu: sınıfta, matematik kitabıyla', 'Illustration of Tuğçe Kasa in a classroom with a math book')}" loading="lazy" decoding="async"></picture></figure>
      <h3>Tuğçe Kasa</h3>
      <p class="f-role">{m['role']}</p>
      <ul class="f-creds">{creds}</ul>
    </aside>
    <div class="f-text reveal">
      <span class="eyebrow">{m['f_eyebrow']}</span>
      <h2>{m['f_title']}</h2>
      <blockquote>{paras}</blockquote>
      <p class="f-sign">— Tuğçe Kasa, <span>{m['sign']}</span></p>
    </div>
  </div>
</section>
<section class="section soft">
  <div class="container">
    {sec_head(m['p_eyebrow'], m['p_title'], m['p_sub'])}
    <div class="pillars">{pillars}</div>
  </div>
</section>
<section class="section">
  <div class="container">
    {sec_head(m['w_eyebrow'], m['w_title'])}
    <div class="igrid">{why}</div>
  </div>
</section>
<section class="section soft">
  <div class="container">
    {sec_head(m['o_eyebrow'], m['o_title'], m['o_sub'])}
    <div class="ogrid">{prog_links()}</div>
    <div class="dealer reveal">
      <div class="dealer-logos">
        <img src="/assets/logo/okuma.svg" alt="Sihirli Okuma" class="lg-d"><img src="/assets/logo/okuma-beyaz.svg" alt="" class="lg-l">
        <img src="/assets/logo/dikkat.svg" alt="Sihirli Dikkat" class="lg-d"><img src="/assets/logo/dikkat-beyaz.svg" alt="" class="lg-l">
        <img src="/assets/logo/bilsem.svg" alt="Sihirli Bilsem" class="lg-d"><img src="/assets/logo/bilsem-beyaz.svg" alt="" class="lg-l">
      </div>
      <p>{m['dealer']}</p>
    </div>
  </div>
</section>
"""
    body += contact_block(None, m["contact_h"])
    return page("hakkimizda", m["title"], m["desc"], body)


# ---------- Teşekkür ve Gizlilik sayfaları ----------

def tesekkur_sayfasi(m):
    adim = "".join(f'<li class="reveal"><b>{n}</b><div><h3>{t}</h3><p>{d}</p></div></li>' for n, (t, d) in enumerate(m["adimlar"], 1))
    body = f"""<section class="hero phero" style="--c:#16A34A">
  <canvas id="stars"></canvas><div class="blob b1" style="background:#16A34A"></div><div class="blob b3"></div>
  <div class="container" style="position:relative;text-align:center;max-width:760px">
    <div class="ty-check reveal">{ic('i-check')}</div>
    <h1 class="reveal">{m['h1']}</h1>
    <p class="lead reveal" style="margin:0 auto">{m['lead']}</p>
    <div class="hero-cta reveal" style="justify-content:center">
      <a href="{TEL_LINK}" class="btn btn-gold magnetic">{ic('i-phone','ic')} {TEL}</a>
      <a href="{WA}" target="_blank" rel="noopener" class="btn btn-ghost btn-wa magnetic">{ic('i-wa','ic')} WhatsApp</a>
    </div>
  </div>
</section>
<section class="section">
  <div class="container narrow">
    {sec_head(m['s_eyebrow'], m['s_title'])}
    <ol class="mini-steps ty-steps">{adim}</ol>
  </div>
</section>
<section class="section soft">
  <div class="container">
    {sec_head(m['p_eyebrow'], m['p_title'])}
    <div class="ogrid">{prog_links()}</div>
  </div>
</section>"""
    html = page("tesekkurler", m["title"], m["desc"], body)
    return html.replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"', 1)


def gizlilik_sayfasi(m):
    bolumler = "".join(f'<h2>{b}</h2>{icerik}' for b, icerik in m["bolumler"])
    body = phero(None, m["h1"], m["lead"], m["facts"], f"<span>{m['crumb']}</span>")
    body = body.replace('href="#basvuru"', f'href="{url("iletisim")}"')
    body += f"""<section class="section">
  <div class="container narrow legal reveal">
    <p class="legal-date">{m['tarih']}</p>
    {bolumler}
  </div>
</section>"""
    return page("gizlilik", m["title"], m["desc"], body)
