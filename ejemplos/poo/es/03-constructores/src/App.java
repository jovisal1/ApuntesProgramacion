public class App {
    public static void main(String[] args) {
        Automovil primero = new Automovil("Seat", "Rojo", 100);
        Automovil segundo = new Automovil("Renault", 120);
        Automovil tercero = new Automovil();
        System.out.println(primero.getMarca());
        System.out.println(segundo.getColor());
        System.out.println(tercero.getPotencia());
    }
}
