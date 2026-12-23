# APE 11 — Tolerancia a fallas bizantinas (BFT)

Adaptación individual del sistema de reserva de vuelos del ABP de la Unidad 1 para estudiar consenso, votaciones y nodos bizantinos. El módulo principal está en `servicios/consenso-bft` y los experimentos en `experimentos/`.

Para iniciar en Linux con Docker y Compose:

```bash
cp .env.example .env
# Configurar valores locales de PostgreSQL, RabbitMQ y JWT_SECRET en .env
# No publicar el archivo .env
docker compose --profile all up --build
```

Abrir http://localhost:3000; comprobar la pantalla de consenso y comparar escenarios con nodos honestos y bizantinos. El servicio de consenso atiende en el puerto 8087. Revisar `experimentos/simular_bft.py` y sus resultados. Detener con `docker compose down`.

[Repositorio original](https://github.com/Cristhval/APE11-Sistemas-Distribuidos-BFT)

## Documentación original del ABP

# Sistemas Distribuidos - ABP U1
Plataforma de reservas de vuelos basada en microservicios.

## Servicios
- API Gateway: puerto 8080
- WebSocket tiempo real: puerto 8090
- Frontend React: puerto 3000
- Vuelos: puerto 8081
- Reservas: puerto 8082
- Pagos: puerto 8083
- Usuarios: puerto 8084
- Inventario de asientos: puerto 8085
- Notificaciones: puerto 8086

Cada microservicio tiene su propia base de datos PostgreSQL. La comunicacion entre servicios usa RabbitMQ.

## Tecnologias
Java 17, Spring Boot, Spring Cloud Gateway, RabbitMQ, PostgreSQL, Docker, Docker Compose, React.

## Requisitos
- Docker y Docker Compose

## Despliegue local
cp .env.example .env
# Configurar JWT_SECRET en .env
docker-compose --profile all up --build

Para detener y eliminar contenedores:
docker-compose down

## Variables de entorno obligatorias
- JWT_SECRET: clave para firmar tokens de autenticación

## Acceso
- Frontend: http://localhost:3000
- API Gateway: http://localhost:8080
- Consola RabbitMQ: http://localhost:15672
