<?php
require __DIR__ . '/_ortak.php';
$slug = (string)($_GET['slug'] ?? '');
$y = yazi_oku($slug);
if (!$y || empty($y['yayinda'])) {
    http_response_code(404);
    readfile(dirname(__DIR__) . '/404.html');
    exit;
}
$url = SITE_URL . '/blog/' . $y['slug'] . '/';
$ld = json_encode([
    '@context' => 'https://schema.org', '@type' => 'BlogPosting',
    'headline' => $y['baslik'], 'description' => $y['aciklama'],
    'image' => $y['gorsel'] ?: SITE_URL . '/assets/img/paylasim.jpg',
    'datePublished' => $y['tarih'], 'dateModified' => $y['guncelleme'] ?? $y['tarih'],
    'author' => ['@type' => 'Person', 'name' => 'Tuğçe Kasa', 'url' => SITE_URL . '/hakkimizda/'],
    'publisher' => ['@id' => SITE_URL . '/#kurum'],
    'mainEntityOfPage' => $url, 'inLanguage' => 'tr',
], JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
$gorsel = $y['gorsel'] ? '<img class="yazi-gorsel reveal" src="' . e($y['gorsel']) . '" alt="' . e($y['gorsel_alt'] ?: $y['baslik']) . '">' : '';
$govde = '<script type="application/ld+json">' . $ld . '</script>
<section class="hero phero blog-hero"><canvas id="stars"></canvas><div class="blob b1"></div><div class="blob b3"></div>
<div class="container narrow"><nav class="crumb reveal" aria-label="Sayfa yolu"><a href="/">Ana Sayfa</a><span>/</span><a href="/blog/">Blog</a><span>/</span><span>' . e($y['baslik']) . '</span></nav>
<h1 class="reveal">' . e($y['baslik']) . '</h1>
<p class="yazi-meta reveal"><a href="/hakkimizda/">Tuğçe Kasa</a> · <time datetime="' . e($y['tarih']) . '">' . tarih_tr($y['tarih']) . '</time></p></div></section>
<section class="section"><div class="container narrow">' . $gorsel . '<article class="yazi reveal">' . $y['html'] . '</article>
<div class="yazi-cta reveal"><div><b>Çocuğunuz için en uygun programı birlikte belirleyelim.</b><span>Ön görüşme için bizi arayın ya da formu doldurun.</span></div><a href="tel:+905050147208" class="btn btn-gold">0 505 014 72 08</a><a href="/iletisim/" class="btn btn-ghost">İletişim</a></div>
<p class="yazi-geri"><a href="/blog/">← Tüm yazılar</a></p></div></section>';
sayfa_bas($y['baslik'] . ' | Sihirli Akademi Sakarya', $y['aciklama'], $url, $y['gorsel'] ?? '', $govde);
