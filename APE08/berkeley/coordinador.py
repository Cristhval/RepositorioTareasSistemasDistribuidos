import socket
import time
import json

PUERTO = 5002
desfase = 60

clientes = {
    "PC2": "192.168.1.11",
    "PC3": "192.168.1.12",
    "PC4": "192.168.1.13",
    "PC5": "192.168.1.14"
}


def reloj_local():
    return time.time() + desfase


def enviar(canal, mensaje):
    canal.write(
        (json.dumps(mensaje) + "\n").encode()
    )
    canal.flush()


def recibir(canal):
    return json.loads(canal.readline().decode())


diferencias = {"PC1": 0.0}
conexiones = {}

print("PC1 - Coordinador de Berkeley")
print(f"Desfase inicial: {desfase} segundos")
print("=" * 55)

# Consultar los relojes de los clientes
for nodo, ip in clientes.items():

    conexion = socket.create_connection((ip, PUERTO), timeout=10)
    canal = conexion.makefile("rwb")

    conexiones[nodo] = (conexion, canal)

    t1 = reloj_local()

    enviar(canal, {
        "tipo": "consultar_hora"
    })

    respuesta = recibir(canal)

    t3 = reloj_local()

    rtt = t3 - t1
    delay = rtt / 2

    hora_estimada = respuesta["hora"] + delay

    diferencia = hora_estimada - t3

    diferencias[nodo] = diferencia

    print(f"Nodo: {nodo}")
    print(f"RTT: {rtt * 1000:.6f} ms")
    print(f"Diferencia con PC1: {diferencia:.6f} s")
    print("-" * 55)

# Promedio de las diferencias
promedio = sum(diferencias.values()) / len(diferencias)

print(f"Promedio de diferencias: {promedio:.6f} s")

# Ajustar el coordinador
desfase += promedio

print(f"Desfase final de PC1: {desfase:.6f} s")
print("=" * 55)

# Enviar los ajustes individuales
for nodo, (conexion, canal) in conexiones.items():

    ajuste = promedio - diferencias[nodo]

    enviar(canal, {
        "tipo": "ajustar_reloj",
        "ajuste": ajuste
    })

    respuesta = recibir(canal)

    print(f"Nodo: {nodo}")
    print(f"Ajuste enviado: {ajuste:.6f} s")
    print(f"Desfase final: {respuesta['desfase_final']:.6f} s")
    print("-" * 55)

    canal.close()
    conexion.close()

print("Sincronizacion Berkeley completada.")