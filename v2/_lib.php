<?php
// Bilan Design — shared helpers for send.php / t.php / report.php.
// Secrets: send-config.php is written by the deploy workflow from GitHub secrets (never committed).
// Data: _data/*.php files start with a PHP exit guard, so they can never be read over the web.
if (basename($_SERVER['SCRIPT_FILENAME'] ?? '') === '_lib.php') { http_response_code(404); exit; }

date_default_timezone_set('Europe/Kyiv');
// security headers for every PHP endpoint (the host serves static files itself and ignores .htaccess headers)
if (!headers_sent()) {
  header('X-Content-Type-Options: nosniff');
  header('X-Frame-Options: DENY');
  header('Referrer-Policy: strict-origin-when-cross-origin');
  header('Strict-Transport-Security: max-age=31536000');
  header("Content-Security-Policy: default-src 'none'; frame-ancestors 'none'");
}
const BD_GUARD = "<?php exit; ?>\n";

function bd_cfg() {
  static $c = null;
  if ($c === null) { $c = @include __DIR__ . '/send-config.php'; if (!is_array($c)) $c = []; }
  return $c;
}
function bd_token() { return trim((string) (bd_cfg()['token'] ?? '')); }
function bd_key() { $t = bd_token(); return $t ? substr(hash_hmac('sha256', 'bilan-report', $t), 0, 32) : ''; }

function bd_dir() {
  $d = __DIR__ . '/_data';
  if (!is_dir($d)) {
    @mkdir($d, 0750, true);
    @file_put_contents($d . '/.htaccess', "Require all denied\nDeny from all\n");
    @file_put_contents($d . '/index.php', BD_GUARD);
  }
  return $d;
}
function bd_path($name) { return bd_dir() . '/' . $name . '.php'; }

// append-only JSON lines behind the guard
function bd_append($name, array $row) {
  $p = bd_path($name);
  if (is_file($p) && filesize($p) > 60 * 1024 * 1024) return;   // safety cap per file
  $fh = @fopen($p, 'c+'); if (!$fh) return;
  flock($fh, LOCK_EX);
  fseek($fh, 0, SEEK_END);
  if (ftell($fh) === 0) fwrite($fh, BD_GUARD);
  fwrite($fh, json_encode($row, JSON_UNESCAPED_UNICODE) . "\n");
  fflush($fh); flock($fh, LOCK_UN); fclose($fh);
}
function bd_read($name) {
  $p = bd_path($name); if (!is_file($p)) return [];
  $out = [];
  foreach (file($p, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) as $i => $l) {
    if ($i === 0 && str_starts_with($l, '<?php')) continue;
    $r = json_decode($l, true); if (is_array($r)) $out[] = $r;
  }
  return $out;
}
// small key/value state (chat id, sent reports, first-seen date)
function bd_state($k = null, $v = null) {
  $p = bd_path('state');
  $s = is_file($p) ? (json_decode(substr((string) file_get_contents($p), strlen(BD_GUARD)), true) ?: []) : [];
  if ($k === null) return $s;
  if (func_num_args() === 1) return $s[$k] ?? null;
  $s[$k] = $v; @file_put_contents($p, BD_GUARD . json_encode($s, JSON_UNESCAPED_UNICODE), LOCK_EX);
  return $v;
}

function bd_tg($method, array $params) {
  $t = bd_token(); if (!$t) return null;
  $ch = curl_init('https://api.telegram.org/bot' . $t . '/' . $method);
  curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 12, CURLOPT_POSTFIELDS => $params]);
  $res = curl_exec($ch); curl_close($ch);
  return $res ? json_decode($res, true) : null;
}

// chat id: from config, else cached, else found in the bot's recent updates (the group it was added to)
function bd_chat($refresh = false) {
  $c = trim((string) (bd_cfg()['chat'] ?? ''));
  if ($c !== '' && !$refresh) return $c;
  if (!$refresh && ($s = bd_state('chat'))) return $s;
  $u = bd_tg('getUpdates', ['allowed_updates' => json_encode(['message', 'channel_post', 'my_chat_member', 'chat_member'])]);
  $found = null; $title = '';
  foreach (($u['result'] ?? []) as $up) {
    foreach (['my_chat_member', 'message', 'channel_post', 'chat_member', 'edited_message'] as $k) {
      $ch = $up[$k]['chat'] ?? null;
      if ($ch && in_array($ch['type'] ?? '', ['group', 'supergroup', 'channel'], true)) {
        if ($k === 'my_chat_member' && in_array($up[$k]['new_chat_member']['status'] ?? '', ['left', 'kicked'], true)) continue;
        $found = (string) $ch['id']; $title = $ch['title'] ?? '';
      }
    }
  }
  if ($found) { bd_state('chat', $found); bd_state('chat_title', $title); }
  return $found ?: ($c !== '' ? $c : null);
}

