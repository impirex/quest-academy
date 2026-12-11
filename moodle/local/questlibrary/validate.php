<?php
define('NO_MOODLE_COOKIES', true);
define('NO_DEBUG_DISPLAY', true);
require __DIR__ . '/lib.php';

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    questlibrary_fail(405);
}
if ((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 4096) {
    questlibrary_fail(413);
}

questlibrary_require_https();
$cfg = questlibrary_config();
questlibrary_require_ip($cfg);
questlibrary_require_key($cfg);

$username = trim((string) ($_POST['username'] ?? ''));
$password = (string) ($_POST['password'] ?? '');
if ($username === '' || $password === '' || strlen($username) > 100 || strlen($password) > 256) {
    questlibrary_fail(200);
}

$ip = questlibrary_client_ip();
if (!questlibrary_rate_limit('validate-ip:' . $ip, 30, 900)
    || !questlibrary_rate_limit('validate-user:' . strtolower($username), 8, 900)) {
    questlibrary_fail(429);
}

try {
    $reason = null;
    $user = authenticate_user_login($username, $password, false, $reason, false);
} catch (Throwable $e) {
    questlibrary_fail(200);
}

questlibrary_send_user($user);
