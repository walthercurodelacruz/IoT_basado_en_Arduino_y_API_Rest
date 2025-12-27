# Plataforma IoT para Control Remoto de Arduino

![Logo](https://blog.walthercuro.com/wp-content/uploads/2025/12/image-14.png)

## Descripción
Es una plataforma IoT que permite controlar pines digitales de un Arduino de forma remota mediante una arquitectura cliente-servidor. El sistema integra una **API REST**, un **frontend web**, un **bridge en Python** y un **firmware Arduino**, comunicándose a través de HTTP y UART (Serial).

El proyecto está orientado a entornos educativos, laboratorios y pruebas de concepto IoT.

---

## Arquitectura General

→ API REST (PHP + MySQL)  
→ Bridge Python (HTTP → Serial)  
→ Arduino (UART → GPIO)

---

## Componentes del Proyecto

### Frontend
- Interfaz web en HTML, CSS y JavaScript.
- Permite encender/apagar pines digitales.
- Consume la API REST mediante peticiones HTTP.

### Backend (API REST)
- Desarrollado en PHP.
- Implementa un modelo MVC simple.
- Expone endpoints para consultar y modificar el estado de los pines.
- Persistencia de estados en MySQL.

**Endpoints principales:**
- `GET /api/pins` – Obtiene el estado de todos los pines.
- `POST /api/pin/{id}` – Actualiza el estado de un pin.

### Base de Datos
- MySQL
- Tabla `pins` para almacenar:
  - ID del pin
  - Estado (ON / OFF)

### Bridge Python
- Consulta periódicamente la API REST.
- Detecta cambios en el estado de los pines.
- Envía comandos al Arduino vía puerto serial.
- Usa `requests` y `pyserial`.

### Firmware Arduino
- Escucha comandos por UART.
- Activa o desactiva pines digitales según los datos recibidos.
- Formato de comando: `PIN:ESTADO`

---

## Requisitos

- Arduino (UNO, Nano o similar)
- Python 3.x
- PHP 8.x
- MySQL
- Servidor Apache
- Sistema operativo Windows o Linux

---

## Instalación Básica

1. Importar la base de datos MySQL.
2. Configurar credenciales en `backend/config/conexion.php`.
3. Desplegar el backend en Apache.
4. Cargar el firmware Arduino.
5. Instalar dependencias de Python:
   ```bash
   pip install -r librerias.txt
   ```
6. Ejecutar el bridge Python.
7. Abrir el frontend en el navegador.

---

## Consideraciones Técnicas

- Comunicación HTTP para control remoto.
- Comunicación UART para control físico del hardware.
- No incluye autenticación (pensado para entornos controlados).
- Arquitectura modular y extensible.

---

## Licencia
Proyecto de uso educativo y experimental. Libre para modificar y ampliar.

## Autor
Walther Curo De La Cruz
