---
title: "Nuestra primera clase"
description: "Nuestra primera clase."
sidebar:
  order: 3
---

Vamos a definir la **versión 1** de `Automovil`. De momento todos los objetos empiezan con los mismos datos; más adelante elegiremos esos datos mediante constructores. El propósito ahora es reconocer **atributos y métodos dentro de una clase**.

## Declarar el tipo y sus miembros

Guarda este archivo completo dentro de una carpeta de proyecto Java abierta en VS Code. El título del bloque indica su ruta, `src/Automovil.java`, y su versión:


```java title="src/Automovil.java · versión 1: datos fijos"
public class Automovil {
    private String marca = "Seat";
    private String color = "Rojo";
    private int potencia = 100;

    public String getMarca() { return marca; }
    public String getColor() { return color; }
    public int getPotencia() { return potencia; }
}
```


`public class Automovil` declara una clase accesible desde otras clases. En este proyecto cada clase pública se guarda en un archivo con su mismo nombre, respetando las mayúsculas. Las llaves exteriores delimitan la clase; sus declaraciones interiores son sus **miembros**.

Los **atributos**, también llamados campos, guardan información. `marca` y `color` son de tipo `String`; `potencia` es un entero. `private` impide que `App` los modifique directamente: los datos se consultan con los métodos públicos `getMarca()`, `getColor()` y `getPotencia()`.

Cada método empieza con `public`, indica su tipo de retorno y termina devolviendo el atributo correspondiente. No lleva `static`: consultará los datos del objeto que reciba la llamada. No hemos escrito `main` porque esta clase representa automóviles, no el arranque de la aplicación.

## Leer un diagrama de clase

Podemos visualizar la estructura sin leer todas las instrucciones. Un diagrama de clase UML separa nombre, atributos y operaciones; aquí mostramos solo los miembros de esta primera versión.

![Automovil con tres atributos privados y tres consultas públicas.](../../../../assets/poo/clase-es.svg)


El símbolo `-` indica acceso privado y `+`, público. `marca: String` describe el tipo del atributo; `getMarca(): String` describe un método y el tipo de su resultado. El dibujo es un mapa de la estructura, no código que Java ejecute. En la página siguiente aprenderemos a leer y dibujar estos diagramas con más detalle.

<aside class="java-document-note">
<p><strong>EN PALABRAS SENCILLAS</strong></p>
<p>El diagrama se parece a la ficha técnica de un juguete: enumera las características que guardaremos y los botones que podremos usar. No cuenta todavía qué valores tiene cada coche concreto.</p>
</aside>


## Atributos frente a variables locales

Un atributo se declara dentro de la clase y fuera de los métodos. Un parámetro o una variable local pertenece a una llamada o a un bloque. No son intercambiables: el automóvil necesita conservar su color entre llamadas, por lo que ese dato es un atributo.

Los campos de instancia tienen valores iniciales predeterminados si no los indicamos: los `int` empiezan en `0`, los `boolean` en `false` y las referencias en `null`. Las variables locales **no** reciben automáticamente un valor que podamos leer: hay que asignarlas antes de usarlas. En nuestra primera clase hemos escrito los valores para que el estado inicial sea explícito.

Esta clase compila aunque no tenga `main`. Para observarla ejecutaremos `App`, que será quien cree los objetos y consulte sus datos. No debemos añadir `static` a todos los miembros para solucionar un error de llamada: primero hay que identificar qué objeto necesitamos.

Con esta versión, todos los automóviles que creemos serán un Seat rojo de potencia 100. Esa limitación es intencionada: más adelante, los constructores nos permitirán elegir los datos de cada automóvil al crearlo.
