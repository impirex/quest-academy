<?php
define('NO_DEBUG_DISPLAY', true);
require __DIR__ . '/lib.php';

$https = (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off')
    || strtolower((string) ($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '')) === 'https'
    || (string) ($_SERVER['SERVER_PORT'] ?? '') === '443';
if (!$https) {
    http_response_code(404);
    exit;
}

require_login(null, false);
if (!isloggedin() || isguestuser()) {
    redirect(get_login_url());
}

global $USER;
if (!empty($USER->deleted) || !empty($USER->suspended) || empty($USER->confirmed)) {
    redirect(get_login_url());
}

$cfg = questlibrary_config();
$base = $cfg['library_url'];
if ($base === '' || strncmp($base, 'https://', 8) !== 0) {
    http_response_code(404);
    exit;
}

$token = questlibrary_mint_token((int) $USER->id, $cfg['key']);
$sep = strpos($base, '?') === false ? '?' : '&';
$target = $base . $sep . 'token=' . rawurlencode($token);

header('Cache-Control: no-store');
header('Referrer-Policy: no-referrer');
header('Location: ' . $target, true, 302);
exit;
