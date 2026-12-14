<?php
/**
 * Distribb -> Sihirli Akademi blog bağlantı noktası.
 * Distribb yazıları buraya gönderir; yazılar blog-veri klasörüne kaydedilir ve /blog/ altında yayınlanır.
 * Erişim: Authorization: Bearer <anahtar> veya X-API-Key. Anahtarın yalnızca SHA-256 özeti burada tutulur.
 */
declare(strict_types=1);
require __DIR__ . '/blog/_ortak.php';

const ANAHTAR_OZETI = '471160d2cf8c922aba7d0fac592df78da03a7c6d8e092aedb9473f1cf4c6ae87';

header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');

function yanit(int $kod, array $veri): never {
    http_response_code($kod);
    echo json_encode($veri, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

// --- Kimlik doğrulama
$anahtar = '';
$yetki = $_SERVER['HTTP_AUTHORIZATION'] ?? $_SERVER['REDIRECT_HTTP_AUTHORIZATION'] ?? '';
if (stripos($yetki, 'Bearer ') === 0) { $anahtar = trim(substr($yetki, 7)); }
if ($anahtar === '') { $anahtar = $_SERVER['HTTP_X_API_KEY'] ?? $_SERVER['HTTP_X_MAKE_APIKEY'] ?? ''; }
if ($anahtar === '' || !hash_equals(ANAHTAR_OZETI, hash('sha256', $anahtar))) {
    yanit(401, ['success' => false, 'error' => 'unauthorized']);
}

$yontem = $_SERVER['REQUEST_METHOD'] ?? 'GET';
if ($yontem === 'GET') {
    yanit(200, ['success' => true, 'message' => 'Sihirli Akademi blog webhook hazır', 'articles' => count(yazilar())]);
}

$ham = (string)file_get_contents('php://input');
$veri = json_decode($ham, true);
if (!is_array($veri)) { $veri = $_POST; }

// Hata ayıklama için son istekleri sakla (en fazla ~200 KB)
$log = veri_klasoru() . '/_son-istekler.log';
if (is_file($log) && filesize($log) > 200000) { @unlink($log); }
@file_put_contents($log, date('c') . ' ' . $yontem . ' ' . substr($ham, 0, 4000) . "\n\n", FILE_APPEND | LOCK_EX);

// İç içe gelen tüm alanları "son anahtar adı => değer" olarak düzleştir (ilk bulunan kazanır, üst seviye önce)
function duzlestir(array $v, array &$cikti, int $derinlik = 0): void {
    $altlar = [];
    foreach ($v as $k => $deger) {
        if (is_array($deger)) {
            // {"content": {"html": "..."}} gibi yapılar
            if (isset($deger['html']) && is_string($deger['html']) && !isset($cikti[$k . '_html'])) { $cikti[(string)$k . '_html'] = $deger['html']; }
            if (isset($deger['markdown']) && is_string($deger['markdown']) && !isset($cikti[$k . '_markdown'])) { $cikti[(string)$k . '_markdown'] = $deger['markdown']; }
            $altlar[] = $deger;
        } elseif (is_scalar($deger) && !isset($cikti[(string)$k])) {
            $cikti[(string)$k] = $deger;
        }
    }
    if ($derinlik < 4) { foreach ($altlar as $alt) { duzlestir($alt, $cikti, $derinlik + 1); } }
}
$duz = [];
duzlestir($veri, $duz);
$veri = $duz;

function md_html(string $md): string {
    $satirlar = preg_split('/\R{2,}/', trim($md)) ?: [];
    $h = '';
    foreach ($satirlar as $blok) {
        $blok = htmlspecialchars($blok, ENT_QUOTES, 'UTF-8');
        $blok = preg_replace('/\*\*(.+?)\*\*/', '<b>$1</b>', $blok) ?? $blok;
        $blok = preg_replace('/\[(.+?)\]\((https?:\/\/[^\s)]+|\/[^\s)]*)\)/', '<a href="$2">$1</a>', $blok) ?? $blok;
        if (preg_match('/^(#{1,4})\s+(.*)$/s', $blok, $m)) { $n = max(2, strlen($m[1])); $h .= "<h$n>{$m[2]}</h$n>"; }
        elseif (preg_match('/^[-*]\s/m', $blok)) { $h .= '<ul>' . preg_replace('/^[-*]\s+(.*)$/m', '<li>$1</li>', $blok) . '</ul>'; }
        else { $h .= '<p>' . nl2br($blok) . '</p>'; }
    }
    return $h;
}
function al(array $v, array $anahtarlar): string {
    foreach ($anahtarlar as $k) {
        if (isset($v[$k]) && is_scalar($v[$k]) && trim((string)$v[$k]) !== '') { return trim((string)$v[$k]); }
    }
    return '';
}

$baslik   = strip_tags(al($veri, ['title', 'post_title', 'name', 'headline']));
$html     = al($veri, ['content_html', 'html', 'contentHtml', 'body_html', 'article_html', 'post_html', 'content', 'body', 'post_content', 'article_content', 'text']);
if ($html === '') {
    $md = al($veri, ['content_markdown', 'markdown', 'body_markdown', 'contentMarkdown']);
    if ($md !== '') { $html = md_html($md); }
}
$slug     = slug_yap(al($veri, ['slug', 'handle', 'url_slug', 'permalink']) ?: $baslik);
$aciklama = strip_tags(al($veri, ['meta_description', 'metaDescription', 'description', 'excerpt', 'summary', 'seo_description']));
$gorsel   = al($veri, ['feature_image', 'featured_image', 'featureImage', 'image_url', 'imageUrl', 'cover_image', 'image', 'og_image', 'thumbnail']);
$alt      = strip_tags(al($veri, ['alt_text', 'feature_image_alt', 'image_alt', 'altText']));
$durum    = strtolower(al($veri, ['status', 'post_status', 'state']));
$tarih    = al($veri, ['published_at', 'publishedAt', 'publish_date', 'scheduled_date', 'date', 'created_at']);
$kelime   = al($veri, ['keyword', 'main_keyword', 'focus_keyword']);
$eylem    = strtolower(al($veri, ['action', 'event', 'type']));

// Silme
if ($yontem === 'DELETE' || in_array($eylem, ['delete', 'deleted', 'unpublish'], true)) {
    $f = yazi_yolu($slug);
    if (is_file($f)) { @unlink($f); }
    yanit(200, ['success' => true, 'deleted' => $slug]);
}

$taslakMi = in_array($durum, ['draft', 'taslak', 'pending', 'private'], true) || stripos($baslik, 'connection-test') !== false || stripos($slug, 'connection-test') !== false || in_array($eylem, ['test', 'ping'], true);
if ($baslik === '' || $html === '') {
    if ($taslakMi) {
        // Bağlantı testi ya da içeriksiz taslak: yayınlamadan, gelen alan adlarıyla birlikte not et
        if ($baslik !== '' && $slug !== 'connection-test') {
            @file_put_contents(yazi_yolu($slug), json_encode(['slug' => $slug, 'baslik' => $baslik, 'yayinda' => false,
                'eksik_icerik' => true, 'gelen_alanlar' => array_keys($veri), 'guncelleme' => date('c')], JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT), LOCK_EX);
        }
        yanit(200, ['success' => true, 'id' => $slug, 'status' => 'draft', 'message' => 'received']);
    }
    yanit(422, ['success' => false, 'error' => 'title and content are required', 'received_keys' => array_slice(array_keys($veri), 0, 40)]);
}
if (!preg_match('#^https?://#i', $gorsel)) { $gorsel = ''; }

$taslak = $taslakMi;
$onceki = yazi_oku($slug);
$simdi  = date('c');
$yazi = [
    'slug'       => $slug,
    'baslik'     => $baslik,
    'aciklama'   => $aciklama !== '' ? mb_substr($aciklama, 0, 300) : mb_substr(trim(preg_replace('/\s+/', ' ', strip_tags($html)) ?? ''), 0, 160),
    'html'       => html_temizle($html),
    'gorsel'     => $gorsel,
    'gorsel_alt' => $alt,
    'kelime'     => $kelime,
    'yayinda'    => !$taslak,
    'tarih'      => $onceki['tarih'] ?? ($tarih !== '' && strtotime($tarih) ? date('c', strtotime($tarih)) : $simdi),
    'guncelleme' => $simdi,
    'kaynak_id'  => al($veri, ['id', 'article_id', 'external_id']),
];
if (@file_put_contents(yazi_yolu($slug), json_encode($yazi, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT), LOCK_EX) === false) {
    yanit(500, ['success' => false, 'error' => 'could not save']);
}

$url = SITE_URL . '/blog/' . $slug . '/';
yanit(200, [
    'success' => true, 'id' => $slug, 'slug' => $slug,
    'url' => $url, 'link' => $url, 'post_url' => $url,
    'status' => $taslak ? 'draft' : 'published',
]);
