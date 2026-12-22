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

// Optional: a course page can link straight to one library book with launch.php?book=<id>.
// Only a positive whole number is passed on; the library accepts nothing else either.
$book = optional_param('book', 0, PARAM_INT);

$token = questlibrary_mint_token((int) $USER->id, $cfg['key']);
$sep = strpos($base, '?') === false ? '?' : '&';
$target = $base . $sep . 'token=' . rawurlencode($token);
if ($book > 0 && $book <= 2147483647) {
    $target .= '&book=' . $book;
}

header('Cache-Control: no-store');
header('Referrer-Policy: no-referrer');
header('Location: ' . $target, true, 302);
exit;
