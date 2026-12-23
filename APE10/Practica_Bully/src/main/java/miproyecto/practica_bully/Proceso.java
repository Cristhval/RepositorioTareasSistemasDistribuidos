
package miproyecto.practica_bully;

public class Proceso {

    private final int id;
    private boolean activo;

    public Proceso(int id) {
        this.id = id;
        this.activo = true;
    }

    public int getId() {
        return id;
    }

    public boolean isActivo() {
        return activo;
    }

    public void desactivar() {
        activo = false;
    }

    public void activar() {
        activo = true;
    }

    public void enviarMensaje(Proceso destino, String mensaje) {
        System.out.println("P" + id + " -> P" + destino.getId()
                + ": " + mensaje);
    }
}
