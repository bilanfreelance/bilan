<?php
// Bilan Design — our own "page not found" with a real 404 status (see .htaccess)
http_response_code(404);
header('Content-Type: text/html; charset=utf-8');
header('X-Robots-Tag: noindex');
readfile(__DIR__ . '/404.html');
