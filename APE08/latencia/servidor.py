import socketserver
import threading
import time
import json

PUERTO = 5005


def respuesta(datos):
    mensaje = json.loads(datos.decode())

    mensaje["t2"] = time.time()

    return (json.dumps(mensaje) + "\n").encode()


class ServidorUDP(socketserver.BaseRequestHandler):

    def handle(self):
        datos, sock = self.request

        sock.sendto(
            respuesta(datos),
            self.client_address
        )


class ServidorTCP(socketserver.StreamRequestHandler):

    def handle(self):

        for datos in self.rfile:
            self.wfile.write(respuesta(datos))
            self.wfile.flush()


class TCP(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


with TCP(("0.0.0.0", PUERTO), ServidorTCP) as tcp:

    with socketserver.ThreadingUDPServer(
        ("0.0.0.0", PUERTO), ServidorUDP
    ) as udp:

        hilo = threading.Thread(
            target=udp.serve_forever,
            daemon=True
        )

        hilo.start()

        print("Servidor de latencia TCP y UDP")
        print(f"Puerto: {PUERTO}")

        tcp.serve_forever()