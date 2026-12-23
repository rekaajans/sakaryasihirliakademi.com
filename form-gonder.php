<?php
/**
 * Sihirli Akademi - bilgi formu.
 * Formdan gelen bilgileri info@sakaryasihirliakademi.com adresine e-posta olarak gönderir.
 */
declare(strict_types=1);

const ALICI    = 'info@sakaryasihirliakademi.com';
const GONDEREN = 'info@sakaryasihirliakademi.com';
const SITE     = 'sakaryasihirliakademi.com';
date_default_timezone_set('Europe/Istanbul');

header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');

function cevap(bool $ok, string $kod, int $http = 200): never {
    http_response_code($http);
    echo json_encode(['ok' => $ok, 'kod' => $kod], JSON_UNESCAPED_UNICODE);
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    cevap(false, 'yontem', 405);
}

// Başka sitelerden gönderimi engelle
$origin = $_SERVER['HTTP_ORIGIN'] ?? $_SERVER['HTTP_REFERER'] ?? '';
$host = strtolower((string)(parse_url($origin, PHP_URL_HOST) ?? ''));
if ($origin !== '' && $host !== SITE && !str_ends_with($host, '.' . SITE) && $host !== 'localhost') {
    cevap(false, 'kaynak', 403);
}

// Bot tuzağı: gerçek kullanıcı bu gizli alanı boş bırakır
if (!empty($_POST['web'])) {
    cevap(true, 'tamam');
}

function temiz(string $alan, int $max, bool $tekSatir = true): string {
    $v = trim((string)($_POST[$alan] ?? ''));
    $v = strip_tags($v);
    if ($tekSatir) {
        $v = preg_replace('/[\r\n\t]+/', ' ', $v);
    }
    $v = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $v);
    return mb_substr($v, 0, $max);
}

$ad      = temiz('ad', 80);
$tel     = temiz('tel', 30);
$sinif   = temiz('sinif', 40);
$program = temiz('program', 60);
$mesaj   = temiz('mesaj', 2000, false);
$dil     = ($_POST['dil'] ?? 'tr') === 'en' ? 'en' : 'tr';

if (mb_strlen($ad) < 2) {
    cevap(false, 'ad', 422);
}
$rakam = preg_replace('/\D+/', '', $tel);
if (strlen($rakam) < 10 || strlen($rakam) > 15) {
    cevap(false, 'tel', 422);
}

// Spam süzgeci: şüpheli gönderim sessizce düşer (bot "gönderildi" sanar),
// e-posta gelmez; yalnızca spam kaydına yazılır.
function spam_mi(string $ad, string $tel, string $rakam, string $mesaj): string {
    // 1) Form sitedeki JavaScript ile gönderilmeli ve sayfa en az 3 sn açık kalmış olmalı
    if (!preg_match('/^evet-(\d+)$/', (string)($_POST['insan'] ?? ''), $m)) return 'js-yok';
    if ((int)$m[1] < 3000) return 'cok-hizli';
    // 2) Bağlantı içeren mesaj ya da ad
    if (preg_match('~(https?://|www\.|\.(com|org|net|io|xyz|info|biz|co)(/|\b))~i', $ad . ' ' . $mesaj)) return 'baglanti';
    // 3) Telefon: Türkiye numarası (5xx, 05xx, 905xx, 0xxx sabit hat) ya da + ile uluslararası
    $trCep  = preg_match('/^(90|0)?5\d{9}$/', $rakam);
    $trSabit = preg_match('/^(90|0)?[2-4]\d{9}$/', $rakam);
    $yabanci = str_starts_with(ltrim($tel), '+') && !str_starts_with($rakam, '90');
    if (!$trCep && !$trSabit && !$yabanci) return 'telefon';
    // 4) Tipik İngilizce pazarlama kalıpları
    if (preg_match('/\b(unsubscribe|seo services?|backlinks?|outreach|cold emails?|lead generation|marketing services|guest post|crypto|casino|rank your (site|website)|web ?design services|clients outside)\b/i', $mesaj)) return 'pazarlama';
    return '';
}
$spam = spam_mi($ad, $tel, $rakam, $mesaj);
if ($spam !== '') {
    $kayitKlasor = dirname(__DIR__) . '/form-kayitlari';
    if (@is_dir($kayitKlasor) || @mkdir($kayitKlasor, 0750, true)) {
        @file_put_contents($kayitKlasor . '/spam-' . date('Y-m') . '.txt',
            '==== ' . date('d.m.Y H:i') . " | neden: {$spam} | ip: " . ($_SERVER['REMOTE_ADDR'] ?? '-') . " ====\n{$ad} | {$tel}\n{$mesaj}\n\n",
            FILE_APPEND | LOCK_EX);
    }
    cevap(true, 'tamam');
}

// Basit gönderim sınırı: aynı IP'den 10 dakikada en fazla 5 form
$ip = $_SERVER['REMOTE_ADDR'] ?? '0';
$sinirDosya = sys_get_temp_dir() . '/sa_form_' . md5($ip);
$zamanlar = [];
if (is_readable($sinirDosya)) {
    $zamanlar = array_filter(
        array_map('intval', explode(',', (string)file_get_contents($sinirDosya))),
        fn($t) => $t > time() - 600
    );
}
if (count($zamanlar) >= 5) {
    cevap(false, 'sinir', 429);
}
$zamanlar[] = time();
@file_put_contents($sinirDosya, implode(',', $zamanlar));

// E-posta
$tarih = date('d.m.Y H:i');
$konu  = 'Web sitesi bilgi formu: ' . $ad . ($program !== '' ? ' - ' . $program : '');
$govde = "Sihirli Akademi web sitesinden yeni bir bilgi formu geldi.\n\n"
       . "Veli adı soyadı : {$ad}\n"
       . "Telefon         : {$tel}\n"
       . "Öğrenci sınıfı  : " . ($sinif !== '' ? $sinif : '-') . "\n"
       . "Program         : " . ($program !== '' ? $program : '-') . "\n"
       . "Sayfa dili      : " . ($dil === 'en' ? 'İngilizce' : 'Türkçe') . "\n"
       . "Tarih           : {$tarih}\n\n"
       . "Mesaj:\n" . ($mesaj !== '' ? $mesaj : '-') . "\n\n"
       . "--\nAramak için: tel:{$rakam}\n";

$basliklar = implode("\r\n", [
    'From: Sihirli Akademi Web <' . GONDEREN . '>',
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'X-Mailer: SihirliAkademi-Form',
]);

$gonderildi = mail(
    ALICI,
    '=?UTF-8?B?' . base64_encode($konu) . '?=',
    $govde,
    $basliklar,
    '-f' . GONDEREN
);

// Yedek kayıt: e-posta bir sorun yüzünden ulaşmazsa başvuru kaybolmasın.
// Web'den erişilemeyen bir klasöre (httpdocs'un bir üstü) yazılır.
$kayitKlasor = dirname(__DIR__) . '/form-kayitlari';
if (@is_dir($kayitKlasor) || @mkdir($kayitKlasor, 0750, true)) {
    @file_put_contents(
        $kayitKlasor . '/' . date('Y-m') . '.txt',
        "==== {$tarih} | e-posta: " . ($gonderildi ? 'gönderildi' : 'GÖNDERİLEMEDİ') . " ====\n{$govde}\n",
        FILE_APPEND | LOCK_EX
    );
}

if (!$gonderildi) {
    cevap(false, 'eposta', 500);
}
cevap(true, 'tamam');
