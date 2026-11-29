---
title: "Clases y objetos"
description: "Clases y objetos."
sidebar:
  order: 2
---

Una **clase** define un tipo de objetos: qué información podrán guardar y qué operaciones ofrecerán. Un **objeto** es una instancia concreta de esa clase durante la ejecución. Podemos tener una sola declaración de `Automovil` y crear muchos automóviles con ella.

## Estado, comportamiento e identidad

Para distinguir estos conceptos, pensemos en dos coches de juguete del mismo modelo. Pueden ser iguales por fuera y seguir siendo dos juguetes diferentes.

| Concepto | En nuestro programa |
| --- | --- |
| Estado | Los valores actuales de marca, color, potencia y velocidad de un automóvil. |
| Comportamiento | Las operaciones que permiten consultar o cambiar esos valores. |
| Identidad | Qué objeto concreto es, aunque otro tenga exactamente los mismos datos. |

![La clase Automovil, con borde discontinuo, crea con new dos objetos con la misma marca, color y potencia; la variable primero apunta al que tiene velocidad 30 y segundo al que tiene velocidad 0.](../../../../assets/poo/modelo-es.svg)

En los esquemas de esta unidad, la **clase** aparece con borde discontinuo y la etiqueta CLASE; cada **objeto**, con borde grueso y la etiqueta OBJETO; y cada **variable**, en una caja gris pequeña de la que sale una flecha hacia el objeto al que hace referencia. Las flechas que salen de un punto (●) de una variable o de una casilla representan referencias, no direcciones reales de memoria; las demás flechas, con o sin etiqueta (como `new`), indican una acción, una relación o el orden de los pasos. El diagrama UML de la página siguiente sigue su propia notación estándar.


**Tener el mismo estado no significa ser el mismo objeto.** Si creamos dos automóviles rojos y aceleramos uno, el otro no debería acelerar. En cambio, dos variables pueden referirse al mismo automóvil; estudiaremos esa situación al hablar de referencias.

<aside class="java-document-note">
<p><strong>EN PALABRAS SENCILLAS</strong></p>
<p>Dos fichas pueden describir dos coches iguales: misma marca y color. Cambiar una ficha no cambia automáticamente la otra. Pero hacer una segunda etiqueta para la misma ficha tampoco crea un coche nuevo. Esta diferencia nos ayudará a entender los objetos y sus referencias.</p>
</aside>


## La clase también es un tipo

Cuando escribimos `int unidades`, elegimos un tipo conocido del lenguaje. Al declarar una clase `Automovil`, añadimos un tipo que podremos utilizar para variables, parámetros, resultados y arrays.

El siguiente fragmento se colocará dentro de `main` **cuando exista la clase `Automovil` de la página siguiente**:


```java
Automovil primero = new Automovil();
Automovil segundo = new Automovil();
System.out.println(primero == segundo);
```


Cada `new Automovil()` crea un objeto diferente. En este ejemplo `==` pregunta si las referencias señalan al mismo objeto y muestra `false`. No compara marcas, colores ni todo el estado del automóvil.

## Elegir qué representa una clase

Una clase útil responde a una necesidad del programa. Para una flota puede interesarnos la potencia; para reservar un vehículo, la disponibilidad. No tenemos que guardar todos los detalles del mundo real ni colocar todas las tareas en una única clase.

Mantendremos `Automovil` para el estado y sus reglas, `App` para arrancar y coordinar la demostración, y `AutomovilTest` para comprobar el comportamiento. Esta separación evita mezclar preguntas al usuario, impresiones y reglas del modelo.

El error más frecuente al empezar es confundir el nombre del tipo con el de una variable: `Automovil` es la clase; `primero` es una referencia que utilizamos para acceder a un objeto. Los nombres de clase empiezan en mayúscula y los de variables y métodos en minúscula.
