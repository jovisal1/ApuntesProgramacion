public class Automovil {
    public static final int VELOCIDAD_MAXIMA = 200;

    private String marca;
    private String color;
    private int potencia;
    private int velocidad;

    public Automovil(String marca, String color, int potencia) {
        if (marca == null || marca.trim().isEmpty()
                || color == null || color.trim().isEmpty()
                || !esPotenciaValida(potencia)) {
            throw new IllegalArgumentException("Dades inicials no valides");
        }
        this.marca = marca;
        this.color = color;
        this.potencia = potencia;
        this.velocidad = 0;
    }

    public Automovil(String marca, int potencia) {
        this(marca, "Blanco", potencia);
    }

    public Automovil() {
        this("Sense especificar", "Blanco", 100);
    }

    public String getMarca() { return marca; }
    public String getColor() { return color; }
    public int getPotencia() { return potencia; }
    public int getVelocidad() { return velocidad; }

    public boolean acelerar(int incremento) {
        if (incremento <= 0 || incremento > VELOCIDAD_MAXIMA - velocidad) {
            return false;
        }
        velocidad += incremento;
        return true;
    }

    public boolean frenar(int cantidad) {
        if (cantidad <= 0) {
            return false;
        }
        if (cantidad >= velocidad) {
            velocidad = 0;
        } else {
            velocidad -= cantidad;
        }
        return true;
    }

    public boolean setColor(String color) {
        if (color == null || color.trim().isEmpty()) {
            return false;
        }
        this.color = color;
        return true;
    }

    public static boolean esPotenciaValida(int potencia) {
        return potencia > 0;
    }
}
