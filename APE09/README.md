# APE 09 — Implementación de algoritmos de exclusión mutua

## Descripción
Simulación de tres mecanismos de coordinación entre procesos independientes utilizando Python y colas de mensajes.

## Requisitos
- Linux (Kubuntu recomendado).
- Python 3.8 o superior.
- Librerías estándar: multiprocessing, queue, time y random. No se necesitan paquetes externos.

## Ejecución
Una vez copiado el proyecto original a esta carpeta, desde la raíz del portafolio:

```bash
cd APE09/lab_mutual_exclusion
python3 algoritmos_exclusion.py
```

En el menú, seleccionar:
1. Servidor centralizado: observar solicitudes, permisos y liberaciones de la sección crítica.
2. Ricart–Agrawala: revisar solicitudes, respuestas y tiempos lógicos.
3. Anillo de token: comprobar la circulación del token y el acceso a la sección crítica.

## Comprobación
Observar que solo un nodo entra a la sección crítica a la vez y comparar los mecanismos de coordinación. El código original ya fue localizado en Kubuntu; pendiente incorporarlo al repositorio y repetir la ejecución.
