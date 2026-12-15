<?php
/**
 * Sihirli Akademi - Blog ortak fonksiyonları.
 * Yazılar web kökünün dışında (httpdocs'un bir üstünde) "blog-veri" klasöründe JSON olarak saklanır,
 * böylece GitHub'dan gelen güncellemeler yazıları silmez.
 */
declare(strict_types=1);
date_default_timezone_set('Europe/Istanbul');

const SITE_URL = 'https://sakaryasihirliakademi.com';

function veri_klasoru(): string {
    $d = dirname(__DIR__, 2) . '/blog-veri';
    if (!is_dir($d)) { @mkdir($d, 0750, true); }
    return $d;
}

function slug_yap(string $s): string {
    $tr = ['ç'=>'c','Ç'=>'c','ğ'=>'g','Ğ'=>'g','ı'=>'i','I'=>'i','İ'=>'i','ö'=>'o','Ö'=>'o','ş'=>'s','Ş'=>'s','ü'=>'u','Ü'=>'u'];
    $s = strtr($s, $tr);
    $s = str_replace(["'", '’', '‘', '`'], '', $s);
    $s = mb_strtolower($s, 'UTF-8');
    $s = preg_replace('/[^a-z0-9]+/', '-', $s) ?? '';
    return trim(substr($s, 0, 90), '-') ?: 'yazi';
}

function yazi_yolu(string $slug): string { return veri_klasoru() . '/' . $slug . '.json'; }

/** Depodaki (GitHub) yazılar: blog-icerik/<slug>.json. Webhook yazılarıyla aynı biçim. */
function icerik_klasoru(): string {
    return dirname(__DIR__) . '/blog-icerik';
}

function depo_yazisi(string $f): ?array {
    $y = json_decode((string)file_get_contents($f), true);
    if (!is_array($y)) { return null; }
    $y['html'] = html_temizle((string)($y['html'] ?? ''));
    return $y;
}

function yazi_oku(string $slug): ?array {
    if (!preg_match('/^[a-z0-9-]{1,90}$/', $slug)) { return null; }
    $d = icerik_klasoru() . '/' . $slug . '.json';
    if (is_file($d)) {
        $y = depo_yazisi($d);
        return $y ? gorsel_duzenle($y) : null;
    }
    $f = yazi_yolu($slug);
    if (!is_file($f)) { return null; }
    $y = json_decode((string)file_get_contents($f), true);
    return is_array($y) ? gorsel_duzenle($y) : null;
}

/**
 * Görsel kuralı: assets/img/blog/<slug>.jpg varsa kapak odur.
 * Distribb'in yapay zekâ görselleri (insan figürlü olabildiği için) yazı içinde gösterilmez.
 */
function gorsel_duzenle(array $y): array {
    $slug = (string)($y['slug'] ?? '');
    $yerel = dirname(__DIR__) . '/assets/img/blog/' . $slug . '.jpg';
    if ($slug !== '' && is_file($yerel)) {
        $y['gorsel'] = SITE_URL . '/assets/img/blog/' . $slug . '.jpg?v=' . filemtime($yerel);
        $y['gorsel_alt'] = $y['baslik'] ?? '';
    } elseif (str_contains((string)($y['gorsel'] ?? ''), 'rebelgrowth.s3')) {
        $y['gorsel'] = '';
    }
    $y['html'] = preg_replace('#<p>\s*<img[^>]*rebelgrowth\.s3[^>]*>\s*</p>|<img[^>]*rebelgrowth\.s3[^>]*>#i', '', (string)($y['html'] ?? '')) ?? ($y['html'] ?? '');
    return $y;
}

