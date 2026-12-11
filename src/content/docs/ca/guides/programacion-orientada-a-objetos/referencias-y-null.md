---
title: "Referències, assignació i null"
description: "Referències, assignació i null."
sidebar:
  order: 10
---

Una variable de tipus `Automovil` guarda una **referència**, no tots els atributs de l’automòbil dins de la variable. Assignar eixa referència a una altra variable no fabrica ni copia l’objecte. Esta distinció explica per què alguns canvis s’observen des de llocs diferents del programa.

## Dos noms per a un mateix objecte

Usa la versió final d’`Automovil`, la de [Membres d’instància i de classe](/ApuntesProgramacion/ca/guides/programacion-orientada-a-objetos/miembros-de-instancia-y-de-clase/), i col·loca estes instruccions dins d’`App.main`:


```java
Automovil primero = new Automovil("Seat", "Rojo", 100);
Automovil alias = primero;
alias.acelerar(20);
System.out.println(primero.getVelocidad());
System.out.println(alias == primero);
```


Només hi ha un `new`: existix un automòbil i dos variables que hi apunten. `alias.acelerar(20)` canvia eixe objecte i la consulta mitjançant `primero` mostra `20`. `==` mostra `true` perquè les dos referències identifiquen el mateix objecte.

![Les variables primero i alias apunten al mateix objecte Seat, amb velocitat 20; només hi ha un new.](../../../../../assets/poo/referencias-ca.svg)


<aside class="java-document-note">
<p><strong>EN PARAULES SENZILLES</strong></p>
<p>Dos persones poden tindre una clau del mateix garatge. Donar una còpia de la clau no construïx un garatge nou. Si una persona canvia allò que hi ha dins, l’altra veu el canvi en obrir-lo. La comparació ajuda a entendre referències; Java no copia literalment claus ni ens dona adreces de memòria per a manipular-les.</p>
</aside>


## Reassignar no canvia les altres variables

Podem fer que `alias` deixe d’assenyalar eixe objecte. Afig estes línies al fragment anterior:


```java
alias = new Automovil("Renault", 120);
alias.acelerar(5);
System.out.println(primero.getVelocidad());
System.out.println(alias.getVelocidad());
```


Ara mostra `20` i `5`. Ha canviat el valor de la variable `alias`, no la variable `primero`.

![Abans de reassignar, primero i alias apunten al Seat. Després, primero continua apuntant al Seat amb velocitat 20 i alias apunta a un Renault nou amb velocitat 5.](../../../../../assets/poo/reasignacion-ca.svg)

L’automòbil inicial continua accessible mitjançant `primero`. **Compartir un objecte no vincula permanentment les variables**.

## Què significa null

`null` expressa que una referència no assenyala cap objecte. No és un automòbil buit ni equival a velocitat zero. Este fragment deliberadament incorrecte es col·loca dins de `main` i provoca una excepció en intentar la crida:


```java
Automovil pendiente = null;
System.out.println(pendiente.getMarca());
```


L’error és `NullPointerException`. Hem de decidir què significa l’absència i comprovar-la abans d’accedir, per exemple amb `if (pendiente != null)`. Assignar `primero = null` no destruïx immediatament un objecte ni posa a `null` els altres àlies. Si cap camí accessible conserva una referència a ell, podrà ser recuperat pel recol·lector de brossa; no controlem l’instant ni necessitem cridar un destructor.

## Passar objectes com a arguments

Java també copia per valor les referències en cridar mètodes. Este mètode complet va dins d’`App`, fora de `main`, usant la versió final d’`Automovil`:


```java
static void preparar(Automovil auto) {
    auto.acelerar(10);
    auto = new Automovil("Renault", 120);
    auto.acelerar(50);
}
```


Si `main` crea un cotxe a zero, crida `preparar(coche)` i després consulta `coche.getVelocidad()`, obté `10`. La primera operació modifica l’objecte compartit; la reassignació canvia únicament el paràmetre local i les operacions posteriors afecten l’objecte nou. És el mateix principi que estudiàrem amb arrays, no «pas per referència».

![main i preparar tenen variables diferents. coche i el paràmetre auto comencen apuntant al mateix Seat, que accelera a 10. En reassignar, auto passa a apuntar a un Renault nou amb velocitat 50 i coche continua en el Seat.](../../../../../assets/poo/paso-argumentos-ca.svg)
