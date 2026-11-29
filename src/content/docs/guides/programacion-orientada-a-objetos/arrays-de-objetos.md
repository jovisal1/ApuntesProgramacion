---
title: "Arrays de objetos"
description: "Arrays de objetos."
sidebar:
  order: 10
---

Un array puede guardar referencias a objetos de una clase creada por nosotros. En lugar de mantener `auto1`, `auto2` y muchas variables sueltas, utilizaremos una **flota**. El array organiza referencias; no crea por sí mismo todos los automóviles.

## Crear las casillas y crear sus objetos

Usamos la versión final de `Automovil`. Este fragmento va dentro de `App.main`:


```java
Automovil[] flota = new Automovil[3];
flota[0] = new Automovil("Seat", "Rojo", 100);
flota[1] = new Automovil("Renault", 120);
```


La primera línea crea un array con tres posiciones inicializadas a `null`. Las dos siguientes construyen dos automóviles y guardan sus referencias en las posiciones 0 y 1. La posición 2 continúa vacía; `flota.length` sigue valiendo 3, no 2.

![La variable flota apunta a un array de tres casillas: la 0 apunta al Seat, la 1 al Renault y la 2 contiene null.](../../../../assets/poo/array-es.svg)


<aside class="java-document-note">
<p><strong>EN PALABRAS SENCILLAS</strong></p>
<p>Dibujar tres plazas de aparcamiento no fabrica tres coches. El array se parece a las plazas numeradas; cada referencia indica qué coche podemos encontrar desde una plaza. Una plaza sin referencia no es un coche con todos sus datos a cero.</p>
</aside>


Si conocemos los objetos iniciales, también podemos escribir el array así; es una **alternativa** al fragmento anterior, no una segunda declaración en el mismo ámbito:


```java
Automovil[] flota = {
    new Automovil("Seat", "Rojo", 100),
    new Automovil("Renault", 120)
};
```


Ahora la longitud es 2 y ambas posiciones contienen referencias no nulas. Cada expresión `new` sigue siendo necesaria para crear su automóvil.

## Recorrer y comprobar posiciones vacías

Para recorrer el primer array de tres plazas, no debemos llamar métodos sobre la tercera posición sin comprobarla. El siguiente fragmento continúa aquel ejemplo:


```java
for (Automovil auto : flota) {
    if (auto != null) {
        System.out.println(auto.getMarca());
    }
}
```


`auto` recibe una copia de la referencia de cada casilla en cada vuelta. No es un automóvil nuevo. El programa muestra `Seat` y `Renault`; la tercera vuelta no entra en el `if`. Si se necesita el índice para sustituir una posición, utiliza un `for` con contador.

## Modificar el objeto o cambiar una casilla

Estas dos operaciones tienen efectos distintos; el tipo de bucle no elimina la diferencia entre objeto y referencia:


```java
for (Automovil auto : flota) {
    if (auto != null) auto.acelerar(10);
}
flota[0] = new Automovil("Ford", 90);
```


Las llamadas cambian los automóviles existentes. La última asignación cambia la referencia de la casilla cero. Si otra variable apuntaba al Seat anterior, seguirá apuntando a él. En cambio, escribir `auto = new Automovil()` dentro del `for-each` solo reasigna la variable local de la vuelta, no sustituye la casilla del array.

Podemos guardar dos veces la misma referencia en un array. Por eso dos casillas ocupadas no garantizan dos automóviles distintos: para razonar correctamente, cuenta las creaciones y sigue las flechas, no solo los nombres.
