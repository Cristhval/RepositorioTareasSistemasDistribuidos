import socket
import time
import json
import threading
import sys

PUERTO = 5003

nodos = {
    1: "192.168.1.10",
    2: "192.168.1.11",
    3: "192.168.1.12",
    4: "192.168.1.13",
    5: "192.168.1.14"
}

mi_id = int(socket.gethostname().replace("pc", ""))
inicio = float(sys.argv[1])

reloj = 0
recibidos = 0

bloqueo = threading.Lock()

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", PUERTO))
sock.settimeout(1)


def recibir_mensajes():
    global reloj, recibidos

    while recibidos < 3 and time.time() < inicio + 15:

        try:
            datos, direccion = sock.recvfrom(4096)
        except socket.timeout:
            continue

        mensaje = json.loads(datos.decode())

        with bloqueo:
            anterior = reloj
            reloj_recibido = mensaje["reloj"]

            reloj = max(reloj, reloj_recibido) + 1
            recibidos += 1

            print(
                f"[RECEPCION] PC{mensaje['origen']} -> PC{mi_id}"
            )
            print(f"Mensaje: {mensaje['texto']}")
            print(
                f"max({anterior}, {reloj_recibido}) + 1 = {reloj}"
            )
            print("-" * 50)


def enviar_mensaje(destino, numero):
    global reloj

    with bloqueo:
        anterior = reloj
        reloj += 1

        mensaje = {
            "origen": mi_id,
            "destino": destino,
            "reloj": reloj,
            "texto": f"Mensaje {numero} de PC{mi_id}"
        }

        sock.sendto(
            json.dumps(mensaje).encode(),
            (nodos[destino], PUERTO)
        )

        print(f"[ENVIO] PC{mi_id} -> PC{destino}")
        print(f"Mensaje: {mensaje['texto']}")
        print(f"Reloj: {anterior} + 1 = {reloj}")
        print("-" * 50)


print(f"PC{mi_id} - Reloj logico de Lamport")
print(f"Reloj inicial: {reloj}")
print("=" * 50)

hilo = threading.Thread(target=recibir_mensajes)
hilo.start()

# Esperar el inicio comun de la prueba
time.sleep(max(0, inicio - time.time()))

# Separar ligeramente los envios de cada nodo
time.sleep((mi_id - 1) * 0.3)

# Cada nodo envia a tres destinos distintos
for numero in range(1, 4):

    destino = ((mi_id - 1 + numero) % 5) + 1

    enviar_mensaje(destino, numero)

    time.sleep(0.2)

hilo.join()

print("=" * 50)
print(f"NODO: PC{mi_id}")
print("Mensajes enviados: 3")
print(f"Mensajes recibidos: {recibidos}")
print(f"Reloj logico final: {reloj}")
print("=" * 50)

sock.close()