"""Depodan blog yazısı yayınlama aracı.

Kullanım (depo kökünden):
  python3 _kaynak/yazi_yayinla.py --slug dikkat-gelistirme-oyunlari \
      --baslik "Dikkat Geliştirme Oyunları: Evde 10 Dakikalık Etkinlikler" \
      --aciklama "150-160 karakterlik meta açıklama" \
      --html /tmp/yazi.html --kelime "dikkat geliştirme oyunları" \
      --etiket "Dikkat" --renk "#2BB3A3" --ikon goz --sira 1

Yaptıkları:
  1. blog-icerik/<slug>.json dosyasını yazar (İstanbul saatiyle tarih).
  2. assets/img/blog/<slug>.jpg kapağını üretir (insan figürsüz marka kapağı).
  3. --sira verilirse _kaynak/BLOG-PLANI.md takviminde o satırı "yayında" diye işaretler.
Sonrasında: git add -A && git commit && git push (Plesk otomatik yayınlar).
"""
import argparse, json, os, re, sys, datetime

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RENKLER = {"Dikkat": "#2BB3A3", "Hızlı okuma": "#E4572E", "Bilsem": "#3B82F6",
           "Matematik": "#7C3AED", "Koçluk": "#16A34A"}
IKONLAR = {"Dikkat": "goz", "Hızlı okuma": "kitap", "Bilsem": "yildiz",
           "Matematik": "hesap", "Koçluk": "hedef"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", required=True)
    ap.add_argument("--baslik", required=True)
    ap.add_argument("--aciklama", required=True)
    ap.add_argument("--html", required=True, help="Yazı gövdesinin HTML dosyası (h1 yok)")
    ap.add_argument("--kelime", default="")
    ap.add_argument("--etiket", default="Blog")
    ap.add_argument("--renk", default="")
    ap.add_argument("--ikon", default="")
    ap.add_argument("--sira", type=int, default=0, help="BLOG-PLANI.md takvimindeki sıra no")
    ap.add_argument("--kapaksiz", action="store_true")
    a = ap.parse_args()

    if not re.fullmatch(r"[a-z0-9-]{3,90}", a.slug):
        sys.exit("slug yalnızca küçük harf, rakam ve tire içermeli (Türkçe karakter yok)")
    html = open(a.html, encoding="utf-8").read().strip()
    if len(html) < 2000:
        sys.exit("HTML çok kısa görünüyor")
    if re.search(r"<h1[\s>]", html, re.I):
        sys.exit("Gövdede <h1> olmamalı (başlık şablondan gelir)")

    simdi = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).replace(microsecond=0).isoformat()
    hedef = os.path.join(KOK, "blog-icerik", a.slug + ".json")
    eski = json.load(open(hedef, encoding="utf-8")) if os.path.exists(hedef) else {}
    veri = {
        "slug": a.slug, "baslik": a.baslik, "aciklama": a.aciklama[:170], "html": html,
        "gorsel": "", "gorsel_alt": a.baslik, "kelime": a.kelime, "yayinda": True,
        "tarih": eski.get("tarih", simdi), "guncelleme": simdi, "kaynak_id": "depo", "etiket": a.etiket,
    }
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    with open(hedef, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=1)
    print("yazı:", hedef)

    if not a.kapaksiz:
        sys.path.insert(0, os.path.join(KOK, "_kaynak", "kapak"))
        try:
            from kapak import uret
            uret(a.slug, a.baslik, a.etiket, a.renk or RENKLER.get(a.etiket, "#D4A73A"),
                 a.ikon or IKONLAR.get(a.etiket, "yildiz"))
        except Exception as e:  # kapak üretilemezse yazı yine yayınlanır
            print("UYARI: kapak üretilemedi:", e)

    if a.sira:
        p = os.path.join(KOK, "_kaynak", "BLOG-PLANI.md")
        s = open(p, encoding="utf-8").read()
        s2, n = re.subn(rf"^\| {a.sira} \| (.+?) \| (.+?) \|$",
                        rf"| {a.sira} | \1 | \2 | ✅ {simdi[:10]} /blog/{a.slug}/ |", s, count=1, flags=re.M)
        if n:
            open(p, "w", encoding="utf-8").write(s2)
            print("plan güncellendi: sıra", a.sira)
        else:
            print("UYARI: planda sıra bulunamadı veya zaten işaretli:", a.sira)
    # Program sayfalarındaki "rehber yazılar" bölümü yeni yazıyı göstersin
    try:
        sys.path.insert(0, os.path.join(KOK, "_kaynak"))
        import sayfalar
        sayfalar.set_lang("tr")
        for k, fn in [("sihirli-okuma", sayfalar.okuma), ("sihirli-dikkat", sayfalar.dikkat),
                      ("sihirli-bilsem", sayfalar.bilsem), ("matematik-ozel-dersi", sayfalar.matematik),
                      ("ogrenci-koclugu", sayfalar.kocluk)]:
            sayfalar.yaz(k, fn())
    except Exception as e:
        print("UYARI: program sayfaları güncellenemedi:", e)
    print("yayın adresi: https://sakaryasihirliakademi.com/blog/%s/" % a.slug)


if __name__ == "__main__":
    main()
