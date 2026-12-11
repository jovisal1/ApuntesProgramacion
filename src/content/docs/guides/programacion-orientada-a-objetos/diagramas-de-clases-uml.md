---
title: "Diagramas de clases UML"
description: "Cómo leer y dibujar una clase en UML y cómo representar un atributo cuyo tipo es otra clase."
sidebar:
  order: 4
---

Antes de escribir una clase, o para explicar a otra persona cómo está organizado un programa, conviene verla de un vistazo. **UML** (*Unified Modeling Language*, lenguaje unificado de modelado) es una notación gráfica estándar para describir programas orientados a objetos. Su **diagrama de clases** muestra qué clases hay, qué datos y operaciones tiene cada una y cómo se relacionan entre sí. En la página anterior leímos un primer diagrama; ahora aprenderemos a dibujar una clase completa y a representar una clase con un atributo cuyo tipo es otra clase.

## Los tres compartimentos de una clase

Una clase se dibuja como una caja dividida en tres partes, de arriba abajo:

1. El **nombre** de la clase, en negrita y centrado.
2. Los **atributos**: los datos que guardará cada objeto.
3. Las **operaciones**: los métodos que podremos pedirle.

![Clase Automovil en UML con tres compartimentos: nombre; atributos privados marca, color, potencia y velocidad; y operaciones públicas getMarca(): String, getVelocidad(): int y acelerar(incremento: int): void. Debajo se desglosan las líneas «− velocidad: int» y «+ acelerar(incremento: int): void» en visibilidad, nombre, parámetros y tipo.](../../../../assets/poo/uml-partes-es.svg)

El diagrama muestra solo algunos miembros: omite `getColor()` y `getPotencia()` y ya incluye `velocidad` y `acelerar`, que añadiremos a la clase en la página de métodos de instancia. Así vemos cómo se dibuja una operación con parámetros. Un diagrama de clases describe la **estructura**: no muestra valores concretos ni el orden en que se ejecutan las instrucciones.

## Cómo se escribe cada miembro

Cada línea empieza por un símbolo de **visibilidad**: `-` (o `−`) significa privado y `+`, público. Existen otros símbolos que no necesitaremos en esta unidad. Después va el nombre y, **tras dos puntos, el tipo**: el orden es el contrario al de Java. Las operaciones añaden entre paréntesis sus parámetros, también con el formato `nombre: tipo`, y terminan con el tipo de retorno.

| Diagrama UML | Código Java |
| --- | --- |
| `- marca: String` | `private String marca;` |
| `- velocidad: int` | `private int velocidad;` |
| `+ getMarca(): String` | `public String getMarca()` |
| `+ acelerar(incremento: int): void` | `public void acelerar(int incremento)` |

UML no copia la sintaxis de Java: no escribe llaves, `return` ni punto y coma, y no detalla qué hace cada método por dentro. Por eso el mismo diagrama sirve para explicar un diseño antes de programarlo o para resumir una clase ya escrita. Cuando estudiemos constructores y miembros `static`, veremos también cómo se representan.

<aside class="java-document-note">
<p><strong>EN PALABRAS SENCILLAS</strong></p>
<p>Un diagrama de clases es como el plano de una vivienda: indica qué habitaciones hay y cómo se comunican, pero no muestra los muebles que tendrá cada piso construido. Los esquemas de objetos de esta unidad, con flechas y valores, son las fotografías de esos pisos ya amueblados.</p>
</aside>

Los diagramas UML siguen su propia notación estándar: cajas de borde continuo con tres compartimentos. Son distintos de los esquemas de objetos y referencias de esta unidad, que usan las etiquetas CLASE, OBJETO y VARIABLE.

## Una clase con un atributo de otra clase

El tipo de un atributo no tiene por qué ser `int` o `String`: puede ser una clase que hemos escrito nosotros. Supongamos que nuestra aplicación también necesita representar a quien conduce. Cada **conductor** tiene un nombre y puede tener asignado un automóvil. Esta clase completa va en `src/Conductor.java`, en el mismo proyecto que la versión 1 de `Automovil`:


```java title="src/Conductor.java"
public class Conductor {
    private String nombre;
    private Automovil coche;

    public String getNombre() { return nombre; }
    public Automovil getCoche() { return coche; }
}
```


El atributo `coche` es de tipo `Automovil`, igual que `nombre` es de tipo `String`. Todavía no le damos ningún valor. En la página siguiente aprenderemos a crear automóviles con `new`; para guardar uno en `coche`, la clase necesitaría además un constructor o un método que lo reciba. Mientras tanto, el conductor **no tiene coche asignado**; en «Referencias, asignación y null» veremos cómo representa Java esa ausencia.

Hay dos maneras de dibujar este atributo en UML. La más directa es escribirlo dentro de la caja, como cualquier otro:

![Clase Conductor en UML con los atributos privados nombre: String y coche: Automovil, y las operaciones getNombre(): String y getCoche(): Automovil.](../../../../assets/poo/uml-conductor-es.svg)

Cuando las dos clases aparecen en el mismo diagrama, es más claro dibujar una **asociación**: una línea que une `Conductor` con `Automovil`. El atributo deja de escribirse dentro de la caja y su nombre pasa a la línea. De `Automovil` mostramos solo algunos miembros:

![Conductor se une con una línea terminada en flecha a Automovil. Junto a Automovil aparecen el rol − coche y la multiplicidad 0..1.](../../../../assets/poo/uml-asociacion-es.svg)

Cada elemento de la línea responde a una pregunta:

- **Rol** (`- coche`): qué nombre y visibilidad tiene el atributo. Se escribe junto a la clase a la que apunta.
- **Multiplicidad** (`0..1`): cuántos automóviles puede tener cada conductor. Aquí, ninguno o uno.
- **Flecha**: quién conoce a quién. `Conductor` guarda su coche; en este diagrama, `Automovil` no tiene ningún atributo que guarde su conductor.

| Multiplicidad | Significado |
| --- | --- |
| `1` | Exactamente uno. |
| `0..1` | Ninguno o uno. |
| `*` o `0..*` | Ninguno, uno o varios. |

Si cada conductor debiera tener siempre un coche, escribiríamos `1`. Si un objeto pudiera guardar varios automóviles, por ejemplo en un array, escribiríamos `*`.

`Conductor` no contiene una copia de la marca, el color o la potencia del automóvil. Su atributo permite llegar a un objeto `Automovil` que existe por separado y que podría compartirse con otras partes del programa. Veremos este comportamiento con detalle en «Referencias, asignación y null».

## Errores frecuentes

Un error habitual es escribir el atributo dentro de la caja y, además, dibujar la asociación: el diagrama parecería indicar dos atributos distintos. Elige una de las dos formas. También es frecuente escribir los tipos al estilo Java, como `String nombre`; en UML el tipo va detrás del nombre y de los dos puntos. Por último, la multiplicidad se escribe en el extremo de la clase que se cuenta: `0..1` junto a `Automovil` responde a cuántos automóviles tiene un conductor, no a cuántos conductores tiene un automóvil.

En la página siguiente pasaremos del plano a los objetos: crearemos automóviles a partir de la clase y les pediremos información.
