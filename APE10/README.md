# APE 10 — Algoritmo de elección de coordinador (Bully)

## Descripción
Simulación en Java de la elección de un coordinador en un sistema distribuido. Se desactiva el coordinador inicial y los procesos activos intercambian mensajes ELECTION, OK y COORDINATOR hasta elegir el proceso activo de mayor identificador.

## Requisitos
- JDK y terminal.
- Proyecto original Practica_Bully.

## Ejecución
Una vez incorporado el proyecto, desde la raíz del portafolio:

```bash
cd APE10/Practica_Bully
java -version
javac -version
```

Localizar la clase que contiene el método main y compilar según la estructura real de los archivos Java. Los comandos exactos se completarán al revisar el código original.

## Comprobación
- Simular caída del coordinador de mayor ID.
- Iniciar la elección desde P2.
- Registrar los mensajes intercambiados y el tiempo de convergencia.
- Comparar las configuraciones de 5, 10 y 15 procesos. Según el informe original, los nuevos coordinadores fueron P4, P9 y P14, respectivamente.

El proyecto ya fue localizado en Kubuntu; pendiente subir el código original y verificar su ejecución.
