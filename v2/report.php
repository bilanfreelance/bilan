<?php
// Bilan Design — weekly (every Monday 09:00 Kyiv) and monthly (first Monday of the month) reports to Telegram.
// Called by the GitHub "reports" cron (header X-Key) and, as a fallback, by t.php on the first Monday visit.
//   POST/GET report.php  + X-Key            → sends whatever is due (week / month), each only once
//   ... + ?do=hello                          → one-time "connected" message + this week so far (used after deploy)
//   ... + ?do=preview&type=week|month        → this week / month so far, marked as a preview
if (!defined('BD_AUTO')) {
  require_once __DIR__ . '/_lib.php';
  header('Content-Type: text/plain; charset=utf-8');
  header('X-Robots-Tag: noindex');
  $k = $_SERVER['HTTP_X_KEY'] ?? '';
  if (!bd_key() || !hash_equals(bd_key(), (string) $k)) { http_response_code(404); exit; }
}

const UA_MON = ['', 'січ', 'лют', 'бер', 'квіт', 'трав', 'черв', 'лип', 'серп', 'вер', 'жовт', 'лист', 'груд'];
const UA_MONTH = ['', 'січень', 'лютий', 'березень', 'квітень', 'травень', 'червень', 'липень', 'серпень', 'вересень', 'жовтень', 'листопад', 'грудень'];

