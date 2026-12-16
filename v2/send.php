<?php
// Bilan Design — contact form → Telegram group (+ saved for the weekly / monthly reports).
require __DIR__ . '/_lib.php';
header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');
function out($code, $arr) { http_response_code($code); echo json_encode($arr); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(405, ['ok' => false, 'e' => 'method']);

$host = $_SERVER['HTTP_HOST'] ?? '';
$origin = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
if ($origin && parse_url($origin, PHP_URL_HOST) !== $host) out(403, ['ok' => false, 'e' => 'origin']);
if (!bd_token()) out(503, ['ok' => false, 'e' => 'not_configured']);

$raw = file_get_contents('php://input', false, null, 0, 20000);
$in = json_decode($raw, true);
if (!is_array($in)) $in = $_POST;
if (!empty($in['website'])) out(200, ['ok' => true]);           // honeypot: bots fill the hidden field

// rate limit: 5 requests / 10 min per IP
$ip = $_SERVER['REMOTE_ADDR'] ?? '0';
$rf = sys_get_temp_dir() . '/bd_rl_' . md5($ip);
$hits = array_filter((array) @json_decode(@file_get_contents($rf), true), fn($t) => $t > time() - 600);
if (count($hits) >= 5) out(429, ['ok' => false, 'e' => 'rate']);
$hits[] = time(); @file_put_contents($rf, json_encode(array_values($hits)));

$f = function ($k, $n = 300) use ($in) { return mb_substr(trim(strip_tags((string) ($in[$k] ?? ''))), 0, $n); };
$name = $f('name', 120); $contact = $f('contact', 160);
if ($name === '' || $contact === '') out(422, ['ok' => false, 'e' => 'fields']);

$TYPES = ['Landing' => 'Лендінг', 'Store' => 'Інтернет-магазин', 'Signature' => 'Креативний сайт', 'AI' => 'AI-асистент',
          'Automation' => 'Автоматизація бізнесу', 'Audit' => 'Безкоштовний розбір: що автоматизувати'];
$type = $f('type', 40); $typeName = $TYPES[$type] ?? ($type ?: '—');
$budget = $f('budget', 20); $urgent = (bool) $f('urgent', 5);
$msg = $f('msg', 2000); $page = $f('page', 300); $lang = $f('lang', 2) ?: 'en';
$test = stripos($name . ' ' . $msg, '[test]') !== false;

$path = parse_url($page, PHP_URL_PATH) ?: '/';
$lines = [
  ($test ? '🧪 <b>ТЕСТОВА заявка</b>' : '🟢 <b>Нова заявка</b>') . ' — Bilan Design',
  '',
  '👤 <b>' . h($name) . '</b>',
  '📞 ' . h($contact),
  '🧩 ' . h($typeName),
  '💰 Бюджет: ' . h($budget ?: '—') . ($urgent ? '  ·  🔥 <b>ТЕРМІНОВО</b>' : ''),
];
if ($msg !== '') $lines[] = "\n💬 " . h($msg);
$lines[] = '';
$lines[] = '🌐 ' . h($path) . ' · ' . strtoupper(h($lang)) . ' · ' . date('d.m.Y H:i');

if (!bd_send(implode("\n", $lines))) out(502, ['ok' => false, 'e' => 'telegram']);

if (!$test) {
  bd_append('leads', ['t' => time(), 'name' => $name, 'contact' => $contact, 'type' => $type, 'budget' => $budget, 'urgent' => $urgent, 'page' => $path, 'lang' => $lang]);
  bd_log('lead', ['p' => $path, 'l' => $lang]);
}
out(200, ['ok' => true]);
