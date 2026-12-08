# -*- coding: utf-8 -*-
"""Sihirli Akademi - ortak sayfa şablonu.
Sayfaları üretmek için depo kökünde:  python3 _kaynak/sayfalar.py
"""

SITE = "https://sakaryasihirliakademi.com"
TEL = "0 505 014 72 08"
TEL_LINK = "tel:+905050147208"
WA = "https://wa.me/905050147208"
MAPS = "https://maps.app.goo.gl/8sF2rT5x4kzHMf8g8"
ADRES1 = "Cumhuriyet Mah. Çalım Sk. No: 1 Kat: 2 D: 25"
ADRES2 = "Alya İş Merkezi, Adapazarı / Sakarya"
V = "5"  # css/js önbellek sürümü

PROGS = [
    # slug, kısa ad, uzun ad, renk, açık renk, ikon, logo
    ("matematik-ozel-dersi", "Matematik", "Matematik Özel Dersi", "#7C3AED", "#EDE4FF", "i-sigma", None),
    ("ogrenci-koclugu", "Koçluk", "Öğrenci Koçluğu", "#16A34A", "#DCFCE7", "i-compass", None),
    ("sihirli-okuma", "Sihirli Okuma", "Sihirli Okuma", "#E4572E", "#FFE7DF", "i-book", "okuma"),
    ("sihirli-dikkat", "Sihirli Dikkat", "Sihirli Dikkat", "#2BB3A3", "#D5F5F1", "i-eye", "dikkat"),
    ("sihirli-bilsem", "Sihirli Bilsem", "Sihirli Bilsem", "#3B82F6", "#DFEBFF", "i-bulb", "bilsem"),
]
PROG = {p[0]: p for p in PROGS}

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
<symbol id="i-star" viewBox="0 0 24 24"><path d="M12 2l3 6.5 7 .8-5.2 4.8 1.4 7L12 17.6 5.8 21.1l1.4-7L2 9.3l7-.8z"/></symbol>
"""


def ic(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c}><use href="#{name}"/></svg>'


def wa_link(msg):
    from urllib.parse import quote
    return f"{WA}?text={quote(msg)}"


def header(active):
    items = [("/", "Ana Sayfa", "home")] + [(f"/{p[0]}/", p[1], p[0]) for p in PROGS]
    links = "\n".join(
        f'      <a href="{u}"{" class=\"active\"" if k == active else ""}>{t}</a>' for u, t, k in items)
    return f"""<header class="nav" id="nav">
  <div class="container nav-in">
    <a href="/" class="brand" aria-label="Sihirli Akademi ana sayfa">
      <img src="/assets/logo/akademi-beyaz.svg" class="logo-w" alt="Sihirli Akademi" width="140" height="63">
      <img src="/assets/logo/akademi-koyu.svg" class="logo-d" alt="" width="140" height="63">
    </a>
    <nav class="menu" id="menu">
{links}
      <a href="/iletisim/" class="btn btn-gold btn-sm{' active' if active == 'iletisim' else ''}">İletişim</a>
    </nav>
    <button class="burger" id="burger" aria-label="Menüyü aç"><span></span><span></span><span></span></button>
  </div>
</header>"""


def footer():
    plinks = "\n".join(f'        <a href="/{p[0]}/">{p[2]}</a>' for p in PROGS)
    return f"""<footer class="footer">
  <div class="container foot-in">
    <div>
      <img src="/assets/logo/akademi-beyaz.svg" alt="Sihirli Akademi" width="150" height="68">
      <p>Sihirli Okuma, Sihirli Dikkat ve Sihirli Bilsem programlarının Sakarya bayisi. Matematik özel dersi ve öğrenci koçluğu.</p>
      <div class="foot-logos">
        <img src="/assets/logo/okuma-beyaz.svg" alt="Sihirli Okuma" height="52">
        <img src="/assets/logo/dikkat-beyaz.svg" alt="Sihirli Dikkat" height="52">
        <img src="/assets/logo/bilsem-beyaz.svg" alt="Sihirli Bilsem" height="52">
      </div>
    </div>
    <div class="foot-col">
      <h4>Programlar</h4>
{plinks}
    </div>
    <div class="foot-col">
      <h4>İletişim</h4>
      <a href="{TEL_LINK}">{ic('i-phone')} {TEL}</a>
      <a href="{WA}" target="_blank" rel="noopener">{ic('i-wa')} WhatsApp</a>
      <a href="{MAPS}" target="_blank" rel="noopener">{ic('i-pin')} {ADRES1}<br>{ADRES2}</a>
    </div>
  </div>
  <div class="container copy">© <span id="yr">2026</span> Sihirli Akademi Sakarya · Tüm hakları saklıdır.</div>
