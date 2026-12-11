<?php
// Shared helpers for the QUEST library bridge. Not a public endpoint.
if (realpath($_SERVER['SCRIPT_FILENAME'] ?? '') === realpath(__FILE__)) {
    http_response_code(404);
    exit;
}

if (!defined('MOODLE_INTERNAL')) {
    require_once __DIR__ . '/../../config.php';
}

/**
 * @return array{key:string,library_url:string,allowed_ips:array<int,string>}
 */
function questlibrary_config(): array {
    static $cfg = null;
    if ($cfg !== null) {
        return $cfg;
    }
    $path = __DIR__ . '/config.php';
    if (!is_readable($path)) {
        questlibrary_fail(404);
    }
    $loaded = require $path;
    if (!is_array($loaded) || empty($loaded['key']) || strlen((string) $loaded['key']) < 32) {
        questlibrary_fail(404);
    }
    $cfg = [
        'key' => (string) $loaded['key'],
        'library_url' => trim((string) ($loaded['library_url'] ?? '')),
        'allowed_ips' => is_array($loaded['allowed_ips'] ?? null) ? $loaded['allowed_ips'] : [],
    ];
    return $cfg;
}

function questlibrary_api_headers(): void {
    header('Content-Type: application/json; charset=utf-8');
    header('X-Content-Type-Options: nosniff');
    header('Cache-Control: no-store');
    header('Referrer-Policy: no-referrer');
}

function questlibrary_fail(int $status): void {
    if (!headers_sent()) {
        http_response_code($status);
        questlibrary_api_headers();
    }
    echo '{"ok":false}';
    exit;
}

function questlibrary_require_https(): void {
    $https = (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off')
        || strtolower((string) ($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '')) === 'https'
        || (string) ($_SERVER['SERVER_PORT'] ?? '') === '443';
    if (!$https) {
        questlibrary_fail(404);
    }
}

function questlibrary_client_ip(): string {
    $remote = (string) ($_SERVER['REMOTE_ADDR'] ?? '');
    $cf = (string) ($_SERVER['HTTP_CF_CONNECTING_IP'] ?? '');
    // Cloudflare overwrites this header. Prefer it only when the socket is not a raw client we already trust.
    $ip = filter_var($cf, FILTER_VALIDATE_IP) ? $cf : $remote;
    return filter_var($ip, FILTER_VALIDATE_IP) ? $ip : '0.0.0.0';
}

function questlibrary_require_ip(array $cfg): void {
    $allowed = array_values(array_filter(array_map('strval', $cfg['allowed_ips'])));
    if ($allowed === []) {
        return;
    }
    if (!in_array(questlibrary_client_ip(), $allowed, true)) {
        questlibrary_fail(404);
    }
}

function questlibrary_require_key(array $cfg): void {
    $given = (string) ($_SERVER['HTTP_X_QUEST_KEY'] ?? '');
    if ($given === '' || !hash_equals($cfg['key'], $given)) {
        questlibrary_fail(403);
    }
}

function questlibrary_rate_limit(string $bucket, int $max, int $window): bool {
    global $CFG;
    $dir = $CFG->dataroot . '/questlibrary/ratelimit';
    if (!is_dir($dir) && !mkdir($dir, 0700, true) && !is_dir($dir)) {
        return false;
    }
    $file = $dir . '/' . hash('sha256', $bucket);
    $fh = fopen($file, 'c+');
    if ($fh === false) {
        return false;
    }
    if (!flock($fh, LOCK_EX)) {
        fclose($fh);
        return false;
    }
    $now = time();
    $raw = stream_get_contents($fh);
    $hits = json_decode($raw === false || $raw === '' ? '[]' : $raw, true);
    if (!is_array($hits)) {
        $hits = [];
    }
    $fresh = [];
    foreach ($hits as $hit) {
        if (is_int($hit) && $hit > $now - $window) {
            $fresh[] = $hit;
        }
    }
    $allowed = count($fresh) < $max;
    if ($allowed) {
        $fresh[] = $now;
    }
    ftruncate($fh, 0);
    rewind($fh);
    fwrite($fh, json_encode($fresh));
    fflush($fh);
    flock($fh, LOCK_UN);
    fclose($fh);
    return $allowed;
}

/**
 * @return array{ok:true,id:int,username:string,email:string,firstname:string,lastname:string,lang:string}|null
 */
function questlibrary_public_user($user): ?array {
    if (!$user || !empty($user->deleted) || !empty($user->suspended) || empty($user->confirmed)) {
        return null;
    }
    if (isguestuser($user) || ($user->auth ?? '') === 'nologin') {
        return null;
    }
    return [
        'ok' => true,
        'id' => (int) $user->id,
        'username' => (string) $user->username,
        'email' => (string) $user->email,
        'firstname' => (string) $user->firstname,
        'lastname' => (string) $user->lastname,
        'lang' => (string) ($user->lang ?? ''),
    ];
}

function questlibrary_send_user($user): void {
    $public = questlibrary_public_user($user);
    if ($public === null) {
        questlibrary_fail(200);
    }
    if (!headers_sent()) {
        http_response_code(200);
        questlibrary_api_headers();
    }
    echo json_encode($public, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

function questlibrary_mint_token(int $uid, string $secret): string {
    $payload = [
        'uid' => $uid,
        'exp' => time() + 120,
        'nonce' => bin2hex(random_bytes(16)),
    ];
    $json = json_encode($payload, JSON_UNESCAPED_SLASHES);
    $body = rtrim(strtr(base64_encode($json), '+/', '-_'), '=');
    $sig = rtrim(strtr(base64_encode(hash_hmac('sha256', $body, $secret, true)), '+/', '-_'), '=');
    return $body . '.' . $sig;
}
