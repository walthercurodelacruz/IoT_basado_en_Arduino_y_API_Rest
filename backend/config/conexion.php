<?php
// config/conexion.php

// Datos de conexión
$host = 'localhost'; 
$db   = 'app_iot';
$user = 'realdeb';
$pass = '12345678';
$charset = 'utf8mb4';

$dsn = "mysql:host=$host;dbname=$db;charset=$charset";
$options = [
    PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    PDO::ATTR_EMULATE_PREPARES   => false,
];

try {
    $pdo = new PDO($dsn, $user, $pass, $options);
    // Retornamos la conexión para que quien incluya este archivo pueda usarla
    return $pdo; 
} catch (\PDOException $e) {
    // Error crítico: Detenemos la ejecución si no hay BD
    http_response_code(500);
    echo json_encode(["error" => "Error de conexión a la Base de Datos: " . $e->getMessage()]);
    exit;
}
?>