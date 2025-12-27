<?php
// Clase PinModel
class PinModel {
    private $db; // La conexión a la base de datos (PDO)

    public function __construct($dbConnection) {
        $this->db = $dbConnection;
    }

    // 1. Obtiene el estado de todos los pines (Usado por Python)
    public function getAllPinStates() {
        $sql = "SELECT pin_number, state FROM pins ORDER BY pin_number ASC";
        $stmt = $this->db->query($sql);
        return $stmt->fetchAll(PDO::FETCH_ASSOC);
    }

    // 2. Actualiza el estado de un pin específico (Usado por el Móvil)
    public function updatePinState($pinNumber, $newState) {
        // Validar que el estado es '1' o '0' y el pin es 2-13
        if (!in_array($newState, ['1', '0']) || $pinNumber < 2 || $pinNumber > 13) {
            return false; // Error de validación
        }

        $sql = "UPDATE pins SET state = ?, last_updated = NOW() WHERE pin_number = ?";
        $stmt = $this->db->prepare($sql);
        return $stmt->execute([$newState, $pinNumber]);
    }
}