---
title: "Arrays d’objectes"
description: "Arrays d’objectes."
sidebar:
  order: 10
---

Un array pot guardar referències a objectes d’una classe creada per nosaltres. En lloc de mantindre `auto1`, `auto2` i moltes variables soltes, utilitzarem una **flota**. L’array organitza referències; no crea per si mateix tots els automòbils.

## Crear les caselles i crear els seus objectes

Usem la versió final d’`Automovil`. Este fragment va dins d’`App.main`:


```java
Automovil[] flota = new Automovil[3];
flota[0] = new Automovil("Seat", "Rojo", 100);
flota[1] = new Automovil("Renault", 120);
```


La primera línia crea un array amb tres posicions inicialitzades a `null`. Les dos següents construïxen dos automòbils i guarden les seues referències en les posicions 0 i 1. La posició 2 continua buida; `flota.length` continua valent 3, no 2.

![La variable flota apunta a un array de tres caselles: la 0 apunta al Seat, la 1 al Renault i la 2 conté null.](../../../../../assets/poo/array-ca.svg)


<aside class="java-document-note">
<p><strong>EN PARAULES SENZILLES</strong></p>
<p>Dibuixar tres places d’aparcament no fabrica tres cotxes. L’array s’assembla a les places numerades; cada referència indica quin cotxe podem trobar des d’una plaça. Una plaça sense referència no és un cotxe amb totes les seues dades a zero.</p>
</aside>


Si coneixem els objectes inicials, també podem escriure l’array així; és una **alternativa** al fragment anterior, no una segona declaració en el mateix àmbit:


```java
Automovil[] flota = {
    new Automovil("Seat", "Rojo", 100),
    new Automovil("Renault", 120)
};
```


Ara la longitud és 2 i les dos posicions contenen referències no nul·les. Cada expressió `new` continua sent necessària per a crear el seu automòbil.

## Recórrer i comprovar posicions buides

Per a recórrer el primer array de tres places, no hem de cridar mètodes sobre la tercera posició sense comprovar-la. El fragment següent continua aquell exemple:


```java
for (Automovil auto : flota) {
    if (auto != null) {
        System.out.println(auto.getMarca());
    }
}
```


`auto` rep una còpia de la referència de cada casella en cada volta. No és un automòbil nou. El programa mostra `Seat` i `Renault`; la tercera volta no entra en l’`if`. Si es necessita l’índex per a substituir una posició, utilitza un `for` amb comptador.

## Modificar l’objecte o canviar una casella

Estes dos operacions tenen efectes diferents; el tipus de bucle no elimina la diferència entre objecte i referència:


```java
for (Automovil auto : flota) {
    if (auto != null) auto.acelerar(10);
}
flota[0] = new Automovil("Ford", 90);
```


Les crides canvien els automòbils existents. L’última assignació canvia la referència de la casella zero. Si una altra variable apuntava al Seat anterior, continuarà apuntant-hi. En canvi, escriure `auto = new Automovil()` dins del `for-each` només reassigna la variable local de la volta, no substituïx la casella de l’array.

Podem guardar dos vegades la mateixa referència en un array. Per això dos caselles ocupades no garantixen dos automòbils diferents: per a raonar correctament, compta les creacions i seguix les fletxes, no sols els noms.
