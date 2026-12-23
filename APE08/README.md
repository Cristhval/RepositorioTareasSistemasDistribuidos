# APE 08 — Sincronización de relojes

Implementación de Cristian, Berkeley, Lamport y vectores de tiempo, con mediciones TCP y UDP. Se incluyen tablas de resultados, gráficas y capturas de Wireshark de la práctica.

## Ejecución
Docker y Docker Compose, Linux recomendado. Iniciar cinco nodos:

```bash
docker compose up -d --build
docker compose ps
```

### Cristian
En una terminal ejecutar `docker compose exec pc1 python cristian/servidor.py`. En otra:

```bash
docker compose exec pc2 python cristian/cliente.py
```

### Berkeley
En una terminal ejecutar `docker compose exec pc1 python berkeley/coordinador.py` y arrancar concurrentemente los clientes pc2 a pc5 desde otra:

```bash
for i in 2 3 4 5; do
  docker compose exec -T pc$i python berkeley/cliente.py &
done
wait
```

### Lamport y vectores
Ejecutar cada bloque por separado, cambiando lamport por vectores para la segunda prueba:

```bash
inicio=$(($(date +%s)+10))
for i in 1 2 3 4 5; do
  docker compose exec -T pc$i python lamport/nodo.py "$inicio" &
done
wait
```

### Latencia
Iniciar `docker compose exec pc1 python latencia/servidor.py` y en otra terminal ejecutar `docker compose exec pc3 python latencia/cliente.py TCP` o `UDP`. Resultados históricos: [resultados](resultados/). Capturas: [capturas](capturas/).

Detener los servicios con docker compose down. [Origen](https://github.com/Cristhval/APE08_Sincronizacion)