function bd_hits($from, $to) {
  $out = [];
  for ($m = strtotime(date('Y-m-01', $from)); $m < $to; $m = strtotime('+1 month', $m))
    foreach (bd_read('hits-' . date('Y-m', $m)) as $r) if ($r['t'] >= $from && $r['t'] < $to) $out[] = $r;
  return $out;
}
function bd_source($r) {
  $s = $r['s'] ?? ''; $h = $r['r'] ?? '';
  $map = ['google' => 'Google', 'bing' => 'Bing', 'instagram' => 'Instagram', 'facebook' => 'Facebook', 'fb' => 'Facebook', 't.me' => 'Telegram',
          'telegram' => 'Telegram', 'behance' => 'Behance', 'freelancehunt' => 'Freelancehunt', 'chatgpt' => 'ChatGPT', 'openai' => 'ChatGPT',
          'perplexity' => 'Perplexity', 'claude' => 'Claude', 'gemini' => 'Gemini', 'copilot' => 'Copilot', 'linkedin' => 'LinkedIn', 'tiktok' => 'TikTok',
          'youtube' => 'YouTube', 'github' => 'GitHub', 'duckduckgo' => 'DuckDuckGo', 'threads' => 'Threads', 'dribbble' => 'Dribbble', 'whatsapp' => 'WhatsApp'];
  foreach ([$s, $h] as $x) if ($x !== '') { foreach ($map as $k => $v) if (str_contains($x, $k)) return $v; return $x; }
  return 'Прямі заходи';
}
function bd_stats($from, $to) {
  $H = bd_hits($from, $to);
  $pv = array_filter($H, fn($r) => $r['e'] === 'pv');
  $vis = []; $src = []; $pages = []; $dev = ['m' => [], 'd' => []]; $lng = ['uk' => [], 'en' => []]; $clicks = [];
  foreach ($pv as $r) {
    $v = $r['v']; $vis[$v] = 1;
    $p = $r['p'] ?: '/'; $p = preg_replace('~^/uk/~', '/', $p); $p = preg_replace('~(index)?\.html$~', '', $p) ?: '/';
    $pages[$p] = ($pages[$p] ?? 0) + 1;
    $dev[$r['d'] ?? 'd'][$v] = 1; $lng[($r['l'] ?? '') === 'uk' ? 'uk' : 'en'][$v] = 1;
    if (isset($r['r']) || isset($r['s'])) { $s = bd_source($r); $src[$s][$v] = 1; }
  }
  foreach ($H as $r) if (!in_array($r['e'], ['pv', 'lead'], true)) $clicks[$r['e']] = ($clicks[$r['e']] ?? 0) + 1;
  // visitors whose first hit had no external referrer count as direct
  $ext = []; foreach ($src as $s => $vv) $ext += $vv;
  $direct = count(array_diff_key($vis, $ext)); if ($direct) $src['Прямі заходи'] = array_fill(0, $direct, 1);
  $src = array_map('count', $src); arsort($src); arsort($pages);
  $leads = array_values(array_filter(bd_read('leads'), fn($r) => $r['t'] >= $from && $r['t'] < $to));
  return ['pv' => count($pv), 'vis' => count($vis), 'src' => $src, 'pages' => $pages, 'mob' => count($dev['m']), 'desk' => count($dev['d']),
          'uk' => count($lng['uk']), 'en' => count($lng['en']), 'clicks' => $clicks, 'leads' => $leads];
}
function bd_delta($a, $b) {
  if ($b == 0) return $a > 0 ? ' <i>(нове)</i>' : '';
  $d = round(($a - $b) / $b * 100); return ' <i>(' . ($d >= 0 ? '▲ +' : '▼ ') . $d . '%)</i>';
}
function bd_report($type, $from, $to, $pfrom, $pto, $preview = false) {
  $S = bd_stats($from, $to); $P = bd_stats($pfrom, $pto);
  $title = $type === 'week'
    ? '📊 <b>Тижневий звіт</b> · ' . date('j', $from) . ' ' . UA_MON[(int) date('n', $from)] . ' – ' . date('j', $to - 1) . ' ' . UA_MON[(int) date('n', $to - 1)] . ' ' . date('Y', $to - 1)
    : '🗓 <b>Місячний звіт</b> · ' . UA_MONTH[(int) date('n', $from)] . ' ' . date('Y', $from);
  $vs = $type === 'week' ? 'до попереднього тижня' : 'до попереднього місяця';
  $L = [$title . ($preview ? ' <i>(поки що, попередній перегляд)</i>' : ''), 'bilandesign.site', ''];
  $n = count($S['leads']); $conv = $S['vis'] ? round($n / $S['vis'] * 100, 1) : 0;
  $L[] = '📨 <b>Заявки: ' . $n . '</b>' . bd_delta($n, count($P['leads'])) . ($S['vis'] ? ' · конверсія ' . $conv . '%' : '');
  foreach (array_slice($S['leads'], 0, 15) as $r) {
    $TY = ['Landing' => 'лендінг', 'Store' => 'магазин', 'Signature' => 'креативний сайт', 'AI' => 'AI-асистент', 'Automation' => 'автоматизація', 'Audit' => 'розбір автоматизації'];
    $L[] = '   • ' . date('d.m', $r['t']) . ' — ' . h($r['name']) . ' · ' . h($TY[$r['type']] ?? ($r['type'] ?: 'без типу')) . ($r['budget'] ? ' · ' . h($r['budget']) : '') . ($r['urgent'] ? ' 🔥' : '');
  }
  $c = $S['clicks']; $cl = ($c['tg'] ?? 0) + ($c['wa'] ?? 0) + ($c['mail'] ?? 0) + ($c['tel'] ?? 0);
  if ($cl) $L[] = '💬 Кліки «написати»: ' . $cl . ' (Telegram ' . ($c['tg'] ?? 0) . ', WhatsApp ' . ($c['wa'] ?? 0) . ', email ' . ($c['mail'] ?? 0) . ', дзвінок ' . ($c['tel'] ?? 0) . ')';
  $L[] = '';
  $L[] = '👥 <b>Відвідувачі: ' . $S['vis'] . '</b>' . bd_delta($S['vis'], $P['vis']) . ' · перегляди: ' . $S['pv'] . bd_delta($S['pv'], $P['pv']);
  if ($S['vis']) {
    $L[] = '📱 Мобільні ' . round($S['mob'] / max(1, $S['mob'] + $S['desk']) * 100) . '% · 💻 ПК ' . round($S['desk'] / max(1, $S['mob'] + $S['desk']) * 100) . '% · 🇺🇦 UA ' . $S['uk'] . ' · 🌍 EN ' . $S['en'];
    $L[] = ''; $L[] = '🔎 <b>Звідки прийшли</b>';
    foreach (array_slice($S['src'], 0, 7, true) as $s => $v) $L[] = '   • ' . h($s) . ' — ' . $v;
    $L[] = ''; $L[] = '📄 <b>Популярні сторінки</b>';
    foreach (array_slice($S['pages'], 0, 7, true) as $p => $v) $L[] = '   • ' . h($p) . ' — ' . $v;
  } else {
    $L[] = '<i>Поки що відвідувань немає.</i>';
  }
  if ($asks = bd_asks($from, $to)) {
    $L[] = ''; $L[] = '❓ <b>Помічник не знав відповіді: ' . array_sum($asks) . '</b>';
    foreach (array_slice($asks, 0, 12, true) as $q => $n) $L[] = '   • ' . h(mb_strimwidth((string) $q, 0, 120, '…')) . ($n > 1 ? ' ×' . $n : '');
    if (count($asks) > 12) $L[] = '   … і ще ' . (count($asks) - 12);
  }
  $since = bd_state('since');
  if ($since && strtotime($since) > $from) $L[] = "\n<i>Статистика збирається з " . date('d.m.Y', strtotime($since)) . '.</i>';
  $L[] = "\n<i>Зміни у % — " . $vs . '. Детальні записи сесій — у Microsoft Clarity.</i>';
  return implode("\n", $L);
}

