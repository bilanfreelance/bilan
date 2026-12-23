<?php
// Bilan Design — client brief (brief.html) → Telegram group + email, saved in _data/briefs.php.
require __DIR__ . '/_lib.php';
header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');
function out($code, $arr) { http_response_code($code); echo json_encode($arr); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(405, ['ok' => false, 'e' => 'method']);
$origin = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
$host = parse_url('http://' . ($_SERVER['HTTP_HOST'] ?? ''), PHP_URL_HOST);
if (!$origin || parse_url($origin, PHP_URL_HOST) !== $host) out(403, ['ok' => false, 'e' => 'origin']);
if (!bd_token()) out(503, ['ok' => false, 'e' => 'not_configured']);

$in = json_decode(file_get_contents('php://input', false, null, 0, 120000), true);
if (!is_array($in)) out(400, ['ok' => false, 'e' => 'json']);
if (!empty($in['website'])) out(200, ['ok' => true]);           // honeypot
if ((int) ($in['t'] ?? 0) < 2500) out(200, ['ok' => true]);     // faster than a human
if (bd_limited()) out(429, ['ok' => false, 'e' => 'rate']);

$s = fn($v, $n) => is_scalar($v) ? mb_substr(trim((string) $v), 0, $n) : '';
$f = fn($k, $n = 300) => $s($in[$k] ?? '', $n);
$TYPES = ['landing' => ['Лендінг', 'Landing'], 'website' => ['Сайт', 'Signature'], 'store' => ['Інтернет-магазин', 'Store'], 'automation' => ['Автоматизація або бот', 'Automation']];
$name = $f('name', 120); $contact = $f('contact', 160); $type = $TYPES[$f('type', 20)] ?? null;
if ($name === '' || $contact === '' || !$type) out(422, ['ok' => false, 'e' => 'fields']);

$items = [];
foreach (array_slice(is_array($in['items'] ?? null) ? $in['items'] : [], 0, 30) as $r) {
  if (!is_array($r)) continue;
  $q = $s($r['q'] ?? '', 160); $a = $s($r['a'] ?? '', 2000);
  if ($q !== '' && $a !== '') $items[] = ['s' => $s($r['s'] ?? '', 40), 'q' => $q, 'a' => $a];
}
$company = $f('company', 160); $budget = $f('budget', 60); $when = $f('when', 60); $lang = $f('lang', 2) ?: 'en';
$path = parse_url($f('page'), PHP_URL_PATH) ?: '/brief.html';
$test = stripos($name, '[test]') !== false;

$head = [
  ($test ? '🧪 <b>ТЕСТОВИЙ бриф</b>' : '📋 <b>Новий бриф</b>') . ' — ' . h($type[0]),
  '',
  '👤 <b>' . h($name) . '</b>' . ($company !== '' ? ' · ' . h($company) : ''),
  '📞 ' . h($contact),
  '💰 Бюджет: ' . h($budget ?: '—'),
  '⏱ Термін: ' . h($when ?: '—') . ($when === 'Терміново' ? ' 🔥' : ''),
  '✅ Відповідей: ' . count($items) . ' з ' . max(count($items), min(30, (int) ($in['total'] ?? 0))),
];
// blocks → messages: Telegram takes 4096 characters per message, so a long brief comes in several parts
$blocks = [implode("\n", $head)]; $sec = '';
foreach ($items as $r) {
  $t = $r['s'] !== '' && $r['s'] !== $sec ? "— <b>" . h(mb_strtoupper($r['s'])) . "</b> —\n\n" : '';
  $sec = $r['s'];
  $blocks[] = $t . '<b>' . h($r['q']) . "</b>\n" . h($r['a']);
}
$blocks[] = '🌐 ' . h($path) . ' · ' . strtoupper(h($lang)) . ' · ' . date('d.m.Y H:i');
$parts = ['']; 
foreach ($blocks as $b) {
  $i = count($parts) - 1;
  // Telegram counts the text after entities are parsed
  $len = mb_strlen(html_entity_decode(strip_tags($parts[$i] . $b), ENT_QUOTES, 'UTF-8'), 'UTF-8');
  if ($parts[$i] !== '' && $len > 3500) { $parts[] = $b; continue; }
  $parts[$i] .= ($parts[$i] === '' ? '' : "\n\n") . $b;
}
$tgOk = true;
foreach ($parts as $m) $tgOk = bd_send($m) && $tgOk;

$plain = html_entity_decode(strip_tags(implode("\n\n", $blocks)), ENT_QUOTES, 'UTF-8');
$mailOk = bd_mail(($test ? '[TEST] ' : '') . 'Новий бриф — ' . ($company ?: $name) . ' · ' . $type[0], $plain, $contact);
if (!$tgOk && !$mailOk) out(502, ['ok' => false, 'e' => 'send']);

if (!$test) {
  bd_append('briefs', ['t' => time(), 'name' => $name, 'contact' => $contact, 'type' => $type[0], 'company' => $company, 'lang' => $lang, 'items' => $items]);
  bd_append('leads', ['t' => time(), 'name' => $name, 'contact' => $contact, 'type' => $type[1], 'budget' => $budget, 'urgent' => $when === 'Терміново', 'page' => $path, 'lang' => $lang]);
  bd_log('lead', ['p' => $path, 'l' => $lang]);
}
out(200, ['ok' => true]);
