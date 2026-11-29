public class App {
    public static void main(String[] args) {
        Automovil primero = new Automovil();
        Automovil segundo = new Automovil();
        primero.acelerar(20);
        primero.acelerar(10);
        System.out.println(primero.getVelocidad());
        System.out.println(segundo.getVelocidad());
    }
}