</footer>
<a href="{wa_link('Merhaba, bilgi almak istiyorum.')}" class="wa-float" target="_blank" rel="noopener" aria-label="WhatsApp'tan yazın">{ic('i-wa')}<span>Bize yazın</span></a>"""


def page(path, title, desc, body, active):
    url = SITE + path
    pr = PROG.get(active)
    mstyle = f' style="--c:{pr[3]};--c2:{pr[4]}"' if pr else ''
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0F1B3D">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="tr_TR">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v={V}">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"EducationalOrganization","name":"Sihirli Akademi Sakarya","url":"{SITE}/","telephone":"+905050147208","address":{{"@type":"PostalAddress","streetAddress":"{ADRES1} Alya İş Merkezi","addressLocality":"Adapazarı","addressRegion":"Sakarya","addressCountry":"TR"}}}}
</script>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{ICONS}</defs></svg>
<div class="preloader" id="preloader"><div class="pl-bar"></div><div class="pl-text"><b>Sihirli</b> Akademi</div></div>
<div class="progress" id="progress"></div>
{header(active)}
<main{mstyle}>
{body}
</main>
{footer()}
<script src="/assets/js/main.js?v={V}"></script>
</body>
</html>
"""


# ---------- Bölüm yardımcıları ----------

def sec_head(eyebrow, title, sub=None, light=False):
    s = f'<p>{sub}</p>' if sub else ""
    return f"""<div class="sec-head reveal">
      <span class="eyebrow{' light' if light else ''}">{eyebrow}</span>
      <h2>{title}</h2>
      {s}
    </div>"""


def phero(slug, title_html, lead, facts, crumb):
    p = PROG.get(slug)
    c = p[3] if p else "#D4A73A"
    if p and p[6]:
        visual = f'<img src="/assets/logo/{p[6]}-beyaz.svg" alt="{p[2]}" class="pv-logo">'
    elif p:
        visual = f'<div class="pv-icon">{ic(p[5])}</div><div class="pv-name">{p[2]}</div>'
    else:
        visual = '<img src="/assets/logo/akademi-beyaz.svg" alt="Sihirli Akademi" class="pv-logo">'
    facts_html = "".join(f"<span>{ic('i-star')}{f}</span>" for f in facts)
    name = p[2] if p else "Program"
    return f"""<section class="hero phero" style="--c:{c}">
  <canvas id="stars"></canvas>
  <div class="blob b1" style="background:{c}"></div><div class="blob b3"></div>
  <div class="container phero-in">
    <div class="hero-text">
      <nav class="crumb reveal" aria-label="Sayfa yolu"><a href="/">Ana Sayfa</a><span>/</span>{crumb}</nav>
      <h1 class="reveal">{title_html}</h1>
      <p class="lead reveal">{lead}</p>
      <div class="hero-cta reveal">
        <a href="#basvuru" class="btn btn-gold magnetic">Ön görüşme ayarla {ic('i-arrow','ic')}</a>
        <a href="{wa_link(f'Merhaba, {name} hakkında bilgi almak istiyorum.')}" target="_blank" rel="noopener" class="btn btn-ghost btn-wa magnetic">{ic('i-wa','ic')} WhatsApp'tan Sor</a>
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
      <span class="eyebrow">Program hakkında</span>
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
      <span class="eyebrow">Hemen dene</span>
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
    {sec_head('Veliler için', title, 'Evde küçük dokunuşlar, büyük farklar yaratır.')}
    <div class="tips">{cards}</div>
  </div>
</section>"""


