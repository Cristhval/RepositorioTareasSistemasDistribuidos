import socket
import time
import json
from datetime import datetime, timezone

PUERTO = 5001

servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
servidor.bind(("0.0.0.0", PUERTO))

print("PC1 - Servidor de tiempo Cristian")
print(f"Escuchando en el puerto UDP {PUERTO}")
print("-" * 50)

while True:
    datos, direccion = servidor.recvfrom(4096)

    solicitud = json.loads(datos.decode())

    t2 = time.time()

    respuesta = {
        "nodo": solicitud["nodo"],
        "t2": t2
    }

    servidor.sendto(
        json.dumps(respuesta).encode(),
        direccion
    )

    hora = datetime.fromtimestamp(t2, timezone.utc)

    print(f"Solicitud recibida de {solicitud['nodo']}")
    print(f"Direccion: {direccion[0]}")
    print(f"Hora UTC enviada: {hora}")
    print("-" * 50)