/** Yayındaki yazılar, en yeni önce. */
function yazilar(): array {
    $liste = [];
    $goruldu = [];
    foreach (glob(icerik_klasoru() . '/*.json') ?: [] as $f) {
        $y = depo_yazisi($f);
        if ($y && !empty($y['yayinda'])) { $liste[] = gorsel_duzenle($y); $goruldu[$y['slug'] ?? ''] = 1; }
    }
    foreach (glob(veri_klasoru() . '/*.json') ?: [] as $f) {
        $y = json_decode((string)file_get_contents($f), true);
        if (is_array($y) && !empty($y['yayinda']) && empty($goruldu[$y['slug'] ?? ''])) { $liste[] = gorsel_duzenle($y); }
    }
    usort($liste, fn($a, $b) => strcmp($b['tarih'] ?? '', $a['tarih'] ?? ''));
    return $liste;
}

/** Gelen HTML'den zararlı öğeleri temizler. */
function html_temizle(string $html): string {
    if (!class_exists('DOMDocument')) {
        $html = preg_replace('#<(script|style|iframe|object|embed|form)[^>]*>.*?</\1>#is', '', $html) ?? '';
        $html = preg_replace('/\son\w+\s*=\s*(".*?"|\'.*?\'|[^\s>]+)/i', '', $html) ?? '';
        return preg_replace('/javascript:/i', '', $html) ?? '';
    }
    $dom = new DOMDocument();
    libxml_use_internal_errors(true);
    $dom->loadHTML('<?xml encoding="UTF-8"><div id="kok">' . $html . '</div>', LIBXML_HTML_NOIMPLIED | LIBXML_HTML_NODEFDTD);
    libxml_clear_errors();
    $xp = new DOMXPath($dom);
    foreach (['script', 'style', 'object', 'embed', 'form', 'input', 'button', 'link', 'meta'] as $t) {
        foreach (iterator_to_array($dom->getElementsByTagName($t)) as $n) { $n->parentNode->removeChild($n); }
    }
    foreach (iterator_to_array($dom->getElementsByTagName('iframe')) as $n) {
        $src = (string)$n->getAttribute('src');
        if (!preg_match('#^https://(www\.)?(youtube\.com|youtube-nocookie\.com|player\.vimeo\.com)/#', $src)) { $n->parentNode->removeChild($n); }
    }
    foreach ($xp->query('//@*') as $a) {
        $ad = strtolower($a->nodeName);
        if (str_starts_with($ad, 'on') || (in_array($ad, ['href', 'src'], true) && preg_match('/^\s*(javascript|data):/i', $a->nodeValue))) {
            $a->ownerElement->removeAttribute($a->nodeName);
        }
    }
    foreach ($dom->getElementsByTagName('h1') as $h1) { /* sayfada tek H1 kalsın */ }
    $cikti = '';
    $kok = $dom->getElementById('kok');
    if ($kok) { foreach ($kok->childNodes as $c) { $cikti .= $dom->saveHTML($c); } }
    // İçerikteki H1'leri H2'ye çevir (sayfa başlığı zaten H1)
    return preg_replace(['#<h1(\s|>)#i', '#</h1>#i'], ['<h2$1', '</h2>'], $cikti) ?? $cikti;
}

function e(string $s): string { return htmlspecialchars($s, ENT_QUOTES | ENT_HTML5, 'UTF-8'); }

function tarih_tr(string $iso): string {
    $t = strtotime($iso) ?: time();
    $aylar = ['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'];
    return date('j', $t) . ' ' . $aylar[(int)date('n', $t) - 1] . ' ' . date('Y', $t);
}

/** Şablonu doldurup sayfayı basar. */
function sayfa_bas(string $baslik, string $aciklama, string $kanonik, string $gorsel, string $govde): void {
    $sablon = require __DIR__ . '/_sablon.php';
    header('Content-Type: text/html; charset=utf-8');
    echo strtr($sablon, [
        '__BASLIK__' => e($baslik),
        '__ACIKLAMA__' => e($aciklama),
        '__KANONIK__' => e($kanonik),
        '__GORSEL__' => e($gorsel ?: SITE_URL . '/assets/img/paylasim.jpg'),
        '__GOVDE__' => $govde,
    ]);
}
