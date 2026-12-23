import time
import random
from multiprocessing import Process, Queue
from queue import Empty


def log(texto):
    print(f"[{time.strftime('%H:%M:%S')}] {texto}", flush=True)


def execute_critical_section(node_id, algo_name):
    log(f"[{algo_name}] NODO {node_id} ENTRANDO a la Sección Crítica")
    time.sleep(random.uniform(0.5, 1.5))
    log(f"[{algo_name}] NODO {node_id} SALIENDO de la Sección Crítica")


# 1. SERVIDOR CENTRALIZADO

def centralized_server(request_q, grant_queues, release_q, num_nodes):
    for _ in range(num_nodes * 2):
        node = request_q.get()
        log(f"[Centralizado] Servidor: Otorgando GRANT al Nodo {node}")
        grant_queues[node].put('GRANT')
        released = release_q.get()
        log(f"[Centralizado] Servidor: Nodo {released} liberó la SC (RELEASE)")


def centralized_node(node_id, request_q, grant_q, release_q):
    for _ in range(2):
        time.sleep(random.uniform(1, 4))
        log(f"[Centralizado] Nodo {node_id} solicitando SC (REQUEST)")
        request_q.put(node_id)
        if grant_q.get() == 'GRANT':
            execute_critical_section(node_id, 'Centralizado')
            release_q.put(node_id)


def run_centralized():
    num_nodes = 3
    request_q, release_q = Queue(), Queue()
    grants = [Queue() for _ in range(num_nodes)]
    server = Process(target=centralized_server,
                     args=(request_q, grants, release_q, num_nodes))
    nodes = [Process(target=centralized_node,
                     args=(i, request_q, grants[i], release_q))
             for i in range(num_nodes)]
    server.start()
    for n in nodes: n.start()
    for n in nodes: n.join()
    server.join()


# 2. RICART Y AGRAWALA

def ricart_agrawala_node(node_id, queues, num_nodes):
    clock = 0
    state = 'RELEASED'
    my_req_time = 0
    replies = set()
    deferred = set()
    completed = 0
    finished = set()
    deadline = time.monotonic() + random.uniform(1, 4)

    def send_reply(dest):
        nonlocal clock
        clock += 1
        queues[dest].put(('REPLY', node_id, clock))
        log(f"[R&A] Nodo {node_id} envía REPLY a Nodo {dest}")

    while len(finished) < num_nodes:
        now = time.monotonic()
        if state == 'RELEASED' and completed < 2 and now >= deadline:
            state = 'WANTED'
            clock += 1
            my_req_time = clock
            replies.clear()
            log(f"[R&A] Nodo {node_id} solicita SC (Tiempo lógico: {clock})")
            for i in range(num_nodes):
                if i != node_id:
                    queues[i].put(('REQUEST', node_id, my_req_time))
                    log(f"[R&A] Nodo {node_id} envía REQUEST a Nodo {i}")

        if state == 'WANTED' and len(replies) == num_nodes - 1:
            state = 'HELD'
            log(f"[R&A] NODO {node_id} ENTRANDO a la Sección Crítica")
            deadline = time.monotonic() + random.uniform(0.5, 1.5)

        if state == 'HELD' and time.monotonic() >= deadline:
            log(f"[R&A] NODO {node_id} SALIENDO de la Sección Crítica")
            state = 'RELEASED'
            for dest in sorted(deferred):
                send_reply(dest)
            deferred.clear()
            completed += 1
            deadline = time.monotonic() + random.uniform(1, 4)
            if completed == 2:
                finished.add(node_id)
                clock += 1
                for i in range(num_nodes):
                    if i != node_id:
                        queues[i].put(('DONE', node_id, clock))

        try:
            kind, src, ts = queues[node_id].get(timeout=0.05)
        except Empty:
            continue
        clock = max(clock, ts) + 1
        if kind == 'REQUEST':
            if state == 'HELD' or (state == 'WANTED' and
                    (my_req_time, node_id) < (ts, src)):
                deferred.add(src)
                log(f"[R&A] Nodo {node_id} difiere REPLY a Nodo {src}")
            else:
                send_reply(src)
        elif kind == 'REPLY' and state == 'WANTED':
            replies.add(src)
        elif kind == 'DONE':
            finished.add(src)


def run_ricart_agrawala():
    num_nodes = 3
    queues = [Queue() for _ in range(num_nodes)]
    nodes = [Process(target=ricart_agrawala_node, args=(i, queues, num_nodes))
             for i in range(num_nodes)]
    for n in nodes: n.start()
    for n in nodes: n.join()


# 3. ANILLO DE TOKEN

def token_ring_node(node_id, queues, num_nodes, initial_token=False):
    has_token = initial_token
    for _ in range(5):
        if not has_token:
            queues[node_id].get()
        log(f"[Anillo] Nodo {node_id} tiene el TOKEN")
        # Nodo 0 solicita siempre; los demas solicitan aleatoriamente.
        if node_id == 0:
            want_cs = True
        else:
            want_cs = random.choice([True, True, False])
        if want_cs:
            execute_critical_section(node_id, 'Anillo')
        else:
            log(f"[Anillo] Nodo {node_id} no necesita la SC")
        has_token = False
        next_node = (node_id + 1) % num_nodes
        log(f"[Anillo] Nodo {node_id} pasa Token a Nodo {next_node}")
        queues[next_node].put('TOKEN')
        # Reducir la espera del nodo 0 fuera de la SC.
        if node_id == 0:
            time.sleep(0.01)
        else:
            time.sleep(random.uniform(0.5, 1.5))


def run_token_ring():
    num_nodes = 3
    queues = [Queue() for _ in range(num_nodes)]
    nodes = [Process(target=token_ring_node,
                     args=(i, queues, num_nodes, i == 0))
             for i in range(num_nodes)]
    for n in nodes: n.start()
    for n in nodes: n.join()


if __name__ == '__main__':
    print('--- Práctica de Exclusión Mutua Distribuida ---')
    print('1. Servidor Centralizado')
    print('2. Ricart y Agrawala')
    print('3. Anillo de Token')
    choice = input('Seleccione el algoritmo a ejecutar (1-3): ')
    if choice == '1':
        run_centralized()
    elif choice == '2':
        run_ricart_agrawala()
    elif choice == '3':
        run_token_ring()
    else:
        print('Opción no válida.')
