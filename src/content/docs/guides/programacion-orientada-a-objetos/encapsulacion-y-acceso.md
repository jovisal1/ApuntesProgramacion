---
title: "Encapsulación y acceso"
description: "Encapsulación y acceso."
sidebar:
  order: 8
---

**Encapsular** consiste en reunir el estado y sus operaciones y controlar cómo se utiliza ese estado. Haber escrito `private` es un primer paso, pero no basta si después ofrecemos un método que permite cualquier cambio sin respetar las reglas del objeto. En esta página construiremos la **versión 4** de `Automovil`: la misma clase de constructores, ahora con reglas que protegen su estado.

## Fijar el contrato antes de programar

Nuestro automóvil didáctico debe mantener una velocidad entre **0 y 200**, ambos incluidos. No representa una recomendación de circulación: es una regla del modelo para practicar validaciones y límites.

Antes de escribir código acordamos el **contrato** de la clase: qué peticiones acepta cada operación, qué responde y cómo queda el estado después. Esta tabla será nuestra guía en esta página y, más adelante, en las pruebas con JUnit:

| Operación | Comportamiento acordado |
| --- | --- |
| Construcción | Rechaza datos iniciales inválidos mediante `IllegalArgumentException`. |
| `acelerar` | Acepta un incremento positivo que quepa; si no, devuelve `false` sin cambiar el estado. |
| `frenar` | Rechaza cantidades no positivas. Si la cantidad alcanza o supera la velocidad, deja el coche a cero. |
| `setColor` | Rechaza `null`, vacío o solo espacios; conserva el valor anterior. |
| Consultas | Devuelven datos sin modificar el objeto. |

## Acelerar sin superar el límite

Este método **reemplaza** a la versión `void` de `acelerar`, dentro de `Automovil`. Todavía usa el límite literal; en la página siguiente le daremos nombre con una constante:


```java
public boolean acelerar(int incremento) {
    if (incremento <= 0 || incremento > 200 - velocidad) {
        return false;
    }
    velocidad += incremento;
    return true;
}
```


Ahora el `boolean` informa de si se ha aceptado la petición y el atributo conserva el resultado. Con velocidad 190, pedir 10 devuelve `true` y llega a 200; pedir 11 devuelve `false` y mantiene 190. La condición compara el incremento con el margen disponible, evitando calcular una suma que podría desbordar un `int`.

![Con velocidad 190, acelerar(11) no cabe en el margen de 10: devuelve false y la velocidad sigue en 190; acelerar(10) sí cabe y llega a 200.](../../../../assets/poo/encapsulacion-es.svg)


<aside class="java-document-note">
<p><strong>EN PALABRAS SENCILLAS</strong></p>
<p>Un mando de volumen permite subir o bajar dentro de un rango; no nos obliga a manipular los cables. Los métodos públicos son los mandos del objeto. La encapsulación también exige que esos mandos respeten las reglas, no solo que los cables estén ocultos.</p>
</aside>


## Frenar sin bajar de cero

La operación contraria también necesita reglas. Añadimos `frenar` dentro de `Automovil`:


```java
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
```


Una cantidad cero o negativa no tiene sentido y se rechaza con `false`. Cualquier cantidad positiva se acepta: si es mayor o igual que la velocidad actual, el coche se detiene en cero en lugar de restar hasta un número negativo. Con velocidad 30, `frenar(10)` deja 20 y `frenar(50)` deja 0. Incluso si ya estamos a cero, una petición positiva es válida y la velocidad sigue en cero.

## Getters y setters con un propósito

Un **getter** consulta un dato; un **setter** solicita modificarlo. No hace falta crear ambos para todos los atributos. La potencia se fija al construir el automóvil y no ofreceremos un `setPotencia`. Tampoco un `setVelocidad`: usamos acelerar y frenar porque expresan las operaciones permitidas.

Sí permitiremos cambiar el color. Este fragmento es un método completo dentro de `Automovil`:


```java
public boolean setColor(String color) {
    if (color == null || color.trim().isEmpty()) {
        return false;
    }
    this.color = color;
    return true;
}
```


`null` indica ausencia de referencia. `||` evita evaluar el resto cuando ya sabemos que el color es nulo. `trim()` obtiene un texto sin espacios en los extremos e `isEmpty()` pregunta si ese texto está vacío; así también rechazamos `"   "`. Si el color es válido guardamos el texto recibido. Esta versión devuelve `boolean` para que el llamador pueda distinguir éxito y rechazo; ese retorno es una decisión de diseño, no una obligación para todos los setters.

## Evitar que un objeto nazca inválido

Los constructores también deben respetar las reglas. En la versión 3 suponíamos que los datos iniciales eran correctos; ahora el constructor de tres parámetros los comprueba **antes de asignar atributos**:


```java
public Automovil(String marca, String color, int potencia) {
    if (marca == null || marca.trim().isEmpty()
            || color == null || color.trim().isEmpty()
            || potencia <= 0) {
        throw new IllegalArgumentException("Datos iniciales no validos");
    }
    this.marca = marca;
    this.color = color;
    this.potencia = potencia;
    this.velocidad = 0;
}
```


`||` se evalúa de izquierda a derecha y se detiene al encontrar una condición cierta; así no se llama a `trim()` sobre una referencia nula. Si algún dato es incorrecto, `throw` interrumpe esa construcción señalando un argumento inválido: no devuelve `false` ni deja un automóvil listo para usar. Introducimos solo esta señal de error, sin desarrollar todavía la gestión de excepciones. Los otros dos constructores llaman a este mediante `this(...)`, por lo que también quedan protegidos.

**Acceso privado no significa cifrado ni protección de contraseñas**: limita qué código puede acceder directamente a los miembros. En esta unidad trabajamos `public` y `private`; no necesitamos desarrollar `protected` ni herencia para encapsular esta clase.

## La versión 4 completa

Al reunir los cambios obtenemos la versión 4. Sustituye con ella tu `src/Automovil.java`; las líneas resaltadas son las que han cambiado respecto a la versión 3. Para ejecutar los ejemplos normales proporciona marca y color no vacíos y potencia positiva.

<details>
<summary>Ver la versión 4 completa de Automovil</summary>

```java title="src/Automovil.java · versión 4: reglas" ins={8-12,32-38,40-50,52-58}
public class Automovil {
    private String marca;
    private String color;
    private int potencia;
    private int velocidad;

    public Automovil(String marca, String color, int potencia) {
        if (marca == null || marca.trim().isEmpty()
                || color == null || color.trim().isEmpty()
                || potencia <= 0) {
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
        if (incremento <= 0 || incremento > 200 - velocidad) {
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
}
```

</details>

En la página siguiente veremos por qué el límite 200 pertenece a la clase y no a cada automóvil.
