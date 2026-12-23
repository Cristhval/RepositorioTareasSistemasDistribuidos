# APE 04 — Comunicación entre procesos y distribución de tareas

Código de la carpeta Practica4. Utiliza multiprocessing, sockets TCP, workers y clasificación con IA.

## Ejecución orientativa
Python 3 y un entorno virtual. Instalar dependencias con `python -m pip install requests python-dotenv`.

Configurar en un archivo .env local OLLAMA_API_URL, OLLAMA_MODEL y, para Open WebUI, OPEN_WEBUI_API_KEY. No subir credenciales. Ajustar WORKERS de main.py a las IP y puertos reales del laboratorio; para una prueba local pueden usarse dos puertos distintos en 127.0.0.1.

Iniciar los workers en terminales independientes usando `python worker.py 7001` y `python worker.py 7002`. Después ejecutar `python main.py`. El archivo gateway.py conserva una variante del gateway con fallback Round Robin.

[Origen](https://github.com/Cristhval/APE3_SistemasDistribuidos/tree/master/Practica4)