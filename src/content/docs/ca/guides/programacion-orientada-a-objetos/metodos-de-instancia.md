---
title: "Mètodes d’instància"
description: "Mètodes d’instància."
sidebar:
  order: 5
---

Un **mètode d’instància** s’executa sobre un objecte concret. A més d’utilitzar paràmetres i variables locals, pot consultar o modificar els atributs d’eixe objecte. La crida respon a dos preguntes: quina operació volem i **a quin objecte li la demanem**.

## Una consulta i una modificació

Partim de la versió 1 i afegim velocitat. Substituïx `Automovil.java` per esta **versió 2** completa; les línies ressaltades són les noves:


```java title="src/Automovil.java · versió 2: velocitat" ins={5,10,12-14}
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


`getVelocidad()` consulta una dada i la retorna sense canviar-la. `acelerar(int incremento)` rep un enter i augmenta l’atribut `velocidad`; el seu retorn és `void` perquè esta versió no entrega un resultat. La velocitat inicial és zero pel valor predeterminat dels camps `int`.

Esta és una **versió provisional**: només la cridarem amb increments positius menuts. Encara permet velocitats que no volem admetre. En encapsulació canviarem el seu retorn a `boolean` per a rebutjar sol·licituds invàlides.

## Seguir dos crides al mateix objecte

Col·loca este fragment dins de `main` en `App`, al costat de la classe d’esta pàgina:


```java
Automovil primero = new Automovil();
Automovil segundo = new Automovil();
primero.acelerar(20);
primero.acelerar(10);
System.out.println(primero.getVelocidad());
System.out.println(segundo.getVelocidad());
```


El programa mostra `30` i `0`. En la primera crida, el paràmetre `incremento` val 20 i la velocitat del primer automòbil canvia de 0 a 20. En la segona crida es crea un altre paràmetre, ara amb 10, però l’**atribut conserva** 20 i acaba en 30. El segon automòbil no rep cap d’eixes crides.

![Taula de traça: incremento val 20 i després 10 en cada crida, mentre la velocitat de primero passa de 0 a 20 i de 20 a 30; segundo continua en 0.](../../../../../assets/poo/estado-ca.svg)


<aside class="java-document-note">
<p><strong>EN PARAULES SENZILLES</strong></p>
<p>Cada cotxe de joguet té el seu marcador. Prémer dos vegades el botó d’un cotxe canvia eixe marcador, no el de tots els cotxes. El paràmetre és la quantitat que demanem en una pulsació; l’atribut és el valor que roman entre pulsacions.</p>
</aside>


## Triar on guardar una dada

Si declaràrem `int velocidad = 0;` dins d’`acelerar`, crearíem una variable local nova en cada crida. El seu nom ocultaria l’atribut i els canvis es perdrien en acabar el mètode. La informació que ha de mantindre’s entre operacions pertany a l’estat de l’objecte.

Tampoc necessitem passar el mateix automòbil com a paràmetre de tots els seus mètodes: en `primero.acelerar(20)`, `primero` ja identifica el receptor. En la pàgina de constructors posarem nom a eixa referència implícita: `this`.

Separar càlcul i eixida continua sent útil. `getVelocidad()` retorna la dada; `App` decidix mostrar-la i JUnit podrà comparar-la sense llegir la consola. Un mètode no ha d’imprimir per costum cada vegada que consulta o modifica alguna cosa.

Tots els automòbils continuen naixent com un Seat roig de potència 100. En la pàgina de constructors aprendrem a triar eixes dades en el moment de crear cada objecte.
