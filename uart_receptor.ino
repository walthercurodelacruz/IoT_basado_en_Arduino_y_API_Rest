void setup() {
  Serial.begin(9600);
  
  // Configurar pines 2 al 13 como SALIDA
  for (int i = 2; i <= 13; i++) {
    pinMode(i, OUTPUT);
    digitalWrite(i, LOW); // Iniciar apagados (ajustar si usas relés de lógica inversa)
  }
  
  Serial.println("ARDUINO LISTO. Esperando formato: PIN:ESTADO (ej: 7:1)");
}

void loop() {
  if (Serial.available() > 0) {
    // Leemos el número del pin (ej: lee "7" de "7:1")
    int pin = Serial.parseInt(); 
    
    // Leemos el estado (el siguiente entero después de caracteres no numéricos)
    int estado = Serial.parseInt(); 

    if (Serial.read() == '\n') { // Asegura que terminamos de leer la línea
      // Protección: Solo actuar si es un pin válido
      if (pin >= 2 && pin <= 13) {
        // Lógica de activación (Si tu relé se activa con LOW, invierte HIGH/LOW aquí)
        digitalWrite(pin, estado == 1 ? HIGH : LOW);
        
        // Debug (Opcional)
        // Serial.print("Pin "); Serial.print(pin);
        // Serial.print(" puesto a "); Serial.println(estado);
      }
    }
  }
}