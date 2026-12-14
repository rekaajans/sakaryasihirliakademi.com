<?php
require __DIR__ . '/_ortak.php';
header('Content-Type: application/xml; charset=utf-8');
echo '<?xml version="1.0" encoding="UTF-8"?>' . "\n" . '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' . "\n";
echo '  <url><loc>' . SITE_URL . '/blog/</loc></url>' . "\n";
foreach (yazilar() as $y) {
    echo '  <url><loc>' . SITE_URL . '/blog/' . $y['slug'] . '/</loc><lastmod>' . substr($y['guncelleme'] ?? $y['tarih'], 0, 10) . '</lastmod></url>' . "\n";
}
echo '</urlset>' . "\n";
