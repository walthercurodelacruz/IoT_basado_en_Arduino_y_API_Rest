import time
import requests
import serial
import serial.tools.list_ports
import sys

# --- CONFIGURACIÓN ---
API_URL = "http://192.168.1.106/api/pins"
BAUD_RATE = 9600

# Colores para la consola
class Color:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    CYAN = '\033[96m'
    RESET = '\033[0m'

def buscar_puerto_arduino():
    """
    Escanea todos los puertos disponibles y busca uno que parezca un Arduino.
    Funciona en Windows, Linux y Mac.
    """
    print(f"{Color.CYAN}[SYSTEM] Escaneando puertos seriales...{Color.RESET}")
    
    # Obtener lista de puertos
    puertos = list(serial.tools.list_ports.comports())
    
    # Palabras clave comunes en los drivers de Arduino (Oficiales y Clones)
    identificadores = ["Arduino", "CH340", "USB Serial", "FTDI", "USB-SERIAL"]
    
    # 1. Búsqueda por coincidencia de nombre
    for p in puertos:
        descripcion = f"{p.description} {p.manufacturer}".lower()
        print(f"   > Encontrado: {Color.YELLOW}{p.device}{Color.RESET} - {p.description}")
        
        for ident in identificadores:
            if ident.lower() in descripcion:
                return p.device
    
    # 2. Si no hay coincidencia exacta, pero hay puertos, devuelve el primero (arriesgado pero útil)
    if len(puertos) > 0:
        # Ignorar puertos Bluetooth o internos comunes en Windows (COM1 suele ser nativo)
        candidatos = [p.device for p in puertos if "Bluetooth" not in p.description and p.device != "COM1"]
        if candidatos:
            return candidatos[0]

    return None

def conectar_arduino():
    port = buscar_puerto_arduino()
    
    if port:
        try:
            print(f"{Color.CYAN}[SYSTEM] Intentando conectar a {port}...{Color.RESET}")
            arduino = serial.Serial(port, BAUD_RATE, timeout=1)
            time.sleep(2) # Tiempo para que el Arduino se resetee
            print(f"{Color.GREEN}[SUCCESS] Conexión establecida con Arduino en {port}{Color.RESET}")
            return arduino
        except serial.SerialException as e:
            print(f"{Color.RED}[ERROR] No se pudo abrir el puerto {port}: {e}{Color.RESET}")
            return None
    else:
        print(f"{Color.RED}[ERROR] No se detectó ningún dispositivo Arduino.{Color.RESET}")
        return None

def main():
    print(f"{Color.GREEN}=== INICIANDO CONTROLADOR IOT ==={Color.RESET}")
    
    arduino = None
    estado_local = {} # Memoria caché de estados

    while True:
        # --- BLOQUE DE GESTIÓN DE CONEXIÓN HARDWARE ---
        if arduino is None or not arduino.is_open:
            arduino = conectar_arduino()
            if arduino is None:
                print(f"{Color.YELLOW}[WAIT] Reintentando en 5 segundos...{Color.RESET}")
                time.sleep(5)
                continue # Volver al inicio del while
            
            # Resetear estado local al reconectar para forzar sincronización
            estado_local = {} 

        # --- BLOQUE DE LÓGICA DE NEGOCIO ---
        try:
            # 1. Consultar API
            response = requests.get(API_URL, timeout=3)
            
            if response.status_code == 200:
                pines_remotos = response.json()
                
                for pin_data in pines_remotos:
                    numero_pin = int(pin_data['pin_number'])
                    estado_nuevo = int(pin_data['state'])
                    
                    # Verificar cambio
                    estado_anterior = estado_local.get(numero_pin)
                    
                    if estado_anterior != estado_nuevo:
                        print(f"{Color.CYAN}[UPDATE] Pin {numero_pin} -> {'ON' if estado_nuevo else 'OFF'}{Color.RESET}")
                        
                        # Enviar al Arduino
                        comando = f"{numero_pin}:{estado_nuevo}\n"
                        try:
                            arduino.write(comando.encode())
                            estado_local[numero_pin] = estado_nuevo
                        except serial.SerialException:
                            print(f"{Color.RED}[ERROR] Se perdió la conexión con Arduino.{Color.RESET}")
                            arduino.close()
                            arduino = None
                            break # Romper el for para ir a reconectar
            
            else:
                print(f"[API ERROR] Código {response.status_code}")

        except requests.exceptions.RequestException:
            # Error de red silencioso (para no llenar la consola) o mensaje breve
            # print(f"{Color.YELLOW}[NETWORK] Esperando conexión a API...{Color.RESET}", end='\r')
            pass
        
        except Exception as e:
            print(f"{Color.RED}[CRITICAL] {e}{Color.RESET}")

        time.sleep(1) # Intervalo de consulta

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Color.YELLOW}[SYSTEM] Apagando controlador...{Color.RESET}")
        sys.exit()
