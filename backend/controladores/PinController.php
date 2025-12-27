<?php
class PinController {
    private $model;

    public function __construct(PinModel $pinModel) {
        $this->model = $pinModel;
    }

    // GET /api/pins
    public function index() {
        // Solo lógica de negocio: obtener y devolver datos
        $states = $this->model->getAllPinStates();
        echo json_encode($states);
    }

    // POST /api/pin/{id}
    public function update($pinNumber) {
        $input = file_get_contents('php://input');
        $data = json_decode($input, true);
        $newState = $data['new_state'] ?? null;

        if ($newState === null) {
            http_response_code(400);
            echo json_encode(["error" => "Falta new_state"]);
            return;
        }

        if ($this->model->updatePinState($pinNumber, $newState)) {
            echo json_encode(["success" => true, "message" => "Pin $pinNumber actualizado"]);
        } else {
            http_response_code(500);
            echo json_encode(["error" => "Error al actualizar"]);
        }
    }
}
?>