def faq(items, title="Sık sorulan sorular", eyebrow="SSS"):
    d = "".join(f'<details class="reveal"><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    return f"""<section class="section" id="sss">
  <div class="container narrow">
    {sec_head(eyebrow, title)}
    <div class="faq">{d}</div>
  </div>
</section>"""


def others(current):
    cards = ""
    for p in PROGS:
        if p[0] == current:
            continue
        cards += f'<a href="/{p[0]}/" class="ocard reveal" style="--c:{p[3]}"><span class="card-ic">{ic(p[5])}</span><b>{p[2]}</b>{ic("i-arrow","oa")}</a>'
    return f"""<section class="section others">
  <div class="container">
    {sec_head('Diğer programlar', 'Birlikte daha güçlü')}
    <div class="ogrid">{cards}</div>
  </div>
</section>"""


def contact_block(prog_name=None, heading="Sihirli yolculuğa <span class=\"hl\">bugün</span> başlayın.", map_=True, sid="basvuru"):
    opts = "".join(
        f"<option{' selected' if prog_name == p[2] else ''}>{p[2]}</option>" for p in PROGS)
    m = f"""<div class="container"><div class="map reveal">
      <iframe title="Sihirli Akademi konum" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Alya%20%C4%B0%C5%9F%20Merkezi%2C%20Cumhuriyet%20Mah.%20%C3%87al%C4%B1m%20Sk.%20No%3A1%2C%20Adapazar%C4%B1%2C%20Sakarya&amp;output=embed"></iframe>
    </div></div>""" if map_ else ""
    return f"""<section class="contact" id="{sid}">
  <div class="container contact-in">
    <div class="contact-info reveal">
      <span class="eyebrow light">İletişim</span>
      <h2>{heading}</h2>
      <p>Ön görüşme için bize ulaşın, çocuğunuza en uygun programı birlikte belirleyelim.</p>
      <a class="ci" href="{TEL_LINK}">{ic('i-phone')}<div><small>Telefon</small><b>{TEL}</b></div></a>
      <a class="ci" href="{WA}" target="_blank" rel="noopener">{ic('i-wa')}<div><small>WhatsApp</small><b>Hemen yazın</b></div></a>
      <a class="ci" href="{MAPS}" target="_blank" rel="noopener">{ic('i-pin')}<div><small>Adres</small><b>{ADRES1}<br>{ADRES2}</b></div></a>
    </div>
    <form class="form wa-form reveal">
      <h3>Bilgi formu</h3>
      <p>Formu doldurun, mesajınız WhatsApp üzerinden bize ulaşsın.</p>
      <label>Veli adı soyadı<input name="ad" required placeholder="Adınız Soyadınız"></label>
      <label>Öğrencinin sınıfı<input name="sinif" placeholder="Örn. 4. sınıf"></label>
      <label>İlgilendiğiniz program
        <select name="program">{opts}<option>Henüz karar vermedim</option></select>
      </label>
      <label>Mesajınız<textarea name="mesaj" rows="3" placeholder="Sormak istedikleriniz..."></textarea></label>
      <button class="btn btn-gold magnetic" type="submit">{ic('i-wa','ic')} WhatsApp ile gönder</button>
    </form>
  </div>
  {m}
</section>"""


# ---------- Oyunlar ----------

GAME_MATH = """<div class="game" id="mathGame">
  <div class="game-head"><b>⚡ Hızlı Matematik</b><span>Seri: <b id="mStreak">0</b> · En iyi: <b id="mBest">0</b></span></div>
  <div class="game-q" id="mQ">7 × 8 = ?</div>
  <div class="game-opts" id="mOpts"></div>
  <div class="game-bar"><i id="mTime"></i></div>
  <p class="game-note">Doğru cevaba tıkla, serini büyüt! Doğru bildikçe süre kısalır.</p>
</div>"""

GAME_PLAN = """<div class="planner" id="planner">
  <div class="pl-head">
    <div><small>Örnek haftalık plan</small><b>7. sınıf öğrencisi</b></div>
    <div class="ring"><svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="16"/><circle cx="20" cy="20" r="16" class="ring-fg" id="ringFg"/></svg><span id="ringTxt">0%</span></div>
  </div>
  <ul class="tasks" id="tasks">
    <li><i></i><span>Pzt</span>Matematik · Kesirler tekrarı</li>
    <li><i></i><span>Sal</span>Türkçe · 20 dk Sihirli Okuma</li>
    <li><i></i><span>Çar</span>Fen · Konu özeti çıkar</li>
    <li><i></i><span>Per</span>Matematik · 30 soru</li>
    <li><i></i><span>Cum</span>Deneme sınavı</li>
    <li><i></i><span>Cmt</span>Deneme analizi · Koç görüşmesi</li>
  </ul>
  <p class="game-note">Görevlere tıklayarak işaretleyebilirsin.</p>
</div>"""

GAME_READ = """<div class="reader">
  <div class="game-head"><b>👀 Hızını Dene</b><span><b id="wpmVal">250</b> kelime/dk</span></div>
  <div class="reader-screen"><div id="rWord">Hazır mısın?</div></div>
  <input type="range" id="wpm" min="150" max="700" step="50" value="250" aria-label="Okuma hızı">
  <div class="reader-cta"><button class="btn btn-c btn-sm" id="rStart">▶ Başlat</button><small>Kaydırıcıyla hızı artır, gözünü ekranın ortasından ayırma.</small></div>
</div>"""

GAME_SCHULTE = """<div class="schulte">
  <div class="game-head"><b>🎯 Dikkat Tablosu</b><span>Süre: <b id="sTime">0.0</b> sn</span></div>
  <p class="game-note">1'den 16'ya kadar sırayla tıkla!</p>
  <div class="grid" id="sGrid"></div>
  <div class="reader-cta"><button class="btn btn-c btn-sm" id="sReset">↻ Yeniden karıştır</button><small id="sMsg">Sıradaki: <b>1</b></small></div>
</div>"""

GAME_PUZZLE = """<div class="puzzle">
  <div class="game-head"><b>🧩 Sıradaki hangisi?</b><span>Puan: <b id="pScore">0</b></span></div>
  <div class="seq" id="pSeq"></div>
  <div class="opts" id="pOpts"></div>
  <p class="game-note" id="pMsg">Örüntüyü bul, doğru şekli seç.</p>
</div>"""
