---
title: "Miembros de instancia y de clase"
description: "Miembros de instancia y de clase."
sidebar:
  order: 9
---

Ya conocemos métodos estáticos y métodos que se llaman sobre un objeto. La diferencia no está en que uno sea más importante: **los miembros de instancia pertenecen a cada objeto y los miembros `static`, a la clase**. Elegimos según qué información necesitan y qué responsabilidad tienen. Con esta idea completaremos la **versión final** de `Automovil`.

## Qué debe tener cada automóvil

La velocidad de un automóvil debe ser independiente de la de los demás. Por eso `velocidad` no es `static`. En cambio, la regla didáctica que fija el límite en 200 se aplica a todos los automóviles de esta clase.

Partimos de la versión 4 y hacemos tres cambios: declaramos la constante `VELOCIDAD_MAXIMA`, la usamos en `acelerar` en lugar del literal `200` y añadimos el método estático `esPotenciaValida`, que ahora utiliza el constructor. Sustituye tu `src/Automovil.java` por esta versión final; las líneas resaltadas son las que cambian:


```java title="src/Automovil.java · versión final" ins={2,12,35,62-64}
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
            throw new IllegalArgumentException("Datos iniciales no validos");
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
        this("Sin especificar", "Blanco", 100);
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
```


`static` hace que la constante pertenezca a la clase; `final` impide reasignarla después de inicializarla. Es un entero constante, nombrado con mayúsculas y guion bajo. La consulta `Automovil.esPotenciaValida(100)` no necesita un automóvil porque solo utiliza el argumento, y devuelve `true`.

Dentro de la propia clase escribimos `VELOCIDAD_MAXIMA` y `esPotenciaValida(potencia)` sin el prefijo `Automovil.`, porque el código ya está en la clase a la que pertenecen; desde otras clases, como `App`, sí nombramos la clase. En el constructor, `!` niega el resultado: si la potencia **no** es válida, la condición se cumple y se lanza la excepción.

Esta es la clase que usaremos en el resto de la unidad: en referencias, arrays, pruebas con JUnit y el ejemplo completo.

![La clase Automovil guarda una sola VELOCIDAD_MAXIMA compartida; cada objeto guarda su propia velocidad.](../../../../assets/poo/static-es.svg)


<aside class="java-document-note">
<p><strong>EN PALABRAS SENCILLAS</strong></p>
<p>Las normas de un juego pueden indicar que todos los coches de juguete tienen un máximo de 200 puntos. La norma es compartida; los puntos que lleva cada coche son propios. Hacer compartido el marcador mezclaría las partidas de todos.</p>
</aside>


## Los miembros static en el diagrama UML

En UML, los atributos y las operaciones `static` se **subrayan**: así se distinguen de los miembros de instancia (los atributos que cada objeto guarda por separado y las operaciones que se llaman sobre un objeto concreto). Para indicar que un atributo no se puede reasignar, como nuestra constante `final`, se añade `{readOnly}` y, si queremos, su valor inicial tras `=`:

![Clase Automovil final en UML. El atributo VELOCIDAD_MAXIMA: int = 200 {readOnly} y la operación esPotenciaValida(potencia: int): boolean aparecen subrayados porque son static. velocidad: int, getVelocidad(): int y acelerar(incremento: int): boolean no están subrayados.](../../../../assets/poo/uml-static-es.svg)

El diagrama muestra solo algunos miembros de la versión final para destacar la diferencia. `velocidad` no está subrayada porque cada automóvil guarda la suya; `esPotenciaValida` sí lo está porque se llama sobre la clase, sin objeto receptor.


## Un campo estático que sí cambia

Compartido no significa necesariamente constante. Para observarlo, crea un proyecto separado con esta clase completa en `src/Contador.java`:


```java title="src/Contador.java"
public class Contador {
    private static int total;

    public void registrar() { total++; }
    public static int getTotal() { return total; }
}
```


Este fragmento dentro de `main` de otra clase muestra `2`:


```java
Contador primero = new Contador();
Contador segundo = new Contador();
primero.registrar();
segundo.registrar();
System.out.println(Contador.getTotal());
```


Aunque existen dos objetos, hay un único campo `total` para esta clase cargada. No mide objetos vivos ni disminuye al asignar `null`; solo cuenta las llamadas a `registrar`. Este ejemplo es independiente y no añade un contador al modelo final, para que las pruebas del automóvil no dependan de un estado global acumulado.

## Por qué main necesita un objeto

`main` es estático y no tiene un objeto receptor implícito. Por eso no puede utilizar `this` ni acceder directamente a un atributo de instancia. Sí puede crear o recibir un objeto y utilizar su referencia:


```java
Automovil auto = new Automovil("Seat", "Rojo", 100);
auto.acelerar(20);
System.out.println(auto.getVelocidad());
System.out.println(Automovil.VELOCIDAD_MAXIMA);
```


Este fragmento va en `App.main` con la versión final. Muestra `20` y `200`. No escribas `auto.VELOCIDAD_MAXIMA` aunque Java permita acceder así al miembro estático: nombrar la clase deja clara su pertenencia. Añadir `static` a `velocidad` para evitar un error de compilación haría que todos los automóviles compartieran un único valor.
