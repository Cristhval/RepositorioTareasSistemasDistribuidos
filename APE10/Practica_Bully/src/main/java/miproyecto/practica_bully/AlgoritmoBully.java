
package miproyecto.practica_bully;

import java.util.ArrayList;
import java.util.List;
import java.util.HashSet;
import java.util.Set;

public class AlgoritmoBully {

    private final List<Proceso> procesos;
    private Proceso coordinador;
    private int totalMensajes;
    private final Set<Integer> participantes = new HashSet<>();

    public AlgoritmoBully(int cantidad) {
        procesos = new ArrayList<>();

        for (int i = 1; i <= cantidad; i++) {
            procesos.add(new Proceso(i));
        }

        coordinador = procesos.get(procesos.size() - 1);
    }

    public void mostrarEstado() {
        System.out.println("\n=== ESTADO DEL SISTEMA ===");

        for (Proceso proceso : procesos) {
            String estado = proceso.isActivo()
                    ? "ACTIVO" : "INACTIVO";

            if (proceso == coordinador && proceso.isActivo()) {
                estado += " - COORDINADOR";
            }

            System.out.println("P" + proceso.getId()
                    + ": " + estado);
        }
    }

    public Proceso getCoordinador() {
        return coordinador;
    }

    public void desactivarProceso(int id) {
        Proceso proceso = procesos.get(id - 1);
        proceso.desactivar();

        System.out.println("\n[FALLA] P" + id
                + " ha dejado de funcionar.");

        if (proceso == coordinador) {
            coordinador = null;
        }
    }

    private void enviarMensaje(Proceso origen,
                               Proceso destino,
                               String mensaje) {

        origen.enviarMensaje(destino, mensaje);
        totalMensajes++;
    }

    public void iniciarEleccion(int id) {

        Proceso iniciador = procesos.get(id - 1);

        if (!iniciador.isActivo()) {
            System.out.println("El proceso iniciador esta inactivo.");
            return;
        }

        totalMensajes = 0;
        participantes.clear();

        System.out.println("\n=== INICIO DE ELECCION ===");

        System.out.println("P" + id
                + " inicia una nueva eleccion.");

        long inicio = System.nanoTime();

        elegir(iniciador);

        long fin = System.nanoTime();

        double tiempo = (fin - inicio) / 1_000_000.0;

        System.out.println("\n=== RESULTADOS ===");

        System.out.println("Nuevo coordinador: P"
                + coordinador.getId());

        System.out.println("Total de mensajes: "
                + totalMensajes);

        System.out.printf("Tiempo de convergencia: %.3f ms%n",
                tiempo);
    }

    private void elegir(Proceso candidato) {

        if (!participantes.add(candidato.getId())) {
            return;
        }

        List<Proceso> superioresActivos = new ArrayList<>();

        for (Proceso proceso : procesos) {

            if (proceso.getId() > candidato.getId()) {

                enviarMensaje(candidato, proceso, "ELECTION");

                if (proceso.isActivo()) {

                    enviarMensaje(proceso, candidato, "OK");

                    superioresActivos.add(proceso);

                } else {

                    System.out.println("P" + proceso.getId()
                            + " no responde.");
                }
            }
        }

        if (superioresActivos.isEmpty()) {

            coordinador = candidato;

            System.out.println("\nP" + candidato.getId()
                    + " gana la eleccion.");

            for (Proceso proceso : procesos) {

                if (proceso.isActivo()
                        && proceso != candidato) {

                    enviarMensaje(candidato, proceso,
                            "COORDINATOR");
                }
            }

        } else {

            for (Proceso superior : superioresActivos) {
                elegir(superior);
            }
        }
    }
}
