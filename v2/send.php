<?php
// Bilan Design — contact form → Telegram group (+ saved for the weekly / monthly reports).
require __DIR__ . '/_lib.php';
header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');
function out($code, $arr) { http_response_code($code); echo json_encode($arr); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(405, ['ok' => false, 'e' => 'method']);

$host = parse_url('http://' . ($_SERVER['HTTP_HOST'] ?? ''), PHP_URL_HOST);
$origin = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
if (!$origin || parse_url($origin, PHP_URL_HOST) !== $host) out(403, ['ok' => false, 'e' => 'origin']);   // browsers always send Origin on fetch POST
if (!bd_token()) out(503, ['ok' => false, 'e' => 'not_configured']);

$raw = file_get_contents('php://input', false, null, 0, 20000);
$in = json_decode($raw, true);
if (!is_array($in)) $in = $_POST;
if (!empty($in['website'])) out(200, ['ok' => true]);           // honeypot: bots fill the hidden field
if (isset($in['t']) && (int) $in['t'] < 2500) out(200, ['ok' => true]);   // time trap: filled faster than a human can

if (bd_limited()) out(429, ['ok' => false, 'e' => 'rate']);

$f = function ($k, $n = 300) use ($in) { return mb_substr(trim((string) ($in[$k] ?? '')), 0, $n); };
$name = $f('name', 120); $contact = $f('contact', 160);
if ($name === '' || $contact === '') out(422, ['ok' => false, 'e' => 'fields']);

$TYPES = ['Landing' => 'Лендінг', 'Store' => 'Інтернет-магазин', 'Signature' => 'Креативний сайт', 'AI' => 'AI-асистент',
          'Automation' => 'Автоматизація бізнесу', 'Audit' => 'Безкоштовний розбір: що автоматизувати'];
$type = $f('type', 40); $typeName = $TYPES[$type] ?? ($type ?: '—');
$BUD = ['0-1k' => 'до $1k', '<1k' => 'до $1k', '1-3k' => '$1–3k', '3k+' => '$3k+']; $budget = $f('budget', 20); $budget = $BUD[$budget] ?? $budget;   // no strip_tags: it ate "<1k"; h() escapes on output
$urgent = (bool) $f('urgent', 5);
$CALL = ['am' => 'дзвінок зранку', 'day' => 'дзвінок удень', 'pm' => 'дзвінок увечері']; $call = $CALL[$f('call', 5)] ?? ''; $tz = $f('tz', 60);
$msg = $f('msg', 2000); $page = $f('page', 300); $lang = $f('lang', 2) ?: 'en';
$test = stripos($name . ' ' . $msg, '[test]') !== false;
// link spam: real enquiries rarely carry more than 2 links
if (preg_match_all('~(https?://|www\.)~i', $name . ' ' . $contact . ' ' . $msg) > 2) out(200, ['ok' => true]);

$path = parse_url($page, PHP_URL_PATH) ?: '/';
$lines = [
  ($test ? '🧪 <b>ТЕСТОВА заявка</b>' : '🟢 <b>Нова заявка</b>') . ' — Bilan Design',
  '',
  '👤 <b>' . h($name) . '</b>',
  '📞 ' . h($contact),
  '🧩 ' . h($typeName),
  '💰 Бюджет: ' . h($budget ?: '—') . ($urgent ? '  ·  🔥 <b>ТЕРМІНОВО</b>' : ''),
];
if ($call) $lines[] = '☎️ Зручно: <b>' . $call . '</b>' . ($tz && !in_array($tz, ['Europe/Kyiv', 'Europe/Kiev'], true) ? ' (час клієнта: ' . h($tz) . ')' : '');
if ($msg !== '') $lines[] = "\n💬 " . h($msg);
$lines[] = '';
$lines[] = '🌐 ' . h($path) . ' · ' . strtoupper(h($lang)) . ' · ' . date('d.m.Y H:i');

$tgOk = bd_send(implode("\n", $lines));

// copy to email (works even if Telegram is down)
$subj = ($test ? '[TEST] ' : '') . 'Нова заявка — ' . $name . ' · ' . $typeName;
$mailOk = bd_mail($subj, html_entity_decode(strip_tags(implode("\n", $lines)), ENT_QUOTES, 'UTF-8'), $contact);

if (!$tgOk && !$mailOk) out(502, ['ok' => false, 'e' => 'send']);

if (!$test) {
  bd_append('leads', ['t' => time(), 'name' => $name, 'contact' => $contact, 'type' => $type, 'budget' => $budget, 'urgent' => $urgent, 'page' => $path, 'lang' => $lang]);
  bd_log('lead', ['p' => $path, 'l' => $lang]);
}
out(200, ['ok' => true]);
