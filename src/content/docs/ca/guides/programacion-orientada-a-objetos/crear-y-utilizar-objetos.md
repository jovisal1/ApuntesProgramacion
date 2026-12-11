---
title: "Crear i utilitzar objectes"
description: "Crear i utilitzar objectes."
sidebar:
  order: 5
---

Tenim una classe que descriu automòbils, però encara necessitem crear-los. **Declarar una variable i crear un objecte són operacions diferents**. En esta pàgina utilitzem la **versió 1** d’`Automovil`, de [la nostra primera classe](/ApuntesProgramacion/ca/guides/programacion-orientada-a-objetos/primera-clase/).

## Què fa una expressió amb new

Podem separar la declaració de la creació per a observar millor les seues responsabilitats. Este fragment va dins de `main` d’`App`:


```java
Automovil primero;
primero = new Automovil();
System.out.println(primero.getMarca());
```


La primera línia declara una variable local de tipus `Automovil`; encara no podem llegir-la. L’expressió `new Automovil()` crea un objecte i crida el seu constructor sense arguments. L’assignació guarda una **referència** a eixe objecte en `primero`. L’última línia crida el mètode de l’objecte i mostra `Seat`.

La variable no conté «el cotxe sencer»: conté el valor de referència que utilitzem per a arribar-hi. Els dibuixos representen eixes relacions amb fletxes; no necessitem conéixer adreces reals de memòria.

![Tres passos: declarar la variable primero, encara sense valor; crear l’objecte amb new; guardar en primero una fletxa cap a eixe objecte.](../../../../../assets/poo/creacion-ca.svg)


<aside class="java-document-note">
<p><strong>EN PARAULES SENZILLES</strong></p>
<p>Escriure una etiqueta buida no fabrica un joguet. <code>new</code> crea l’objecte; guardar la seua referència s’assembla a col·locar una etiqueta que ens permet trobar-lo. Podem tindre objectes sense una variable concreta que els anomene, i diverses etiquetes per al mateix objecte.</p>
</aside>


## Un programa amb dos objectes

Guarda esta classe en `src/App.java`, al costat de `src/Automovil.java`. És el programa complet d’arrancada d’esta etapa:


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


L’eixida és `Seat`, `100` i `false`, cada valor en una línia. Els dos objectes tenen dades inicials iguals, però cada `new` crea una identitat diferent. L’expressió `primero.getMarca()` combina referència, punt i mètode; els parèntesis indiquen una crida, encara que no tinga arguments.

Per a executar-lo en VS Code, obri `App.java` i prem `Run` sobre `main` (o el botó d’executar de la part superior). VS Code compila les dos classes i arranca el programa des de `main` en `App`; l’eixida apareix en el panell inferior. No executes `Automovil` esperant trobar un punt d’entrada que no hem definit.

## Errors en fer els primers passos

Abans de canviar una declaració convé llegir què falta. Si el compilador no reconeix `Automovil`, comprova fitxer, majúscules i que les dos classes estiguen en el projecte. Si intentes `Automovil.getMarca()`, falta l’objecte concret: `getMarca` és d’instància. Si escrius `primero.marca`, l’accés falla perquè el camp és privat; utilitza la seua consulta pública.

De moment els nostres objectes només responen a consultes. En la pàgina següent els demanarem que canvien el seu propi estat.
