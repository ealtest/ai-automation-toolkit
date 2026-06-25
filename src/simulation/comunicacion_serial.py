import serial
import serial.tools.list_ports
import time
import json
import socket
import threading
import pygame
import sys

# --- CONFIGURACIÓN DE RED ---
UDP_PORT_SIM = 9877          # Escucha local
SIGNALK_IP = "192.168.1.186" # IP Raspberry Pi
SIGNALK_PORT = 9878          # Puerto SignalK configurado como 'NMEA 0183'

# --- INICIALIZACIÓN ---
pygame.init()
pygame.joystick.init()
joy = pygame.joystick.Joystick(0) if pygame.joystick.get_count() > 0 else None
if joy: 
    joy.init()

def calcular_checksum(sentencia):
    """XOR estricto para validar la integridad de las sentencias NMEA"""
    checksum = 0
    for char in sentencia:
        checksum ^= ord(char)
    return f"{checksum:02X}"

def enviar_a_signalk(data):
    """Construcción e inyección de tramas NMEA 0183 canónicas"""
    try:
        rpm = float(data.get('rpm', 0))
        rudder = float(data.get('rudder', 0))
        
        # 1. Sentencia NMEA Estándar para RPM de Motor
        # Formato: $IIRPM,E,1,<rpm>,0.0,A
        cuerpo_rpm = f"IIRPM,E,1,{abs(rpm):.1f},0.0,A"
        msg_rpm = f"${cuerpo_rpm}*{calcular_checksum(cuerpo_rpm)}\r\n"
        
        # 2. Sentencia NMEA Estándar para Ángulo de Timón (Rudder Sensor Angle)
        # Formato: $IIRSA,<angulo>,A,,
        cuerpo_rudder = f"IIRSA,{rudder:.1f},A,,"
        msg_rudder = f"${cuerpo_rudder}*{calcular_checksum(cuerpo_rudder)}\r\n"
        
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        # Transmisión dual independiente
        sock.sendto(msg_rpm.encode('utf-8'), (SIGNALK_IP, SIGNALK_PORT))
        sock.sendto(msg_rudder.encode('utf-8'), (SIGNALK_IP, SIGNALK_PORT))
        sock.close()
    except Exception:
        pass 

def udp_listener():
    sock_in = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock_in.bind(("127.0.0.1", UDP_PORT_SIM))
        print(f"[INFO] Escuchando tráfico local en puerto {UDP_PORT_SIM}...")
        
        while True:
            data, addr = sock_in.recvfrom(1024)
            try:
                json_data = json.loads(data.decode('utf-8'))
                print(".", end="", flush=True) 
                enviar_a_signalk(json_data)
            except json.JSONDecodeError:
                pass 
    except Exception as e:
        print(f"[CRÍTICO] Fallo en socket local: {e}")
        sys.exit(1)

def main():
    print("--- Bridge de Telemetría (NMEA 0183 Estricto) Iniciado ---")
    
    threading.Thread(target=udp_listener, daemon=True).start()

    ser = None
    ports = serial.tools.list_ports.comports()
    for p in ports:
        if p.vid == 4163 and p.pid == 11914:
            ser = serial.Serial(p.device, 115200, timeout=0.1)
            print(f"[INFO] Hardware detectado en {p.device}")
            break

    try:
        while True:
            pygame.event.pump()
            if joy and ser:
                eje = joy.get_axis(1)
                try: 
                    ser.write(f"{eje:.2f}-B".encode())
                except Exception: 
                    pass
            time.sleep(0.05)
    except KeyboardInterrupt:
        if ser: 
            ser.close()
        print("\n[INFO] Ejecución terminada.")

if __name__ == "__main__":
    main()