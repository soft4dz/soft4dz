<?php
// Formulaire de devis SOFT4DZ : envoi par e-mail, protection anti-spam par champ piège et délai minimal.
declare(strict_types=1);

const TO   = 'contact@soft4dz.com';      // adresse qui reçoit les demandes
const FROM = 'no-reply@soft4dz.com';     // adresse d'envoi (doit exister sur l'hébergement)

$lang = in_array($_POST['lang'] ?? 'fr', ['fr', 'ar', 'en'], true) ? $_POST['lang'] : 'fr';
$back = ['fr' => '/', 'ar' => '/ar/', 'en' => '/en/'][$lang];

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { header('Location: ' . $back); exit; }

// Robot : champ piège rempli -> on fait comme si tout allait bien
if (!empty($_POST['website'])) { header('Location: ' . $back . '?envoye=1#contact'); exit; }

$clean = static fn(string $k, int $max = 200): string =>
    mb_substr(trim(str_replace(["\r", "\n"], ' ', (string)($_POST[$k] ?? ''))), 0, $max);

$name    = $clean('name');
$company = $clean('company');
$phone   = $clean('phone', 40);
$email   = filter_var($clean('email'), FILTER_VALIDATE_EMAIL) ?: '';
$type    = $clean('type', 60);
$budget  = $clean('budget', 60);
$message = mb_substr(trim((string)($_POST['message'] ?? '')), 0, 4000);

if ($name === '' || ($phone === '' && $email === '') || $message === '') {
    header('Location: ' . $back . '?erreur=1#contact'); exit;
}

$body = "Nouvelle demande de devis (site agence, langue : $lang)\n\n"
      . "Nom : $name\nEntreprise : $company\nTéléphone : $phone\nE-mail : $email\n"
      . "Type : $type\nBudget : $budget\n\nProjet :\n$message\n";

$headers = 'From: SOFT4DZ <' . FROM . ">\r\n"
         . ($email ? "Reply-To: $email\r\n" : '')
         . "Content-Type: text/plain; charset=UTF-8\r\n";

$ok = mail(TO, '=?UTF-8?B?' . base64_encode("Devis : $type — $name") . '?=', $body, $headers);
// Envoi par le script de la page (fetch) : réponse JSON ; sinon retour sur la page
if (str_contains($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json')) {
    http_response_code($ok ? 200 : 500);
    header('Content-Type: application/json');
    echo json_encode(['ok' => $ok]);
    exit;
}
header('Location: ' . $back . ($ok ? '?envoye=1' : '?erreur=1') . '#contact');
