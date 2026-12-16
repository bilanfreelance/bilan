<?php
// Bilan Design — contact form → Telegram. Token/chat come from send-config.php,
// which the deploy workflow writes from GitHub secrets TG_BOT_TOKEN / TG_CHAT_ID (never committed).
header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');
function out($code, $arr) { http_response_code($code); echo json_encode($arr); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(405, ['ok' => false, 'e' => 'method']);

$host = $_SERVER['HTTP_HOST'] ?? '';
$origin = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
if ($origin && parse_url($origin, PHP_URL_HOST) !== $host) out(403, ['ok' => false, 'e' => 'origin']);

$cfg = @include __DIR__ . '/send-config.php';
if (!is_array($cfg) || empty($cfg['token']) || empty($cfg['chat'])) out(503, ['ok' => false, 'e' => 'not_configured']);

$raw = file_get_contents('php://input', false, null, 0, 20000);
$in = json_decode($raw, true);
if (!is_array($in)) $in = $_POST;
if (!empty($in['website'])) out(200, ['ok' => true]);           // honeypot: bots fill hidden field

// simple rate limit: 5 requests / 10 min per IP
$ip = $_SERVER['REMOTE_ADDR'] ?? '0';
$rf = sys_get_temp_dir() . '/bd_rl_' . md5($ip);
$hits = array_filter((array) @json_decode(@file_get_contents($rf), true), fn($t) => $t > time() - 600);
if (count($hits) >= 5) out(429, ['ok' => false, 'e' => 'rate']);
$hits[] = time(); @file_put_contents($rf, json_encode(array_values($hits)));

$f = function ($k, $n = 300) use ($in) { return mb_substr(trim(strip_tags((string) ($in[$k] ?? ''))), 0, $n); };
$name = $f('name', 120); $contact = $f('contact', 160);
if ($name === '' || $contact === '') out(422, ['ok' => false, 'e' => 'fields']);

$lines = [
  '🟢 Нова заявка — Bilan Design',
  'Імʼя: ' . $name,
  'Контакт: ' . $contact,
  'Тип: ' . ($f('type', 40) ?: '—'),
  'Бюджет: ' . ($f('budget', 20) ?: '—') . ($f('urgent', 5) ? ' · ТЕРМІНОВО' : ''),
];
if ($m = $f('msg', 2000)) $lines[] = "Про проєкт: " . $m;
$lines[] = 'Сторінка: ' . $f('page', 300) . ' (' . ($f('lang', 2) ?: 'en') . ')';

$ch = curl_init('https://api.telegram.org/bot' . $cfg['token'] . '/sendMessage');
curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 10,
  CURLOPT_POSTFIELDS => ['chat_id' => $cfg['chat'], 'text' => implode("\n", $lines), 'disable_web_page_preview' => 'true']]);
$res = curl_exec($ch); $code = curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
if ($code !== 200) out(502, ['ok' => false, 'e' => 'telegram']);
out(200, ['ok' => true]);
