# APE 03 — Sincronización de procesos

Ejercicios sobre semáforos, exclusión mutua y concurrencia.

| Ejercicio | Ubicación |
|---|---|
| 1. Estacionamiento | [Estacionamiento](Estacionamiento/) |
| 2. Cajero automático | [Repositorio de Josué](https://github.com/Josue082004/Sistemas-Distribuidos/tree/HEAD/APE3) (pendiente de integrar con autorización del compañero) |
| 3. Fábrica | [Producto-Consumidor](Producto-Consumidor/) |
| 4. Puente | [Puente](Puente/) |
| 5. Centro de impresión | Pendiente localizar código original |

## Ejecución
JDK 17 y Maven. Para estacionamiento y puente, entrar a cada carpeta y ejecutar `mvn spring-boot:run`; abrir `src/frontend/index.html` con el navegador siguiendo el README de cada proyecto. Ejecutar por separado para evitar conflictos de puertos.

Para la fábrica, entrar a `Producto-Consumidor/Practica 3` y ejecutar `mvn spring-boot:run`, o revisar su Docker Compose. Consultar la interfaz web del servicio.

[Informe grupal](Informe.pdf) · [Origen](https://github.com/Cristhval/APE3_SistemasDistribuidos)