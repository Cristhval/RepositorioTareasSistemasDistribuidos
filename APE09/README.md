# APE 09 — Implementación de algoritmos de exclusión mutua

## Descripción
Simulación con tres procesos independientes (nodos 0, 1 y 2) coordinados mediante colas de mensajes. El objetivo es evitar el acceso simultáneo de dos procesos a la sección crítica y comparar distintas formas de coordinación.

## Archivos
- [algoritmos_exclusion.py](lab_mutual_exclusion/algoritmos_exclusion.py): implementación de los tres algoritmos.
- [experimento_inanicion.py](lab_mutual_exclusion/experimento_inanicion.py): variante para analizar el acceso al recurso cuando el nodo 0 solicita continuamente la sección crítica.

## Requisitos
- Linux (Kubuntu recomendado) y Python 3.8 o superior.
- No requiere instalar dependencias externas; utiliza multiprocessing, queue, time y random.

## Ejecución
Desde la raíz del portafolio:

```bash
cd APE09/lab_mutual_exclusion
python3 algoritmos_exclusion.py
```

| Opción | Algoritmo | Qué observar |
|---|---|---|
| 1 | Servidor centralizado | REQUEST, GRANT y RELEASE, con permiso concedido por un coordinador. |
| 2 | Ricart–Agrawala | REQUEST y REPLY, marcas de tiempo lógicas y respuestas diferidas. |
| 3 | Anillo de token | El token circula entre los nodos 0, 1 y 2; solo su poseedor puede entrar en la sección crítica. |

Para el experimento adicional:

```bash
python3 experimento_inanicion.py
```

Seleccionar la opción 3. El nodo 0 solicita siempre la sección crítica y espera menos tiempo fuera de ella. Los demás nodos conservan la oportunidad de recibir el token. El experimento ilustra la equidad de acceso; no demuestra por sí solo todas las propiedades del algoritmo ante fallos.

## Comprobación
Verificar que entre una entrada y una salida de la sección crítica no aparezca la entrada de otro nodo. Ejecutar cada opción por separado. El orden de los eventos puede variar porque los tiempos son aleatorios.

Se realizaron cuatro ejecuciones de comprobación con Python 3.12: las tres opciones del programa original y la opción 3 de la variante. Todas terminaron con código de salida 0 y, en las trazas observadas, hubo como máximo un nodo simultáneo en la sección crítica.
