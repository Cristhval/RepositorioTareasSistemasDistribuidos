import csv
import json
import statistics
import subprocess
from pathlib import Path
from decimal import Decimal

import matplotlib.pyplot as plt

RESULTADOS = Path("resultados")
CAPTURAS = Path("capturas")
GRAFICAS = RESULTADOS / "graficas"

GRAFICAS.mkdir(exist_ok=True)

plt.rcParams.update({
    "font.size": 11,
    "figure.dpi": 150
})


def leer_csv(protocolo, escenario):

    archivo = RESULTADOS / (
        f"latencia_{protocolo.lower()}_{escenario}.csv"
    )

    with archivo.open() as f:
        return list(csv.DictReader(f))


def leer_wireshark(escenario):

    archivo = CAPTURAS / f"latencia_{escenario}.pcap"

    comando = [
        "tshark", "-r", "-",
        "-Y",
        "(tcp.port == 5005 && tcp.len > 0) || udp.port == 5005",
        "-T", "fields",
        "-e", "frame.time_epoch",
        "-e", "tcp.stream",
        "-e", "udp.stream",
        "-e", "tcp.payload",
        "-e", "udp.payload"
    ]

    


    with archivo.open("rb") as captura:
        salida = subprocess.check_output(
        comando,
        stdin=captura,
        text=True
    )

    flujos = {}

    for linea in salida.splitlines():

        campos = linea.split("\t")

        if len(campos) != 5:
            continue

        tiempo, tcp, udp, datos_tcp, datos_udp = campos

        protocolo = "TCP" if tcp else "UDP"
        flujo = int(tcp or udp)

        datos = datos_tcp or datos_udp

        try:
            mensaje = json.loads(
                bytes.fromhex(
                    datos.replace(":", "")
                ).decode()
            )
        except (ValueError, UnicodeError):
            continue

        muestra = mensaje["muestra"]

        clave = (protocolo, flujo)

        registro = flujos.setdefault(
            clave, {}
        ).setdefault(muestra, {})

        tipo = (
            "respuesta" if "t2" in mensaje
            else "solicitud"
        )

        registro[tipo] = Decimal(tiempo)

    resultados = {}

    for protocolo in ["TCP", "UDP"]:

        # Seleccionar el ultimo flujo del protocolo
        clave = max(
            k for k in flujos if k[0] == protocolo
        )

        muestras = flujos[clave]

        resultados[protocolo] = {
            n: float(
                (v["respuesta"] - v["solicitud"]) * 1000
            )
            for n, v in muestras.items()
            if "respuesta" in v and "solicitud" in v
        }

        if len(resultados[protocolo]) != 20:
            raise ValueError(
                f"{protocolo}: no se encontraron "
                "las 20 muestras completas"
            )

    return resultados


# Graficas de RTT
for escenario in ["normal", "retraso"]:

    red = leer_wireshark(escenario)

    fig, ejes = plt.subplots(
        2, 1,
        figsize=(10, 7),
        sharex=True
    )

    for eje, protocolo in zip(ejes, ["TCP", "UDP"]):

        datos = leer_csv(protocolo, escenario)

        muestras = [
            int(d["muestra"]) for d in datos
        ]

        rtt = [
            float(d["rtt_ms"]) for d in datos
        ]

        rtt_red = [
            red[protocolo][n] for n in muestras
        ]

        eje.plot(
            muestras, rtt,
            marker="o",
            color="black",
            label="Python"
        )

        eje.plot(
            muestras, rtt_red,
            marker="x",
            linestyle="--",
            color="gray",
            label="Wireshark"
        )

        eje.set_title(f"Protocolo {protocolo}")
        eje.set_ylabel("RTT (ms)")
        eje.grid(alpha=0.3)
        eje.legend()

    ejes[-1].set_xlabel("Numero de muestra")

    fig.suptitle(
        f"Latencia de red: escenario {escenario}"
    )

    fig.tight_layout()

    fig.savefig(
        GRAFICAS / f"rtt_{escenario}.png",
        bbox_inches="tight"
    )

    plt.close(fig)


# Grafica del error de Cristian
fig, ejes = plt.subplots(
    2, 1,
    figsize=(10, 7)
)

for eje, protocolo in zip(ejes, ["TCP", "UDP"]):

    for escenario, estilo in [
        ("normal", "-"),
        ("retraso", "--")
    ]:

        datos = leer_csv(protocolo, escenario)

        muestras = [
            int(d["muestra"]) for d in datos
        ]

        errores = [
            abs(float(d["error_cristian_ms"]))
            for d in datos
        ]

        eje.plot(
            muestras,
            errores,
            linestyle=estilo,
            marker="o",
            label=escenario
        )

    eje.set_title(protocolo)
    eje.set_ylabel("Error absoluto (ms)")
    eje.grid(alpha=0.3)
    eje.legend()

ejes[-1].set_xlabel("Numero de muestra")

fig.suptitle("Impacto de la latencia en Cristian")
fig.tight_layout()

fig.savefig(
    GRAFICAS / "error_cristian.png",
    bbox_inches="tight"
)

plt.close(fig)


# Tabla estadistica
archivo = RESULTADOS / "resumen_latencia.csv"

with archivo.open("w", newline="") as f:

    salida = csv.writer(f)

    salida.writerow([
        "protocolo",
        "escenario",
        "rtt_promedio_ms",
        "rtt_minimo_ms",
        "rtt_maximo_ms",
        "jitter_medio_ms",
        "error_absoluto_promedio_ms"
    ])

    for escenario in ["normal", "retraso"]:
        for protocolo in ["TCP", "UDP"]:

            datos = leer_csv(protocolo, escenario)

            rtt = [
                float(d["rtt_ms"])
                for d in datos
            ]

            errores = [
                abs(float(d["error_cristian_ms"]))
                for d in datos
            ]

            jitter = statistics.mean(
                abs(b - a)
                for a, b in zip(rtt, rtt[1:])
            )

            salida.writerow([
                protocolo,
                escenario,
                round(statistics.mean(rtt), 6),
                round(min(rtt), 6),
                round(max(rtt), 6),
                round(jitter, 6),
                round(statistics.mean(errores), 6)
            ])

print("Graficas generadas correctamente.")
print("Tabla estadistica:", archivo)
print("Carpeta de graficas:", GRAFICAS)