<?php
define('NO_MOODLE_COOKIES', true);
define('NO_DEBUG_DISPLAY', true);
require __DIR__ . '/lib.php';

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    questlibrary_fail(405);
}
if ((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 1024) {
    questlibrary_fail(413);
}

questlibrary_require_https();
$cfg = questlibrary_config();
questlibrary_require_ip($cfg);
questlibrary_require_key($cfg);

$id = (int) ($_POST['id'] ?? 0);
if ($id <= 0) {
    questlibrary_fail(200);
}
if (!questlibrary_rate_limit('profile-ip:' . questlibrary_client_ip(), 60, 900)) {
    questlibrary_fail(429);
}

try {
    $user = get_complete_user_data('id', $id);
} catch (Throwable $e) {
    questlibrary_fail(200);
}

questlibrary_send_user($user ?: null);
