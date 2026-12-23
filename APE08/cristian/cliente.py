import socket
import time
import json
from datetime import datetime, timezone

SERVIDOR = "192.168.1.10"
PUERTO = 5001

# Reloj simulado atrasado 5 minutos
desfase = -300

nodo = socket.gethostname().upper()


def reloj_local():
    return time.time() + desfase


def formato_hora(timestamp):
    return datetime.fromtimestamp(
        timestamp, timezone.utc
    ).strftime("%H:%M:%S.%f")


cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
cliente.settimeout(5)

solicitud = {
    "nodo": nodo,
    "mensaje": "Solicitar hora"
}

datos = json.dumps(solicitud).encode()

# Hora local antes de enviar
t1 = reloj_local()

cliente.sendto(datos, (SERVIDOR, PUERTO))

respuesta, direccion = cliente.recvfrom(4096)

# Hora de recepcion
t3 = reloj_local()

respuesta = json.loads(respuesta.decode())

# Hora enviada por el servidor
t2 = respuesta["t2"]

# Calculos del algoritmo
rtt = t3 - t1
delay = rtt / 2
nuevo_tiempo = t2 + delay

# Aplicar correccion al reloj simulado
ajuste = nuevo_tiempo - t3
desfase += ajuste

# Comparacion con referencia del host compartido
hora_referencia = t3 + 300
error = abs(nuevo_tiempo - hora_referencia)

print("=" * 55)
print(f"NODO: {nodo}")
print("=" * 55)

print(f"Hora antes del ajuste: {formato_hora(t3)} UTC")
print(f"Hora del servidor:     {formato_hora(t2)} UTC")
print(f"Hora ajustada:         {formato_hora(nuevo_tiempo)} UTC")

print("-" * 55)

print(f"t1: {t1:.9f}")
print(f"t2: {t2:.9f}")
print(f"t3: {t3:.9f}")

print(f"RTT: {rtt * 1000:.6f} ms")
print(f"Delay: {delay * 1000:.6f} ms")
print(f"Ajuste aplicado: {ajuste:.6f} segundos")
print(f"Error residual estimado: {error * 1000:.6f} ms")

print("=" * 55)

cliente.close()