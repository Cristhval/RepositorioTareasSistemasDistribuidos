# APE 03 — Sincronización de procesos

Ejercicios sobre semáforos, exclusión mutua y concurrencia.

| Ejercicio | Ubicación |
|---|---|
| 1. Estacionamiento | [Estacionamiento](Estacionamiento/) |
| 2. Cajero automático | [Cajero automático — repositorio de Josué](https://github.com/Josue082004/Sistemas-Distribuidos/tree/main/APE3) |
| 3. Fábrica | [Producto-Consumidor](Producto-Consumidor/) |
| 4. Puente | [Puente](Puente/) |
| 5. Centro de impresión | [Centro de impresión — repositorio de Geky36](https://github.com/Geky36/Sistemas-Distribuidos/tree/main/APE3_Ejercicio5/APE3_Ejercicio5) |

## Ejecución
JDK 17 y Maven. Para estacionamiento y puente, entrar a cada carpeta y ejecutar `mvn spring-boot:run`; abrir `src/frontend/index.html` con el navegador siguiendo el README de cada proyecto. Ejecutar por separado para evitar conflictos de puertos.

Para la fábrica, entrar a `Producto-Consumidor/Practica 3` y ejecutar `mvn spring-boot:run`, o revisar su Docker Compose. Consultar la interfaz web del servicio.

El cajero automático y el centro de impresión se mantienen en los repositorios públicos de los compañeros. Se enlazan directamente sus carpetas para conservar la autoría del trabajo grupal.

Para el centro de impresión, descargar la carpeta del enlace, compilar `javac CentroImpresionServer.java` y ejecutar `java CentroImpresionServer`. Abrir http://localhost:8080. Para el cajero, consultar el backend y frontend del repositorio enlazado.

[Informe grupal](Informe.pdf) · [Origen](https://github.com/Cristhval/APE3_SistemasDistribuidos)