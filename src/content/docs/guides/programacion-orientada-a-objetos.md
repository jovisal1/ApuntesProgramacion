---
title: "Programación orientada a objetos: clases y objetos"
description: "Programación orientada a objetos: clases y objetos."
sidebar:
  order: 1
---

La **programación orientada a objetos (POO)** es una forma de organizar un programa alrededor de **objetos**: elementos de software que reúnen información y operaciones relacionadas con ella. A esta forma de plantear y construir programas la llamamos **paradigma de programación**. La pregunta inicial deja de ser solo «¿qué instrucciones necesito ejecutar?» y pasa a incluir «¿qué elementos necesita mi programa, qué información mantiene cada uno y qué puede hacer?».

Un objeto no tiene por qué ser una cosa física. Puede representar un reproductor de música, una reserva, una partida o una cuenta de usuario. Lo importante es que tenga una responsabilidad comprensible dentro del programa. La POO no consiste simplemente en poner código dentro de archivos con `class`: consiste en diseñar cómo se reparten los datos y el trabajo entre esos objetos.

Esta unidad trabaja **RA2**, al reconocer los fundamentos de la POO y utilizar objetos, métodos y constructores, y una parte de **RA4**, al definir clases con atributos, métodos, constructores y control del acceso. También retomamos los miembros estáticos. **Herencia y polimorfismo se estudiarán en unidades posteriores**: esta introducción no completa todo el RA4. Reforzamos **RA3** al comprobar el comportamiento y corregir errores, y **RA6** al organizar referencias a objetos en arrays.

## Entender un objeto antes de escribir una clase

Pensemos en el reproductor de música de una aplicación. En un momento concreto tiene una canción seleccionada, un volumen y una situación de reproducción o pausa. Además, ofrece operaciones como reproducir, pausar y subir el volumen. Estas dos partes nos permiten introducir los conceptos fundamentales:

| Parte del objeto | Qué significa | En el reproductor |
| --- | --- | --- |
| **Estado** | La información que mantiene el objeto en un momento determinado. | Canción seleccionada, volumen 10 y reproducción en pausa. |
| **Comportamiento** | Las operaciones que ofrece y las reglas que siguen. | Reproducir, pausar o aumentar el volumen sin superar su máximo. |

Si pedimos subir el volumen en cinco unidades, una operación utiliza el estado anterior y puede cambiarlo de 10 a 15. Consultar el volumen permite conocerlo sin modificarlo. Dos reproductores pueden tener canciones y volúmenes diferentes: cada objeto mantiene su propio estado.

<aside class="java-document-note">
<p><strong>EN PALABRAS SENCILLAS</strong></p>
<p>Piensa en un reproductor con sus botones y su pantalla. La pantalla nos ayuda a conocer su estado; los botones permiten solicitar acciones. No necesitamos manipular sus circuitos para pedir que suba el volumen. En POO, un objeto reúne los datos que necesita y ofrece operaciones para utilizarlos. La comparación ayuda a entender la organización, aunque los objetos del programa no tengan botones físicos.</p>
</aside>

![Un objeto reúne estado y comportamiento](../../../assets/poo/concepto-poo-es.svg)

Las operaciones se implementan mediante **métodos**, que ya hemos aprendido a escribir. Los datos que cada objeto conserva se representan con **atributos**. No desaparecen los cálculos, las condiciones ni los bucles: seguimos utilizándolos dentro de las operaciones.

## Qué cambia en nuestra manera de organizar el programa

Hasta ahora hemos practicado métodos estáticos que reciben datos y producen resultados. Con POO también podemos crear objetos que conservan información entre llamadas y pedirles que realicen tareas con ella. Esta organización resulta útil cuando varias operaciones deben trabajar sobre un mismo estado y respetar sus reglas.

Por ejemplo, reproducir y pausar afectan al mismo reproductor. Si sus datos estuvieran repartidos sin una organización clara, sería más fácil modificar el volumen de uno y la canción de otro por equivocación. Reunir datos y operaciones nos ayuda a repartir responsabilidades, entender cada parte y probar su comportamiento. No garantiza por sí solo un buen diseño: tendremos que elegir qué representa cada objeto y qué tareas le corresponden.

**Abstraer** consiste en seleccionar los detalles necesarios para el problema. El programa del reproductor puede necesitar el título de la canción sin simular los circuitos de un altavoz. Como ocurre con un mapa, omitimos detalles para centrarnos en lo que queremos resolver.

## De la idea a nuestra primera clase

Una **clase** describe cómo serán los objetos de un tipo: qué información podrán mantener y qué operaciones ofrecerán. A partir de esa descripción podremos crear objetos concretos. Desarrollaremos esta diferencia en la página siguiente; primero necesitábamos entender para qué queremos esos objetos.

Nuestro ejemplo conductor será una pequeña flota. Cada automóvil mantendrá su marca, su color, su potencia y su velocidad, y tendrá operaciones para consultar datos, acelerar o frenar. Así aplicaremos las ideas anteriores a un mismo ejemplo que construiremos paso a paso.

![La clase Automovil crea con new dos objetos con la misma marca, color y potencia; la variable primero apunta al que tiene velocidad 30 y segundo al que tiene velocidad 0.](../../../assets/poo/modelo-es.svg)

## Un aprendizaje que se construye por etapas

Partimos de variables, condiciones, arrays, [métodos](/ApuntesProgramacion/guides/funciones-en-java/) y [pruebas con JUnit](/ApuntesProgramacion/guides/testing-con-junit/). Primero distinguiremos clases de objetos, construiremos una clase pequeña y aprenderemos a dibujarla en un diagrama de clases UML. Después incorporaremos comportamiento, constructores, encapsulación, miembros de clase y referencias; terminaremos con una flota y sus pruebas.

Los ejemplos usan **VS Code sin Maven ni Gradle**, con clases públicas en archivos del mismo nombre y el `main` tradicional. Cada programa completo indica sus archivos. Los fragmentos identifican la clase o el método donde se colocan. `Automovil` crecerá por versiones: **versión 1**, 2, 3, 4 y **final**. El título de cada archivo completo indica su versión y las líneas resaltadas muestran qué cambia respecto a la anterior. Cada versión sustituye a la previa: **no copies varias versiones de `Automovil` dentro del mismo proyecto**.

El objetivo es que puedas explicar qué objeto recibe una llamada, qué datos consulta o cambia y qué promesa cumple. Saber escribir `new` es solo el comienzo; razonar sobre el estado y verificarlo será lo que nos permita detectar errores.
