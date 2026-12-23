
package miproyecto.practica_bully;

public class Main {

    public static void main(String[] args) {

        ejecutarPrueba(5);
        ejecutarPrueba(10);
        ejecutarPrueba(15);
    }

    public static void ejecutarPrueba(int cantidad) {

        System.out.println("\n================================");
        System.out.println(" PRUEBA CON " + cantidad + " PROCESOS");
        System.out.println("================================");

        AlgoritmoBully bully = new AlgoritmoBully(cantidad);

        // Mostrar estado inicial
        bully.mostrarEstado();

        System.out.println("\nCoordinador inicial: P"
                + bully.getCoordinador().getId());

        // Simular falla del coordinador
        bully.desactivarProceso(cantidad);

        System.out.println("\nP2 detecta la falla de P"
                + cantidad);

        // Iniciar una nueva eleccion
        bully.iniciarEleccion(2);

        // Mostrar estado final
        bully.mostrarEstado();
    }
}
