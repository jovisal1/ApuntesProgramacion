---
title: "La nostra primera classe"
description: "La nostra primera classe."
sidebar:
  order: 3
---

Definirem la **versió 1** d’`Automovil`. De moment tots els objectes comencen amb les mateixes dades; més avant triarem eixes dades mitjançant constructors. El propòsit ara és reconéixer **atributs i mètodes dins d’una classe**.

## Declarar el tipus i els seus membres

Guarda este fitxer complet dins d’una carpeta de projecte Java oberta en VS Code. El títol del bloc indica la seua ruta, `src/Automovil.java`, i la seua versió:


```java title="src/Automovil.java · versió 1: dades fixes"
public class Automovil {
    private String marca = "Seat";
    private String color = "Rojo";
    private int potencia = 100;

    public String getMarca() { return marca; }
    public String getColor() { return color; }
    public int getPotencia() { return potencia; }
}
```


`public class Automovil` declara una classe accessible des d’altres classes. En este projecte cada classe pública es guarda en un fitxer amb el seu mateix nom, respectant les majúscules. Les claus exteriors delimiten la classe; les seues declaracions interiors són els seus **membres**.

Els **atributs**, també anomenats camps, guarden informació. `marca` i `color` són de tipus `String`; `potencia` és un enter. `private` impedix que `App` els modifique directament: les dades es consulten amb els mètodes públics `getMarca()`, `getColor()` i `getPotencia()`.

Cada mètode comença amb `public`, indica el seu tipus de retorn i acaba retornant l’atribut corresponent. No porta `static`: consultarà les dades de l’objecte que reba la crida. No hem escrit `main` perquè esta classe representa automòbils, no l’arrancada de l’aplicació.

## Llegir un diagrama de classe

Podem visualitzar l’estructura sense llegir totes les instruccions. Un diagrama de classe UML separa nom, atributs i operacions; ací mostrem només els membres d’esta primera versió.

![Automovil amb tres atributs privats i tres consultes públiques.](../../../../../assets/poo/clase-ca.svg)


El símbol `-` indica accés privat i `+`, públic. `marca: String` descriu el tipus de l’atribut; `getMarca(): String` descriu un mètode i el tipus del seu resultat. El dibuix és un mapa de l’estructura, no codi que Java execute. En la pàgina següent aprendrem a llegir i dibuixar estos diagrames amb més detall.

<aside class="java-document-note">
<p><strong>EN PARAULES SENZILLES</strong></p>
<p>El diagrama s’assembla a la fitxa tècnica d’un joguet: enumera les característiques que guardarem i els botons que podrem usar. No conta encara quins valors té cada cotxe concret.</p>
</aside>


## Atributs davant de variables locals

Un atribut es declara dins de la classe i fora dels mètodes. Un paràmetre o una variable local pertany a una crida o a un bloc. No són intercanviables: l’automòbil necessita conservar el seu color entre crides, per la qual cosa eixa dada és un atribut.

Els camps d’instància tenen valors inicials predeterminats si no els indiquem: els `int` comencen en `0`, els `boolean` en `false` i les referències en `null`. Les variables locals **no** reben automàticament un valor que puguem llegir: cal assignar-les abans d’usar-les. En la nostra primera classe hem escrit els valors perquè l’estat inicial siga explícit.

Esta classe compila encara que no tinga `main`. Per a observar-la executarem `App`, que serà qui cree els objectes i consulte les seues dades. No hem d’afegir `static` a tots els membres per a solucionar un error de crida: primer cal identificar quin objecte necessitem.

Amb esta versió, tots els automòbils que creem seran un Seat roig de potència 100. Eixa limitació és intencionada: més avant, els constructors ens permetran triar les dades de cada automòbil en crear-lo.
