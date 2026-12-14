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

// İç içe gelen yapıları düzleştir (article / data / post)
foreach (['article', 'data', 'post', 'payload'] as $k) {
    if (isset($veri[$k]) && is_array($veri[$k])) { $veri = array_merge($veri, $veri[$k]); }
}
function al(array $v, array $anahtarlar): string {
    foreach ($anahtarlar as $k) {
        if (isset($v[$k]) && is_scalar($v[$k]) && trim((string)$v[$k]) !== '') { return trim((string)$v[$k]); }
    }
    return '';
}

$baslik   = strip_tags(al($veri, ['title', 'post_title', 'name', 'headline']));
$html     = al($veri, ['content_html', 'html', 'contentHtml', 'body_html', 'content', 'body', 'post_content']);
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

if ($baslik === '' || $html === '') {
    yanit(422, ['success' => false, 'error' => 'title and content are required']);
}
if (!preg_match('#^https?://#i', $gorsel)) { $gorsel = ''; }

$taslak = in_array($durum, ['draft', 'taslak', 'pending', 'private'], true) || $slug === 'connection-test';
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
