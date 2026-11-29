public class App {
    public static void main(String[] args) {
        Automovil primero = new Automovil();
        Automovil segundo = new Automovil();
        System.out.println(primero.getMarca());
        System.out.println(segundo.getPotencia());
        System.out.println(primero == segundo);
    }
}
