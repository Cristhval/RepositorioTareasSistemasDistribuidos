import socket
import time
import json
import sys
import csv

SERVIDOR = "192.168.1.10"
PUERTO = 5005
MUESTRAS = 20

protocolo = sys.argv[1].upper()

tipo = (
    socket.SOCK_STREAM
    if protocolo == "TCP"
    else socket.SOCK_DGRAM
)

sock = socket.socket(socket.AF_INET, tipo)
sock.settimeout(5)

sock.connect((SERVIDOR, PUERTO))

if protocolo == "TCP":
    sock.setsockopt(
        socket.IPPROTO_TCP,
        socket.TCP_NODELAY,
        1
    )

    canal = sock.makefile("rb")

salida = csv.writer(sys.stdout)

salida.writerow([
    "muestra",
    "protocolo",
    "rtt_ms",
    "delay_ms",
    "error_cristian_ms"
])

for i in range(1, MUESTRAS + 1):

    mensaje = {
        "muestra": i,
        "protocolo": protocolo
    }

    datos = (json.dumps(mensaje) + "\n").encode()

    inicio = time.perf_counter()

    sock.sendall(datos)

    if protocolo == "TCP":
        recibido = canal.readline()
    else:
        recibido = sock.recv(4096)

    fin = time.perf_counter()
    t3 = time.time()

    respuesta = json.loads(recibido.decode())

    rtt = (fin - inicio) * 1000
    delay = rtt / 2

    nuevo_tiempo = respuesta["t2"] + delay / 1000

    error = (nuevo_tiempo - t3) * 1000

    salida.writerow([
        i,
        protocolo,
        round(rtt, 6),
        round(delay, 6),
        round(error, 6)
    ])

    time.sleep(0.15)

if protocolo == "TCP":
    canal.close()

sock.close()