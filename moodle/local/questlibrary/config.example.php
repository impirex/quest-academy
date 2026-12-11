<?php
if (realpath($_SERVER['SCRIPT_FILENAME'] ?? '') === realpath(__FILE__)) {
    http_response_code(404);
    exit;
}

// Copy to config.php on the server. Do not commit config.php.
return [
    'key' => 'replace-with-a-random-string-of-at-least-32-characters',
    'library_url' => '',
    'allowed_ips' => [],
];
