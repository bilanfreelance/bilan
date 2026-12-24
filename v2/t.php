<?php
// Bilan Design — cookie-less page-view / click counter for the Telegram reports.
// Stores no IP and no cookies: only a daily-rotating hash to count unique visitors.
require __DIR__ . '/_lib.php';
header('X-Robots-Tag: noindex');
header('Cache-Control: no-store');
http_response_code(204);
if ($_SERVER['REQUEST_METHOD'] !== 'POST' || !bd_token()) exit;
$ua = $_SERVER['HTTP_USER_AGENT'] ?? '';
if (bd_is_bot($ua)) exit;
$host = $_SERVER['HTTP_HOST'] ?? '';
$origin = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
if ($origin && parse_url($origin, PHP_URL_HOST) !== $host) exit;

// per-visitor cap (no IP stored: only a short-lived hashed counter in tmp)
$rf = sys_get_temp_dir() . '/bd_t_' . md5(($_SERVER['REMOTE_ADDR'] ?? '0') . date('YmdH'));
$n = (int) @file_get_contents($rf); if ($n >= 150) exit; @file_put_contents($rf, $n + 1);
$in = json_decode((string) file_get_contents('php://input', false, null, 0, 2000), true);
if (!is_array($in)) exit;
$e = preg_replace('/[^a-z_]/', '', (string) ($in['e'] ?? 'pv'));
if ($e === 'ask') {                                                       // site helper: a question it could not answer
  $rf = sys_get_temp_dir() . '/bd_q_' . md5(($_SERVER['REMOTE_ADDR'] ?? '0') . date('YmdH'));
  $n = (int) @file_get_contents($rf); if ($n >= 20) exit; @file_put_contents($rf, $n + 1);
  $q = bd_mask(mb_substr((string) ($in['q'] ?? ''), 0, 200));
  if (mb_strlen($q) > 2) bd_append('asks-' . date('Y-m'), ['t' => time(), 'q' => $q]);   // only the text: no visitor hash, no page
  exit;
}
if (!in_array($e, ['pv', 'tg', 'wa', 'mail', 'tel', 'ig', 'be', 'fh', 'cta'], true)) exit;
$clip = fn($k, $n) => mb_substr(preg_replace('/[\x00-\x1f]/', '', (string) ($in[$k] ?? '')), 0, $n);
$row = ['p' => $clip('p', 160), 'l' => $clip('l', 2)];
if ($e === 'pv') {
  $ref = strtolower((string) parse_url($clip('r', 300), PHP_URL_HOST));
  if ($ref && $ref !== $host && $ref !== 'www.' . $host) $row['r'] = preg_replace('/^(www\.|m\.|l\.|lm\.)/', '', $ref);
  if ($s = $clip('s', 40)) $row['s'] = strtolower($s);                 // utm_source
  $row['d'] = ((int) ($in['w'] ?? 0)) && (int) $in['w'] < 820 ? 'm' : 'd';
}
bd_log($e, $row);

// fallback trigger for the Monday reports (the GitHub cron is the main one)
if ((int) date('N') === 1 && (int) date('G') >= 9) {
  $due = 'w' . date('Y-m-d', strtotime('monday this week'));
  if (bd_state('sent_' . $due) === null) {
    @ignore_user_abort(true);
    if (function_exists('fastcgi_finish_request')) fastcgi_finish_request();
    define('BD_AUTO', true);
    require __DIR__ . '/report.php';
  }
}
