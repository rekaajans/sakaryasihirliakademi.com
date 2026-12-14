"""Blog kapak görseli üretir (insan figürsüz, marka renklerinde).
Kullanım: python3 _kaynak/kapak/kapak.py <slug> "<Başlık>" "<Etiket>" <renk> <ikon>
ikon: kitap | hesap | hedef | goz | yildiz"""
import sys, os, html
from playwright.sync_api import sync_playwright
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IKON = {
 "hesap": '<text x="50" y="68" font-size="58" text-anchor="middle" fill="currentColor" font-weight="800">∑</text>',
 "kitap": '<path d="M14 24c12-6 26-6 36 2 10-8 24-8 36-2v54c-12-6-26-6-36 2-10-8-24-8-36-2z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M50 26v54" stroke="currentColor" stroke-width="5"/>',
 "hedef": '<circle cx="50" cy="50" r="36" fill="none" stroke="currentColor" stroke-width="5"/><circle cx="50" cy="50" r="22" fill="none" stroke="currentColor" stroke-width="5"/><circle cx="50" cy="50" r="8" fill="currentColor"/>',
 "goz": '<path d="M8 50s16-28 42-28 42 28 42 28-16 28-42 28S8 50 8 50z" fill="none" stroke="currentColor" stroke-width="5"/><circle cx="50" cy="50" r="12" fill="currentColor"/>',
 "yildiz": '<path d="M50 10l11 26 28 3-21 19 6 28-24-14-24 14 6-28-21-19 28-3z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/>',
}
def uret(slug, baslik, etiket, renk="#D4A73A", ikon="yildiz"):
    font = "file://" + os.path.join(KOK, "assets/fonts/montserrat-latin-ext.woff2")
    font2 = "file://" + os.path.join(KOK, "assets/fonts/montserrat-latin.woff2")
    logo = "file://" + os.path.join(KOK, "assets/logo/akademi-beyaz.svg")
    sayfa = f"""<html><head><style>
@font-face{{font-family:M;src:url({font2}) format('woff2');font-weight:100 900;unicode-range:U+0000-00FF,U+0131,U+2000-206F}}
@font-face{{font-family:M;src:url({font}) format('woff2');font-weight:100 900;unicode-range:U+0100-02BA}}
body{{margin:0;width:1200px;height:675px;font-family:M,sans-serif;overflow:hidden;
background:radial-gradient(circle at 85% 20%,{renk}55,transparent 45%),radial-gradient(circle at 10% 100%,#7C3AED44,transparent 50%),linear-gradient(150deg,#141d44,#1f2d6b);color:#fff;position:relative}}
.st{{position:absolute;border-radius:50%;background:#fff}}
.ik{{position:absolute;right:90px;top:150px;width:300px;height:300px;color:{renk};opacity:.9}}
.hl{{position:absolute;right:60px;top:120px;width:360px;height:360px;border-radius:50%;border:2px dashed {renk}88}}
.e{{position:absolute;left:80px;top:90px;display:inline-block;padding:10px 22px;border-radius:99px;background:{renk};color:#141d44;font-weight:800;font-size:22px;letter-spacing:.5px}}
h1{{position:absolute;left:80px;top:170px;width:640px;font-size:{58 if len(baslik)<42 else 50}px;line-height:1.15;font-weight:800;margin:0}}
img{{position:absolute;left:80px;bottom:60px;height:74px}}
.u{{position:absolute;left:80px;right:80px;bottom:160px;height:3px;background:linear-gradient(90deg,{renk},transparent)}}
</style></head><body>
{''.join(f'<i class="st" style="left:{(i*137)%1200}px;top:{(i*89)%675}px;width:{1+i%3}px;height:{1+i%3}px;opacity:{.2+(i%5)/10}"></i>' for i in range(70))}
<div class="hl"></div><svg class="ik" viewBox="0 0 100 100">{IKON.get(ikon, IKON['yildiz'])}</svg>
<span class="e">{html.escape(etiket)}</span><h1>{html.escape(baslik)}</h1><div class="u"></div><img src="{logo}">
</body></html>"""
    yol = os.path.join(KOK, "assets/img/blog", slug + ".jpg")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 675})
        gecici = "/tmp/_kapak.html"
        open(gecici, "w", encoding="utf-8").write(sayfa)
        pg.goto("file://" + gecici); pg.wait_for_timeout(600)
        pg.screenshot(path=yol, type="jpeg", quality=86); b.close()
    print("kapak:", yol)
if __name__ == "__main__":
    uret(*sys.argv[1:])