function bd_send($text) {
  $chat = bd_chat(); if (!$chat) return false;
  $p = ['chat_id' => $chat, 'text' => $text, 'parse_mode' => 'HTML', 'disable_web_page_preview' => 'true'];
  $r = bd_tg('sendMessage', $p);
  $mig = $r['parameters']['migrate_to_chat_id'] ?? null;            // group became a supergroup
  if (!($r['ok'] ?? false) && $mig) { bd_state('chat', (string) $mig); $p['chat_id'] = $mig; $r = bd_tg('sendMessage', $p); }
  if (!($r['ok'] ?? false) && !$mig && ($fresh = bd_chat(true)) && $fresh !== $chat) { $p['chat_id'] = $fresh; $r = bd_tg('sendMessage', $p); }
  return (bool) ($r['ok'] ?? false);
}

// form guard: per-IP limit (5 / 10 min) + global flood cap (40 / hour); shared by send.php and brief.php
function bd_limited() {
  foreach ([[sys_get_temp_dir() . '/bd_rl_' . md5($_SERVER['REMOTE_ADDR'] ?? '0'), 600, 5], [sys_get_temp_dir() . '/bd_rl_all', 3600, 40]] as [$file, $sec, $max]) {
    $hits = array_filter((array) @json_decode(@file_get_contents($file), true), fn($t) => $t > time() - $sec);
    if (count($hits) >= $max) return true;
    $hits[] = time(); @file_put_contents($file, json_encode(array_values($hits)));
  }
  return false;
}
function bd_mail($subj, $text, $replyTo = '') {
  $hdr = "From: Bilan Design <no-reply@bilandesign.site>\r\nContent-Type: text/plain; charset=UTF-8\r\nMIME-Version: 1.0";
  if (filter_var($replyTo, FILTER_VALIDATE_EMAIL)) $hdr .= "\r\nReply-To: " . $replyTo;
  return @mail('bilan.webdesign@gmail.com', '=?UTF-8?B?' . base64_encode($subj) . '?=', $text, $hdr, '-fno-reply@bilandesign.site');
}

function bd_is_bot($ua) {
  return $ua === '' || (bool) preg_match('~bot|crawl|spider|slurp|preview|headless|lighthouse|pagespeed|facebookexternalhit|curl|wget|python|java/|go-http|axios|node-fetch|monitor|uptime~i', $ua);
}
function bd_visitor() {
  $ip = $_SERVER['HTTP_CF_CONNECTING_IP'] ?? ($_SERVER['REMOTE_ADDR'] ?? '');
  return substr(hash('sha256', date('Y-m-d') . '|' . $ip . '|' . ($_SERVER['HTTP_USER_AGENT'] ?? '') . '|' . bd_key()), 0, 12);
}
function bd_log($event, array $extra = []) {
  if (!bd_state('since')) bd_state('since', date('Y-m-d'));
  bd_append('hits-' . date('Y-m'), ['t' => time(), 'e' => $event, 'v' => bd_visitor()] + $extra);
}
// removes contacts from a question before it is saved
function bd_mask($s) {
  $s = preg_replace('/[\x00-\x1f]+/u', ' ', $s) ?? '';
  $s = preg_replace('~[^\s@]+@[^\s@]+\.[^\s@]+~u', '[email]', $s);
  $s = preg_replace('~(https?://|www\.)\S+~iu', '[посилання]', $s);
  $s = preg_replace('~@[\w.]{3,}~u', '[контакт]', $s);
  $s = preg_replace('~\+?\d(?:[\s().-]*\d){6,}~u', '[номер]', $s);
  return trim(preg_replace('/\s+/u', ' ', $s));
}
// questions the helper could not answer, the same ones counted together: [question => times]
function bd_asks($from, $to) {
  foreach (glob(bd_dir() . '/asks-*.php') ?: [] as $f)                    // kept for 3 months
    if (basename($f, '.php') < 'asks-' . date('Y-m', strtotime('first day of -3 months'))) @unlink($f);
  $n = []; $txt = [];
  for ($m = strtotime(date('Y-m-01', $from)); $m < $to; $m = strtotime('+1 month', $m))
    foreach (bd_read('asks-' . date('Y-m', $m)) as $r) if ($r['t'] >= $from && $r['t'] < $to) {
      $k = trim(preg_replace('/[^\p{L}\d]+/u', ' ', mb_strtolower($r['q']))); $txt[$k] ??= $r['q']; $n[$k] = ($n[$k] ?? 0) + 1;
    }
  arsort($n); $out = []; foreach ($n as $k => $c) $out[$txt[$k]] = $c;
  return $out;
}
function h($s) { return htmlspecialchars((string) $s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8'); }
