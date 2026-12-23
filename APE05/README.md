# APE 05 — Mensajería distribuida con RabbitMQ y MQTT

Simulación de sensores de una flota, broker Mosquitto, suscriptor SQLite y puente MQTT–RabbitMQ.

## Ejecución
Requisitos: Docker Compose, Python 3 y entorno virtual. En esta carpeta:

```bash
docker compose up -d
python -m pip install paho-mqtt pika
```

Ajustar BROKER_HOST de sensor_simulador.py a localhost cuando el broker esté en el mismo equipo. Abrir terminales separadas para `python suscriptor_sqlite.py`, `python mqtt_rabbitmq_bridge.py` y `python sensor_simulador.py`.

El archivo mqtt_rabbitmq_bridge.py procede de la versión integrada en APE 06 y sí usa pika. El archivo original puente_mqtt_rabbit.py se conserva; su contenido corresponde a otro simulador y no debe confundirse con el puente funcional.

Consultar las colas desde http://localhost:15672 y los datos de telemetria.db. Detener procesos y ejecutar `docker compose down`.

[Origen](https://github.com/Cristhval/APE3_SistemasDistribuidos/tree/master/proyecto_flota)