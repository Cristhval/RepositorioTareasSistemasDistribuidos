import socket
import time
import json
import sys

PUERTO = 5004

nodos = {
    1: "192.168.1.10",
    2: "192.168.1.11",
    3: "192.168.1.12",
    4: "192.168.1.13",
    5: "192.168.1.14"
}

mi_id = int(socket.gethostname().replace("pc", ""))
inicio = float(sys.argv[1])

vector = [0, 0, 0, 0, 0]

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", PUERTO))
sock.settimeout(25)


def evento_local():
    anterior = vector.copy()

    vector[mi_id - 1] += 1

    print(f"[EVENTO LOCAL] PC{mi_id}")
    print(f"Antes:   {anterior}")
    print(f"Despues: {vector}")
    print("-" * 50)


def enviar(destino, texto):

    vector[mi_id - 1] += 1

    mensaje = {
        "origen": mi_id,
        "destino": destino,
        "vector": vector.copy(),
        "texto": texto
    }

    sock.sendto(
        json.dumps(mensaje).encode(),
        (nodos[destino], PUERTO)
    )

    print(f"[ENVIO] PC{mi_id} -> PC{destino}")
    print(f"Mensaje: {texto}")
    print(f"Vector enviado: {vector}")
    print("-" * 50)


def recibir():

    datos, direccion = sock.recvfrom(4096)
    mensaje = json.loads(datos.decode())

    anterior = vector.copy()
    recibido = mensaje["vector"]

    for i in range(5):
        vector[i] = max(vector[i], recibido[i])

    vector[mi_id - 1] += 1

    print(f"[RECEPCION] PC{mensaje['origen']} -> PC{mi_id}")
    print(f"Vector anterior: {anterior}")
    print(f"Vector recibido: {recibido}")
    print(f"Vector actualizado: {vector}")
    print("-" * 50)

    return mensaje


def precede(a, b):

    return (
        all(x <= y for x, y in zip(a, b))
        and any(x < y for x, y in zip(a, b))
    )


def concurrentes(a, b):

    return (
        a != b
        and not precede(a, b)
        and not precede(b, a)
    )


print(f"PC{mi_id} - Vectores de tiempo")
print(f"Vector inicial: {vector}")
print("=" * 50)

time.sleep(max(0, inicio - time.time()))

# PC1 y PC2 realizan envios independientes
if mi_id == 1:

    enviar(3, "Mensaje independiente de PC1")

elif mi_id == 2:

    enviar(3, "Mensaje independiente de PC2")

elif mi_id == 3:

    mensaje1 = recibir()
    mensaje2 = recibir()

    a = mensaje1["vector"]
    b = mensaje2["vector"]

    print("ANALISIS DE CONCURRENCIA")
    print(f"Vector de PC{mensaje1['origen']}: {a}")
    print(f"Vector de PC{mensaje2['origen']}: {b}")

    if concurrentes(a, b):
        print("Resultado: EVENTOS CONCURRENTES")
    else:
        print("Resultado: EVENTOS NO CONCURRENTES")

    print("=" * 50)

    enviar(4, "Propagacion causal desde PC3")

elif mi_id == 4:

    recibir()

    evento_local()

    enviar(5, "Propagacion causal desde PC4")

elif mi_id == 5:

    recibir()

print("=" * 50)
print(f"NODO: PC{mi_id}")
print(f"Vector final: {vector}")
print("=" * 50)

sock.close()