function bd_run_due() {
  $lock = fopen(bd_path('lock'), 'c'); if (!$lock || !flock($lock, LOCK_EX | LOCK_NB)) return 'busy';
  $done = [];
  $mon = strtotime('monday this week');                                     // this week's Monday 00:00 (Kyiv)
  if (time() >= $mon + 9 * 3600) {
    $since = strtotime(bd_state('since') ?: date('Y-m-d'));
    $wk = 'sent_w' . date('Y-m-d', $mon);
    if (bd_state($wk) === null) {
      $from = strtotime('-7 days', $mon);
      if ($mon > $since) bd_send(bd_report('week', $from, $mon, strtotime('-7 days', $from), $from));
      bd_state($wk, time()); $done[] = 'week';
    }
    if ((int) date('j', $mon) <= 7) {                                       // first Monday of the month
      $m0 = strtotime(date('Y-m-01', $mon)); $from = strtotime('-1 month', $m0);
      $mk = 'sent_m' . date('Y-m', $from);
      if (bd_state($mk) === null) {
        if ($m0 > $since) bd_send(bd_report('month', $from, $m0, strtotime('-1 month', $from), $from));
        bd_state($mk, time()); $done[] = 'month';
      }
    }
  }
  flock($lock, LOCK_UN); fclose($lock);
  return $done ? implode(',', $done) : 'nothing due';
}

$do = defined('BD_AUTO') ? 'due' : ($_GET['do'] ?? 'due');
if ($do === 'hello') {
  if (bd_state('hello')) { echo 'already'; return; }
  if (!bd_state('since')) bd_state('since', date('Y-m-d'));
  $mon = strtotime('monday this week');
  $ok = bd_send("✅ <b>Сайт bilandesign.site підключено</b>\n\nСюди приходитимуть:\n• заявки з форм сайту — одразу;\n• тижневий звіт — щопонеділка о 9:00;\n• місячний звіт — у перший понеділок місяця о 9:00.\n\nНижче — як виглядатиме звіт (дані за цей тиждень).");
  if ($ok) { bd_send(bd_report('week', $mon, time(), strtotime('-7 days', $mon), $mon, true)); bd_state('hello', time()); }
  echo $ok ? 'sent to ' . bd_state('chat_title') : 'no chat — add the bot to the group and post a message there';
} elseif ($do === 'preview') {
  $t = ($_GET['type'] ?? 'week') === 'month' ? 'month' : 'week';
  $from = $t === 'week' ? strtotime('monday this week') : strtotime(date('Y-m-01'));
  $pf = $t === 'week' ? strtotime('-7 days', $from) : strtotime('-1 month', $from);
  echo bd_send(bd_report($t, $from, time(), $pf, $from, true)) ? 'sent' : 'failed';
} else {
  $r = bd_run_due(); if (!defined('BD_AUTO')) echo $r;
}
