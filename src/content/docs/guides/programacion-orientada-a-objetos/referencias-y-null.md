---
title: "Referencias, asignación y null"
description: "Referencias, asignación y null."
sidebar:
  order: 10
---

Una variable de tipo `Automovil` guarda una **referencia**, no todos los atributos del automóvil dentro de la variable. Asignar esa referencia a otra variable no fabrica ni copia el objeto. Esta distinción explica por qué algunos cambios se observan desde lugares diferentes del programa.

## Dos nombres para un mismo objeto

Usa la versión final de `Automovil`, la de [Miembros de instancia y de clase](/ApuntesProgramacion/guides/programacion-orientada-a-objetos/miembros-de-instancia-y-de-clase/), y coloca estas instrucciones dentro de `App.main`:


```java
Automovil primero = new Automovil("Seat", "Rojo", 100);
Automovil alias = primero;
alias.acelerar(20);
System.out.println(primero.getVelocidad());
System.out.println(alias == primero);
```


Solo hay un `new`: existe un automóvil y dos variables que apuntan a él. `alias.acelerar(20)` cambia ese objeto y la consulta mediante `primero` muestra `20`. `==` muestra `true` porque ambas referencias identifican el mismo objeto.

![Las variables primero y alias apuntan al mismo objeto Seat, con velocidad 20; solo hay un new.](../../../../assets/poo/referencias-es.svg)


<aside class="java-document-note">
<p><strong>EN PALABRAS SENCILLAS</strong></p>
<p>Dos personas pueden tener una llave del mismo garaje. Dar una copia de la llave no construye un garaje nuevo. Si una persona cambia lo que hay dentro, la otra ve el cambio al abrirlo. La comparación ayuda a entender referencias; Java no copia literalmente llaves ni nos da direcciones de memoria para manipularlas.</p>
</aside>


## Reasignar no cambia las otras variables

Podemos hacer que `alias` deje de señalar ese objeto. Añade estas líneas al fragmento anterior:


```java
alias = new Automovil("Renault", 120);
alias.acelerar(5);
System.out.println(primero.getVelocidad());
System.out.println(alias.getVelocidad());
```


Ahora muestra `20` y `5`. Cambió el valor de la variable `alias`, no la variable `primero`.

![Antes de reasignar, primero y alias apuntan al Seat. Después, primero sigue apuntando al Seat con velocidad 20 y alias apunta a un Renault nuevo con velocidad 5.](../../../../assets/poo/reasignacion-es.svg)

El automóvil inicial sigue accesible mediante `primero`. **Compartir un objeto no vincula permanentemente las variables**.

## Qué significa null

`null` expresa que una referencia no señala ningún objeto. No es un automóvil vacío ni equivale a velocidad cero. Este fragmento deliberadamente incorrecto se coloca dentro de `main` y provoca una excepción al intentar la llamada:


```java
Automovil pendiente = null;
System.out.println(pendiente.getMarca());
```


El error es `NullPointerException`. Debemos decidir qué significa la ausencia y comprobarla antes de acceder, por ejemplo con `if (pendiente != null)`. Asignar `primero = null` no destruye inmediatamente un objeto ni pone a `null` los otros alias. Si ningún camino accesible conserva una referencia a él, podrá ser recuperado por el recolector de basura; no controlamos el instante ni necesitamos llamar a un destructor.

## Pasar objetos como argumentos

Java también copia por valor las referencias al llamar métodos. Este método completo va dentro de `App`, fuera de `main`, usando la versión final de `Automovil`:


```java
static void preparar(Automovil auto) {
    auto.acelerar(10);
    auto = new Automovil("Renault", 120);
    auto.acelerar(50);
}
```


Si `main` crea un coche a cero, llama a `preparar(coche)` y luego consulta `coche.getVelocidad()`, obtiene `10`. La primera operación modifica el objeto compartido; la reasignación cambia únicamente el parámetro local y las operaciones posteriores afectan al objeto nuevo. Es el mismo principio que estudiamos con arrays, no «paso por referencia».

![main y preparar tienen variables distintas. coche y el parámetro auto empiezan apuntando al mismo Seat, que acelera a 10. Al reasignar, auto pasa a apuntar a un Renault nuevo con velocidad 50 y coche sigue en el Seat.](../../../../assets/poo/paso-argumentos-es.svg)
