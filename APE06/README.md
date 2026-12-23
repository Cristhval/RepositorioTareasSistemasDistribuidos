# APE 06 — Microservicios con RabbitMQ y Spring Boot

Continuación del APE 05. Consume la telemetría y alertas mediante Spring AMQP y ofrece consultas de flota.

## Ejecución
Docker Compose, Python 3, Java 17, Maven. Iniciar Mosquitto y RabbitMQ:

```bash
docker compose up -d
python -m pip install paho-mqtt pika
```

En terminales separadas ejecutar `python mqtt_subscriber.py`, `python mqtt_rabbitmq_bridge.py` y `python sensor_simulador.py`. Desde otra terminal:

```bash
cd fleet-monitor
./mvnw spring-boot:run
```

Consultar el controlador REST en fleet-monitor/src/main/java/com/fleet/monitor/controller/FleetController.java. Verificar mensajes y colas en RabbitMQ. Detener los procesos antes de ejecutar docker compose down.