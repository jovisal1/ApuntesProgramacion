public class Automovil {
    private String marca = "Seat";
    private String color = "Rojo";
    private int potencia = 100;
    private int velocidad;

    public String getMarca() { return marca; }
    public String getColor() { return color; }
    public int getPotencia() { return potencia; }
    public int getVelocidad() { return velocidad; }

    public void acelerar(int incremento) {
        velocidad += incremento;
    }
}
