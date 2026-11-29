---
title: "Métodos de instancia"
description: "Métodos de instancia."
sidebar:
  order: 5
---

Un **método de instancia** se ejecuta sobre un objeto concreto. Además de utilizar parámetros y variables locales, puede consultar o modificar los atributos de ese objeto. La llamada responde a dos preguntas: qué operación queremos y **a qué objeto se la pedimos**.

## Una consulta y una modificación

Partimos de la versión 1 y añadimos velocidad. Sustituye `Automovil.java` por esta **versión 2** completa; las líneas resaltadas son las nuevas:


```java title="src/Automovil.java · versión 2: velocidad" ins={5,10,12-14}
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
```


`getVelocidad()` consulta un dato y lo devuelve sin cambiarlo. `acelerar(int incremento)` recibe un entero y aumenta el atributo `velocidad`; su retorno es `void` porque esta versión no entrega un resultado. La velocidad inicial es cero por el valor predeterminado de los campos `int`.

Esta es una **versión provisional**: solo la llamaremos con incrementos positivos pequeños. Todavía permite velocidades que no queremos admitir. En encapsulación cambiaremos su retorno a `boolean` para rechazar solicitudes inválidas.

## Seguir dos llamadas al mismo objeto

Coloca este fragmento dentro de `main` en `App`, junto a la clase de esta página:


```java
Automovil primero = new Automovil();
Automovil segundo = new Automovil();
primero.acelerar(20);
primero.acelerar(10);
System.out.println(primero.getVelocidad());
System.out.println(segundo.getVelocidad());
```


El programa muestra `30` y `0`. En la primera llamada, el parámetro `incremento` vale 20 y la velocidad del primer automóvil cambia de 0 a 20. En la segunda llamada se crea otro parámetro, ahora con 10, pero el **atributo conserva** 20 y termina en 30. El segundo automóvil no recibe ninguna de esas llamadas.

![Tabla de traza: incremento vale 20 y después 10 en cada llamada, mientras la velocidad de primero pasa de 0 a 20 y de 20 a 30; segundo sigue en 0.](../../../../assets/poo/estado-es.svg)


<aside class="java-document-note">
<p><strong>EN PALABRAS SENCILLAS</strong></p>
<p>Cada coche de juguete tiene su propio marcador. Pulsar dos veces el botón de un coche cambia ese marcador, no el de todos los coches. El parámetro es la cantidad que pedimos en una pulsación; el atributo es el valor que permanece entre pulsaciones.</p>
</aside>


## Elegir dónde guardar un dato

Si declaráramos `int velocidad = 0;` dentro de `acelerar`, crearíamos una variable local nueva en cada llamada. Su nombre ocultaría el atributo y los cambios se perderían al terminar el método. La información que debe mantenerse entre operaciones pertenece al estado del objeto.

Tampoco necesitamos pasar el propio automóvil como parámetro de todos sus métodos: en `primero.acelerar(20)`, `primero` ya identifica el receptor. En la página de constructores pondremos nombre a esa referencia implícita: `this`.

Separar cálculo y salida sigue siendo útil. `getVelocidad()` devuelve el dato; `App` decide mostrarlo y JUnit podrá compararlo sin leer la consola. Un método no debe imprimir por costumbre cada vez que consulta o modifica algo.

Todos los automóviles siguen naciendo como un Seat rojo de potencia 100. En la página de constructores aprenderemos a elegir esos datos en el momento de crear cada objeto.
