<?php
// index.php

// --- [CONFIGURACIÓN GLOBAL DE CORS] ---
// Permitir acceso desde cualquier origen a toda la API
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');
header('Content-Type: application/json; charset=utf-8');

// Si es una verificación previa (OPTIONS), terminamos aquí
if ($_SERVER['REQUEST_METHOD'] == 'OPTIONS') {
    http_response_code(200);
    exit();
}
// --------------------------------------

// 1. Obtener la conexión
$pdo = require_once 'config/conexion.php';

// 2. Incluir archivos
require_once 'modelos/PinModel.php';
require_once 'controladores/PinController.php';

// 3. Instanciar
$model = new PinModel($pdo);
$controller = new PinController($model);

// 4. Enrutamiento
$requestUri = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);
$requestMethod = $_SERVER['REQUEST_METHOD'];

if ($requestUri == '/api/pins' && $requestMethod == 'GET') {
    $controller->index();
    
} elseif (preg_match('/\/api\/pin\/(\d+)/', $requestUri, $matches) && $requestMethod == 'POST') {
    $controller->update($matches[1]); // Pasamos el ID capturado
    
} else {
    http_response_code(404);
    echo json_encode(["error" => "Endpoint no encontrado"]);
}
?>