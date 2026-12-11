---
title: "Constructores y this"
description: "Constructores y this."
sidebar:
  order: 7
---

Un **constructor** inicializa un objeto al crearlo. Permite que `new Automovil("Seat", "Rojo", 100)` prepare sus datos desde el principio, en lugar de obligarnos a completar varias asignaciones después. No es un método ordinario ni declara un tipo de retorno.

## Inicializar con parámetros

Sustituye la versión 2 por esta **versión 3** completa. Las líneas resaltadas son las que cambian: los tres constructores nuevos y los atributos, que ya no llevan un valor escrito en su declaración porque ahora lo reciben al crear el objeto. `acelerar` se conserva igual. En esta etapa suponemos marca y color no nulos ni vacíos y potencia positiva; en la página de encapsulación incorporaremos su comprobación.


```java title="src/Automovil.java · versión 3: constructores" ins={2-4,7-20}
public class Automovil {
    private String marca;
    private String color;
    private int potencia;
    private int velocidad;

    public Automovil(String marca, String color, int potencia) {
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

    public void acelerar(int incremento) {
        velocidad += incremento;
    }
}
```


El constructor tiene el mismo nombre que la clase. **No lleva `void`, `int` ni `Automovil` delante del nombre**. La expresión con `new` produce la referencia; no existe un tipo de retorno implícito del constructor que debamos escribir.

`this` es la **referencia al objeto actual**, no a la clase. En `this.marca = marca`, la izquierda identifica el atributo de ese objeto y la derecha el parámetro recibido. Escribir solamente `marca = marca` asignaría el parámetro a sí mismo: el atributo conservaría su valor anterior.

![Los argumentos de la llamada llegan a los parámetros del constructor, que existen solo durante el constructor; this.x = x copia cada valor en el atributo del objeto creado.](../../../../assets/poo/constructor-es.svg)


<aside class="java-document-note">
<p><strong>EN PALABRAS SENCILLAS</strong></p>
<p>Al preparar una ficha nueva, el formulario tiene un hueco «marca» y recibimos una respuesta también llamada «marca». <code>this.marca</code> señala el hueco de la ficha que estamos rellenando; <code>marca</code> es la respuesta que vamos a guardar.</p>
</aside>


## Sobrecargar y reutilizar la inicialización

Los tres constructores de esta clase admiten argumentos diferentes. El de dos parámetros aporta el color `Blanco`; el de cero proporciona todos los valores iniciales. `this(...)` llama a otro constructor **de la misma clase**, mientras que `this.marca` accede a un atributo del objeto.

En estos ejemplos colocamos `this(...)` al principio del constructor, una forma compatible con las versiones de Java que usamos en el curso. Así centralizamos las asignaciones y evitamos que cada constructor inicialice de una manera distinta. No necesitamos estudiar aquí otras posibilidades de versiones recientes.

Con esta clase, el siguiente fragmento dentro de `App.main` muestra `Rojo`, `Blanco` y `100`:


```java
Automovil primero = new Automovil("Seat", "Rojo", 100);
Automovil segundo = new Automovil("Renault", 120);
Automovil tercero = new Automovil();
System.out.println(primero.getColor());
System.out.println(segundo.getColor());
System.out.println(tercero.getPotencia());
```


## Los constructores en el diagrama UML

En un diagrama de clases, los constructores se escriben en el compartimento de operaciones, normalmente al principio. Llevan el nombre de la clase y sus parámetros, pero **no tienen tipo de retorno**, igual que en Java. Así queda la versión 3:

![Clase Automovil de la versión 3 en UML. En el compartimento de operaciones aparecen primero tres constructores con el nombre de la clase y sin tipo de retorno: Automovil(marca: String, color: String, potencia: int), Automovil(marca: String, potencia: int) y Automovil(). Después, getMarca(): String, getVelocidad(): int y acelerar(incremento: int): void.](../../../../assets/poo/uml-constructor-es.svg)

Los tres constructores comparten nombre y se distinguen por sus parámetros, igual que en el código. Para ahorrar espacio, el diagrama solo muestra `getMarca()` y `getVelocidad()` entre las consultas.


## Cuándo existe el constructor predeterminado

El compilador proporciona un constructor sin argumentos **solo si no hemos declarado ningún constructor**. Por eso funcionaba `new Automovil()` en las versiones 1 y 2. Si ahora dejáramos únicamente el constructor de tres argumentos, esa llamada dejaría de compilar.

Un constructor sin argumentos escrito por nosotros no es el constructor predeterminado generado por el compilador, aunque ambos se invoquen con paréntesis vacíos. Añadir `void` por error crearía un método ordinario con un nombre confuso; no inicializaría automáticamente el objeto durante `new`.
