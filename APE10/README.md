# APE 10 — Algoritmo de elección de coordinador (Bully)

## Descripción
Simulación en Java de la elección de un coordinador en un sistema distribuido. Se desactiva el coordinador inicial y los procesos activos intercambian mensajes ELECTION, OK y COORDINATOR hasta elegir el proceso activo de mayor identificador. Se simulan 5, 10 y 15 procesos de forma consecutiva.

## Requisitos
- JDK 17 o superior (incluye java y javac).
- Terminal. El algoritmo no necesita un servidor Spring Boot, Docker ni conexión a la red para ejecutarse.

## Ejecución desde terminal
Desde la raíz del portafolio:

```bash
cd APE10/Practica_Bully
mkdir -p build/manual
javac --release 17 -d build/manual src/main/java/miproyecto/practica_bully/{Proceso,AlgoritmoBully,Main}.java
java -cp build/manual miproyecto.practica_bully.Main
```

Se compilan únicamente las tres clases Java que implementan la simulación. La carpeta build es generada y no se sube al repositorio.

También puede abrirse Practica_Bully como proyecto Gradle en IntelliJ IDEA, configurar el JDK 17 y ejecutar el método main de la clase Main (no PracticaBullyApplication).

## Código fuente
- [Main.java](Practica_Bully/src/main/java/miproyecto/practica_bully/Main.java): ejecuta las tres pruebas, simula la caída del coordinador e inicia la elección desde P2.
- [AlgoritmoBully.java](Practica_Bully/src/main/java/miproyecto/practica_bully/AlgoritmoBully.java): administra los procesos, realiza la elección, cuenta los mensajes y mide el tiempo.
- [Proceso.java](Practica_Bully/src/main/java/miproyecto/practica_bully/Proceso.java): representa el identificador, estado y envío de mensajes de cada proceso.

## Comprobación
En las tres pruebas, P2 detecta la falla del coordinador inicial (el proceso de mayor ID) y comienza la elección.

| Procesos | Coordinador inicial que falla | Nuevo coordinador esperado |
|---|---|---|
| 5 | P5 | P4 |
| 10 | P10 | P9 |
| 15 | P15 | P14 |

La consola muestra el estado de los procesos, mensajes intercambiados, nuevo coordinador, total de mensajes y tiempo de convergencia en milisegundos. El tiempo varía según el equipo y la ejecución. 

### Resultados de la comprobación en Kubuntu
El estudiante compiló y ejecutó las tres pruebas desde el repositorio integrado con los comandos anteriores. Los resultados observados fueron:

| Procesos | Coordinador elegido | Total de mensajes | Tiempo de convergencia |
|---|---|---:|---:|
| 5 | P4 | 12 | 8,102 ms |
| 10 | P9 | 72 | 3,412 ms |
| 15 | P14 | 182 | 4,603 ms |

En las tres configuraciones se eligió correctamente al proceso activo de mayor identificador y el coordinador anterior quedó inactivo. Las mediciones corresponden a una ejecución, no a promedios; los tiempos pueden variar.
