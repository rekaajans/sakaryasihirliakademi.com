# Blog içerikleri (depodan yayın)

Her yazı `<slug>.json` dosyasıdır. Git'e gönderilince Plesk ile yayına girer.
Alanlar: slug, baslik, aciklama (meta, 150-160 karakter), html, gorsel (boş bırakılabilir; assets/img/blog/<slug>.jpg varsa o kullanılır),
gorsel_alt, kelime, yayinda (true), tarih ve guncelleme (ISO 8601, +03:00), kaynak_id ("depo").
HTML okunurken blog/_ortak.php içindeki html_temizle() ile temizlenir.
