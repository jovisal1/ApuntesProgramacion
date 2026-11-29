public class App {
    public static void main(String[] args) {
        Automovil[] flota = {
            new Automovil("Seat", "Rojo", 100),
            new Automovil("Renault", 120)
        };
        flota[0].acelerar(30);
        flota[1].acelerar(20);
        flota[0].frenar(10);
        for (Automovil auto : flota) {
            System.out.println(auto.getMarca() + ": "
                    + auto.getColor() + ", " + auto.getVelocidad());
        }
        Automovil alias = flota[0];
        alias.setColor("Azul");
        System.out.println(flota[0].getColor());
        System.out.println(flota[0].acelerar(190));
        System.out.println(flota[0].getVelocidad());
    }
}
