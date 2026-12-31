<?php
/**
 * Zekâ Adaları - ortak skor tablosu.
 * Yalnızca takma ad, renk, sınıf ve toplam puan tutulur; gerçek ad, e-posta, IP kaydı yoktur.
 * Veri web'den erişilemeyen klasörde (httpdocs'un bir üstü) durur.
 */
declare(strict_types=1);
const SITE = 'sakaryasihirliakademi.com';
const ENCOK = 5000;            // en fazla oyuncu
const TAVAN = 180000;          // ulaşılabilecek en yüksek toplam puanın biraz üstü
const UNUT = 365 * 86400;      // 1 yıl oynamayan silinir
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

function cevap(array $v, int $http = 200): never { http_response_code($http); echo json_encode($v, JSON_UNESCAPED_UNICODE); exit; }
function klasor(): string {
    $k = getenv('ZEKA_VERI') ?: dirname(__DIR__, 3) . '/oyun-verisi';
    if (!is_dir($k) && !@mkdir($k, 0750, true)) cevap(['ok' => false, 'kod' => 'klasor'], 500);
    return $k;
}
/** Aynı IP'den aşırı istek gelmesin. IP yalnızca geçici klasörde özet (hash) olarak, 10 dakika tutulur. */
function sinir(string $tur, int $n, int $sn): void {
    $d = sys_get_temp_dir() . '/zk_' . $tur . '_' . md5(($_SERVER['REMOTE_ADDR'] ?? '0') . date('Ymd'));
    [$t, $c] = array_pad(array_map('intval', explode(',', (string)@file_get_contents($d))), 2, 0);
    if ($t < time() - $sn) { $t = time(); $c = 0; }
    if ($c >= $n) cevap(['ok' => false, 'kod' => 'sinir'], 429);
    @file_put_contents($d, $t . ',' . ($c + 1), LOCK_EX);
}
function ad_uygun(string $a): bool {
    if (mb_strlen($a) < 1 || mb_strlen($a) > 14) return false;
    if (!preg_match('/^[\p{L}\p{N} ._-]+$/u', $a) || preg_match('/\d{6,}/', $a)) return false;
    $s = strtr(mb_strtolower(str_replace(['İ', 'I'], ['i', 'ı'], $a)), ['ı' => 'i', 'ş' => 's', 'ç' => 'c', 'ğ' => 'g', 'ö' => 'o', 'ü' => 'u', '0' => 'o', '1' => 'i', '3' => 'e', '4' => 'a', '5' => 's']);
    $kelime = preg_split('/[ ._-]+/', $s); $bitisik = preg_replace('/[^a-z]/', '', $s);
    foreach (['amk', 'aq', 'mk', 'sik', 'got', 'pic', 'mal', 'salak', 'aptal', 'gerizekali', 'it', 'sex', 'seks', 'porno', 'hitler', 'fuck', 'shit'] as $k) if (in_array($k, $kelime, true)) return false;
    foreach (['orospu', 'siktir', 'sikis', 'sikim', 'yarrak', 'amcik', 'amina', 'pezevenk', 'gavat', 'ibne', 'kahpe', 'gotver', 'serefsiz', 'porno', 'fuck'] as $k) if (str_contains($bitisik, $k)) return false;
    return true;
}
/** Dosyayı kilitleyip okur, $f ile değiştirir, yazar. */
function veri(?callable $f = null): array {
    $h = fopen(klasor() . '/zeka-skor.json', 'c+');
    if (!$h) cevap(['ok' => false, 'kod' => 'dosya'], 500);
    flock($h, $f ? LOCK_EX : LOCK_SH);
    $v = json_decode((string)stream_get_contents($h), true) ?: [];
    if ($f) { $v = $f($v); rewind($h); ftruncate($h, 0); fwrite($h, json_encode($v, JSON_UNESCAPED_UNICODE)); fflush($h); }
    flock($h, LOCK_UN); fclose($h);
    return $v;
}
function tablo(array $v, string $ben): array {
    uasort($v, fn($a, $b) => $b['t'] <=> $a['t'] ?: $a['u'] <=> $b['u']);
    $ids = array_keys($v); $n = count($ids); $s = array_search($ben, $ids, true); $l = [];
    foreach ($ids as $i => $id) if ($i < 10 || ($s !== false && abs($i - $s) <= 2))
        $l[] = ['s' => $i + 1, 'n' => $v[$id]['n'], 'c' => $v[$id]['c'], 'g' => $v[$id]['g'], 't' => $v[$id]['t'], 'b' => $id === $ben];
    return ['ok' => true, 'l' => $l, 'n' => $n, 'sira' => $s === false ? 0 : $s + 1];
}
$y = $_SERVER['REQUEST_METHOD'] ?? '';
if ($y === 'GET') { $i = (string)($_GET['i'] ?? ''); cevap(tablo(veri(), preg_match('/^[a-f0-9]{16}$/', $i) ? 'o' . $i : '')); }
if ($y !== 'POST') cevap(['ok' => false, 'kod' => 'yontem'], 405);
$o = $_SERVER['HTTP_ORIGIN'] ?? ''; $ho = strtolower((string)parse_url($o, PHP_URL_HOST));
if ($o !== '' && $ho !== SITE && !str_ends_with($ho, '.' . SITE) && $ho !== 'localhost') cevap(['ok' => false, 'kod' => 'kaynak'], 403);
$p = json_decode((string)file_get_contents('php://input', false, null, 0, 2000), true);
if (!is_array($p)) cevap(['ok' => false, 'kod' => 'veri'], 422);
$i = (string)($p['i'] ?? ''); $k = (string)($p['k'] ?? '');
if (!preg_match('/^[a-f0-9]{16}$/', $i) || !preg_match('/^[a-f0-9]{32}$/', $k)) cevap(['ok' => false, 'kod' => 'kimlik'], 422);
sinir('y', 400, 600); $i = 'o' . $i; // baştaki harf: tümü rakam olan anahtar sayıya dönüşmesin
$hash = hash('sha256', $k); $sil = !empty($p['sil']);
$n = trim((string)($p['n'] ?? '')); $t = (int)($p['t'] ?? 0); $c = max(0, min(4, (int)($p['c'] ?? 0))); $g = max(1, min(3, (int)($p['g'] ?? 1)));
if (!$sil && !ad_uygun($n)) cevap(['ok' => false, 'kod' => 'ad'], 422);
if ($t < 0 || $t > TAVAN) cevap(['ok' => false, 'kod' => 'puan'], 422);
$v = veri(null); if (!$sil && !isset($v[$i])) sinir('n', 60, 3600);
$v = veri(function (array $v) use ($i, $hash, $sil, $n, $t, $c, $g): array {
    $e = $v[$i] ?? null; $z = time();
    if ($e && !hash_equals($e['h'], $hash)) return $v;
    if ($sil) { unset($v[$i]); return $v; }
    // Puan birden uçamaz: iki kayıt arasında oynanabilecek kadar artabilir
    $ust = $e ? $e['t'] + 3000 + 60 * ($z - $e['u']) : 40000;
    $v[$i] = ['n' => $n, 'c' => $c, 'g' => $g, 't' => max($e['t'] ?? 0, min($t, $ust)), 'h' => $hash, 'u' => $z];
    foreach ($v as $id => $r) if ($r['u'] < $z - UNUT) unset($v[$id]);
    if (count($v) > ENCOK) { uasort($v, fn($a, $b) => $b['t'] <=> $a['t'] ?: $b['u'] <=> $a['u']); $v = array_slice($v, 0, ENCOK, true); }
    return $v;
});
cevap(tablo($v, $i));
