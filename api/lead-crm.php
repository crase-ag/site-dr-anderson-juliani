<?php
// Repasse do formulário do site e da LP para o CRM do consultório.
// O navegador chama este arquivo (mesmo domínio); ele acrescenta o token e envia
// para https://crm-anderson.crase.cloud/api/webhooks/site. O token nunca vai para a página.
//
// O token fica em crm-config.php, fora da pasta pública (um nível acima de public_html):
//   <?php return ['token' => 'SITE_WEBHOOK_TOKEN do hub-anderson'];

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); echo '{"ok":false}'; exit; }

$cfgArquivo = null;
foreach ([dirname(__DIR__, 2) . '/crm-config.php', __DIR__ . '/crm-config.php'] as $c) {
  if (is_file($c)) { $cfgArquivo = $c; break; }
}
$cfg = $cfgArquivo ? include $cfgArquivo : [];
$token = is_array($cfg) ? ($cfg['token'] ?? '') : '';
$destino = is_array($cfg) && !empty($cfg['url']) ? $cfg['url'] : 'https://crm-anderson.crase.cloud/api/webhooks/site';
if ($token === '') { http_response_code(500); echo '{"ok":false,"erro":"sem configuracao"}'; exit; }

$bruto = file_get_contents('php://input', false, null, 0, 20000);
$d = json_decode($bruto ?: '', true);
if (!is_array($d)) { http_response_code(400); echo '{"ok":false}'; exit; }

// campo isca: robô preenche, gente não vê
if (!empty($d['site'])) { echo '{"ok":true}'; exit; }

$campos = ['idEnvio'=>100,'nome'=>200,'whatsapp'=>40,'interesse'=>100,'mensagem'=>4000,'pagina'=>300,
  'utmSource'=>100,'utmMedium'=>100,'utmCampaign'=>200,'utmContent'=>200,'utmTerm'=>200,'gclid'=>200,'fbclid'=>200];
$corpo = [];
foreach ($campos as $k => $max) {
  if (isset($d[$k]) && is_string($d[$k]) && trim($d[$k]) !== '') $corpo[$k] = mb_substr(trim($d[$k]), 0, $max);
}
if (empty($corpo['nome']) || empty($corpo['whatsapp'])) { http_response_code(400); echo '{"ok":false}'; exit; }

$ctx = stream_context_create(['http' => [
  'method' => 'POST',
  'header' => "Content-Type: application/json\r\nAuthorization: Bearer " . $token . "\r\n",
  'content' => json_encode($corpo, JSON_UNESCAPED_UNICODE),
  'timeout' => 8,
  'ignore_errors' => true,
]]);
$resp = @file_get_contents($destino, false, $ctx);
$status = 0;
foreach (($http_response_header ?? []) as $h) {
  if (preg_match('#^HTTP/\S+\s+(\d{3})#', $h, $m)) $status = (int)$m[1];
}

if ($status >= 200 && $status < 300) { echo '{"ok":true}'; exit; }
error_log('lead-crm: CRM respondeu ' . $status . ' ' . substr((string)$resp, 0, 300));
http_response_code(502);
echo '{"ok":false}';
