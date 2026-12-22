# Günlük blog yazısı rehberi (Sihirli Akademi Sakarya)

## Sıra
`_kaynak/BLOG-PLANI.md` → "Günlük yazı takvimi" tablosunda Durum sütunu boş olan ilk satır. Günde bir yazı.

## Ana sayfalar ve hedef kelimeler
Blog yazısı ana kelimeyi başlıkta birebir hedeflemez. İlgili ana sayfaya bu kelimeyle bağlantı verir.

| Küme | Ana sayfa | Bağlantı metni |
|---|---|---|
| Hızlı okuma | https://sakaryasihirliakademi.com/sihirli-okuma/ | Sakarya hızlı okuma kursu |
| Dikkat | https://sakaryasihirliakademi.com/sihirli-dikkat/ | Sakarya dikkat eğitimi |
| Bilsem | https://sakaryasihirliakademi.com/sihirli-bilsem/ | Sakarya Bilsem hazırlık |
| Matematik | https://sakaryasihirliakademi.com/matematik-ozel-dersi/ | Sakarya matematik özel ders |
| Koçluk | https://sakaryasihirliakademi.com/ogrenci-koclugu/ | Sakarya eğitim koçluğu |

## Kurum bilgileri (yalnızca bunlar; uydurma yok)
- Sihirli Akademi (Sakarya). Adres: Cumhuriyet Mah. Çalım Sk. No: 1 Kat: 2 D: 25 Alya İş Merkezi, Adapazarı / Sakarya. Tel: 0 505 014 72 08.
- Sakarya'nın 16 ilçesinin tamamından öğrenci kabul eder. Kurucu: Tuğçe Kasa, matematik öğretmeni ve hızlı okuma eğitmeni (2013, Sakarya Üniversitesi Fen Edebiyat Fakültesi Matematik Bölümü mezunu).
- Hizmetler: Matematik özel ders (birebir ya da küçük grup; LGS, YKS), öğrenci/eğitim koçluğu, Sihirli Okuma (hızlı okuma), Sihirli Dikkat (dikkat eğitimi), Sihirli Bilsem (1-3. sınıf Bilsem hazırlık). Sihirli Akademi bu üç programın Sakarya bayisidir.

## Yasaklar
- Uydurma istatistik, öğrenci başarı hikâyesi, veli yorumu, ücret bilgisi.
- "MEB onaylı" ifadesi, garanti, kesin sonuç, %100, mucize.
- Dikkat eğitimi teşhis ya da tedavi değildir. DEHB şüphesinde uzmana yönlendirilir.
- Bilsem'de kazanma garantisi verilmez.
- Rakip kurum adı, pazar yeri ya da alakasız dış bağlantı. İnsan figürlü görsel.
- Güncel tarih, takvim veya kural (Bilsem takvimi, LGS tarihi vb.) yazılacaksa önce resmi kaynaktan (meb.gov.tr, osym.gov.tr) doğrulanır. Doğrulanamazsa tarih verilmez, resmi kaynağa yönlendirilir.

## Biçim (gövde HTML'i, h1 yok)
- Türkçe, velilere hitap eden sıcak ama bilgilendirici dil. 1.500–2.500 kelime. Birinci çoğul şahıs ("Sihirli Akademi'de ... yapıyoruz") az ve yerinde.
- Açılış paragrafı soruyu doğrudan cevaplar (yapay zekâ özetleri için).
- `<nav class="table-of-contents"><h3>İçindekiler</h3><ul>…</ul></nav>`; her `<h2>`'nin benzersiz ASCII bir id'si olur.
- En az bir `<div class="pro-tip"><strong>İpucu:</strong> …</div>` ve bir `<div class="key-takeaway"><strong>Akılda kalsın:</strong> …</div>`.
- Sonda `<h2 id="sikca-sorulan-sorular">Sıkça Sorulan Sorular</h2>` ve 4–5 soru (h3 + p).
- Bağlantılar:
  - İlgili ana sayfaya hedef bağlantı metniyle 1 bağlantı.
  - Başka bir ana sayfaya ya da yayındaki bir blog yazısına 1–2 bağlantı.
  - Hızlı okuma dışındaki yazılarda da konu uygun düşüyorsa https://sakaryasihirliakademi.com/sihirli-okuma/ sayfasına "Sakarya hızlı okuma kursu" metniyle 1 bağlantı (öncelikli kelime; site sahibinin isteği, 22.12.2026). Zorlama bağlantı verilmez.
  - Sonda https://sakaryasihirliakademi.com/iletisim/ adresine yumuşak bir çağrı.
  - Gerekiyorsa 1–2 resmi kaynak (meb.gov.tr, osym.gov.tr); bağlantının açıldığı önceden kontrol edilir.
- İlçe adları doğal cümlelerde geçebilir (Serdivan, Erenler vb.); art arda liste hâlinde dizilmez.
- Slug: küçük harf ASCII ve tire (ğ→g, ş→s, ı→i, ö→o, ü→u, ç→c). Meta açıklama 150–160 karakter.

## Yayın
```
python3 _kaynak/yazi_yayinla.py --slug ... --baslik "..." --aciklama "..." --html /tmp/yazi.html \
  --kelime "..." --etiket "Dikkat|Hızlı okuma|Bilsem|Matematik|Koçluk" --sira N
git add -A && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -m "Blog: <başlık>" && git push
```
Ardından yayın adresi açılarak (WebFetch) yazının göründüğü kontrol edilir.
