<?php
require __DIR__ . '/_ortak.php';
$liste = yazilar();
$kartlar = '';
foreach ($liste as $y) {
    $url = '/blog/' . $y['slug'] . '/';
    $gorsel = $y['gorsel'] ? '<img src="' . e($y['gorsel']) . '" alt="' . e($y['gorsel_alt'] ?: $y['baslik']) . '" loading="lazy">' : '<span class="bk-yer">✦</span>';
    $kartlar .= '<a href="' . $url . '" class="bkart reveal"><div class="bk-img">' . $gorsel . '</div><div class="bk-ic"><time datetime="' . e($y['tarih']) . '">' . tarih_tr($y['tarih']) . '</time><h2>' . e($y['baslik']) . '</h2><p>' . e($y['aciklama']) . '</p><span class="more">Devamını oku →</span></div></a>';
}
if ($kartlar === '') {
    $kartlar = '<div class="bos reveal"><b>✨</b><h2>Yazılarımız çok yakında burada</h2><p>Hızlı okuma, dikkat, Bilsem, matematik ve verimli ders çalışma üzerine velilere yönelik rehber yazılarımız hazırlanıyor.</p></div>';
}
$govde = '<section class="hero phero blog-hero"><canvas id="stars"></canvas><div class="blob b1"></div><div class="blob b3"></div>
<div class="container"><nav class="crumb reveal" aria-label="Sayfa yolu"><a href="/">Ana Sayfa</a><span>/</span><span>Blog</span></nav>
<h1 class="reveal">Blog<br><span class="grad">Velilere rehber yazılar</span></h1>
<p class="lead reveal">Hızlı okuma, dikkat, Bilsem, matematik ve verimli ders çalışma üzerine Sakarya\'daki velilere ve öğrencilere pratik bilgiler.</p></div></section>
<section class="section"><div class="container"><div class="bgrid">' . $kartlar . '</div></div></section>';
sayfa_bas('Blog | Hızlı Okuma, Dikkat, Bilsem ve Matematik Rehberi | Sihirli Akademi Sakarya',
    'Sihirli Akademi Sakarya blogu: hızlı okuma, dikkat eğitimi, Bilsem hazırlık, matematik ve ders çalışma üzerine velilere rehber yazılar.',
    SITE_URL . '/blog/', '', $govde);
