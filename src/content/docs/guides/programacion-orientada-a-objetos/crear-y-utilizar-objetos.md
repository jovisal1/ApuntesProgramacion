---
title: "Crear y utilizar objetos"
description: "Crear y utilizar objetos."
sidebar:
  order: 4
---

Tenemos una clase que describe automóviles, pero todavía necesitamos crearlos. **Declarar una variable y crear un objeto son operaciones distintas**. En esta página utilizamos la **versión 1** de `Automovil`, de [nuestra primera clase](/ApuntesProgramacion/guides/programacion-orientada-a-objetos/primera-clase/).

## Qué hace una expresión con new

Podemos separar la declaración de la creación para observar mejor sus responsabilidades. Este fragmento va dentro de `main` de `App`:


```java
Automovil primero;
primero = new Automovil();
System.out.println(primero.getMarca());
```


La primera línea declara una variable local de tipo `Automovil`; todavía no podemos leerla. La expresión `new Automovil()` crea un objeto y llama a su constructor sin argumentos. La asignación guarda una **referencia** a ese objeto en `primero`. La última línea llama al método del objeto y muestra `Seat`.

La variable no contiene «el coche entero»: contiene el valor de referencia que utilizamos para llegar a él. Los dibujos representan esas relaciones con flechas; no necesitamos conocer direcciones reales de memoria.

![Tres pasos: declarar la variable primero, todavía sin valor; crear el objeto con new; guardar en primero una flecha hacia ese objeto.](../../../../assets/poo/creacion-es.svg)


<aside class="java-document-note">
<p><strong>EN PALABRAS SENCILLAS</strong></p>
<p>Escribir una etiqueta vacía no fabrica un juguete. <code>new</code> crea el objeto; guardar su referencia se parece a colocar una etiqueta que nos permite encontrarlo. Podemos tener objetos sin una variable concreta que los nombre, y varias etiquetas para el mismo objeto.</p>
</aside>


## Un programa con dos objetos

Guarda esta clase en `src/App.java`, junto a `src/Automovil.java`. Es el programa completo de arranque de esta etapa:


```java title="src/App.java"
public class App {
    public static void main(String[] args) {
        Automovil primero = new Automovil();
        Automovil segundo = new Automovil();
        System.out.println(primero.getMarca());
        System.out.println(segundo.getPotencia());
        System.out.println(primero == segundo);
    }
}
```


La salida es `Seat`, `100` y `false`, cada valor en una línea. Los dos objetos tienen datos iniciales iguales, pero cada `new` crea una identidad diferente. La expresión `primero.getMarca()` combina referencia, punto y método; sus paréntesis indican una llamada, aunque no tenga argumentos.

Para ejecutarlo en VS Code, abre `App.java` y pulsa `Run` sobre `main` (o el botón de ejecutar de la parte superior). VS Code compila las dos clases y arranca el programa desde `main` en `App`; la salida aparece en el panel inferior. No ejecutes `Automovil` esperando encontrar un punto de entrada que no hemos definido.

## Errores al dar los primeros pasos

Antes de cambiar una declaración conviene leer qué falta. Si el compilador no reconoce `Automovil`, comprueba archivo, mayúsculas y que ambas clases estén en el proyecto. Si intentas `Automovil.getMarca()`, falta el objeto concreto: `getMarca` es de instancia. Si escribes `primero.marca`, el acceso falla porque el campo es privado; utiliza su consulta pública.

Por ahora nuestros objetos solo responden a consultas. En la página siguiente les pediremos que cambien su propio estado.
