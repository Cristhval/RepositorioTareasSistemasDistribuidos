import socket
import time
import json
from datetime import datetime, timezone

PUERTO = 5002
nodo = socket.gethostname().upper()

desfases = {
    "PC2": 300,
    "PC3": -300,
    "PC4": 120,
    "PC5": -60
}

desfase = desfases[nodo]


def reloj_local():
    return time.time() + desfase


def formato_hora(timestamp):
    return datetime.fromtimestamp(
        timestamp, timezone.utc
    ).strftime("%H:%M:%S.%f")


def enviar(canal, mensaje):
    canal.write(
        (json.dumps(mensaje) + "\n").encode()
    )
    canal.flush()


def recibir(canal):
    return json.loads(canal.readline().decode())


servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("0.0.0.0", PUERTO))
servidor.listen(1)

print(f"{nodo} - Esperando al coordinador")
print(f"Desfase inicial: {desfase} segundos")

conexion, direccion = servidor.accept()

with conexion:
    canal = conexion.makefile("rwb")

    solicitud = recibir(canal)

    hora_inicial = reloj_local()

    enviar(canal, {
        "nodo": nodo,
        "hora": reloj_local()
    })

    orden = recibir(canal)
    ajuste = orden["ajuste"]

    desfase += ajuste
    hora_final = reloj_local()

    print("=" * 50)
    print(f"Nodo: {nodo}")
    print(f"Hora inicial: {formato_hora(hora_inicial)} UTC")
    print(f"Ajuste recibido: {ajuste:.6f} segundos")
    print(f"Hora final: {formato_hora(hora_final)} UTC")
    print(f"Desfase final: {desfase:.6f} segundos")
    print("=" * 50)

    enviar(canal, {
        "nodo": nodo,
        "hora_final": hora_final,
        "desfase_final": desfase
    })

    canal.close()

servidor.close()