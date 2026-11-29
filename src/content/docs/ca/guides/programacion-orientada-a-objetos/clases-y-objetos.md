---
title: "Classes i objectes"
description: "Classes i objectes."
sidebar:
  order: 2
---

Una **classe** definix un tipus d’objectes: quina informació podran guardar i quines operacions oferiran. Un **objecte** és una instància concreta d’eixa classe durant l’execució. Podem tindre una sola declaració d’`Automovil` i crear molts automòbils amb ella.

## Estat, comportament i identitat

Per a distingir estos conceptes, pensem en dos cotxes de joguet del mateix model. Poden ser iguals per fora i continuar sent dos joguets diferents.

| Concepte | En el nostre programa |
| --- | --- |
| Estat | Els valors actuals de marca, color, potència i velocitat d’un automòbil. |
| Comportament | Les operacions que permeten consultar o canviar eixos valors. |
| Identitat | Quin objecte concret és, encara que un altre tinga exactament les mateixes dades. |

![La classe Automovil, amb vora discontínua, crea amb new dos objectes amb la mateixa marca, color i potència; la variable primero apunta al que té velocitat 30 i segundo al que té velocitat 0.](../../../../../assets/poo/modelo-ca.svg)

En els esquemes d’esta unitat, la **classe** apareix amb vora discontínua i l’etiqueta CLASSE; cada **objecte**, amb vora gruixuda i l’etiqueta OBJECTE; i cada **variable**, en una caixa grisa menuda de la qual ix una fletxa cap a l’objecte al qual fa referència. Les fletxes que ixen d’un punt (●) d’una variable o d’una casella representen referències, no adreces reals de memòria; les altres fletxes, amb etiqueta o sense (com `new`), indiquen una acció, una relació o l’ordre dels passos. El diagrama UML de la pàgina següent seguix la seua pròpia notació estàndard.


**Tindre el mateix estat no significa ser el mateix objecte.** Si creem dos automòbils rojos i n’accelerem un, l’altre no hauria d’accelerar. En canvi, dos variables poden referir-se al mateix automòbil; estudiarem eixa situació en parlar de referències.

<aside class="java-document-note">
<p><strong>EN PARAULES SENZILLES</strong></p>
<p>Dos fitxes poden descriure dos cotxes iguals: mateixa marca i color. Canviar una fitxa no canvia automàticament l’altra. Però fer una segona etiqueta per a la mateixa fitxa tampoc crea un cotxe nou. Esta diferència ens ajudarà a entendre els objectes i les seues referències.</p>
</aside>


## La classe també és un tipus

Quan escrivim `int unidades`, triem un tipus conegut del llenguatge. En declarar una classe `Automovil`, afegim un tipus que podrem utilitzar per a variables, paràmetres, resultats i arrays.

El fragment següent es col·locarà dins de `main` **quan existisca la classe `Automovil` de la pàgina següent**:


```java
Automovil primero = new Automovil();
Automovil segundo = new Automovil();
System.out.println(primero == segundo);
```


Cada `new Automovil()` crea un objecte diferent. En este exemple `==` pregunta si les referències assenyalen el mateix objecte i mostra `false`. No compara marques, colors ni tot l’estat de l’automòbil.

## Triar què representa una classe

Una classe útil respon a una necessitat del programa. Per a una flota pot interessar-nos la potència; per a reservar un vehicle, la disponibilitat. No hem de guardar tots els detalls del món real ni col·locar totes les tasques en una única classe.

Mantindrem `Automovil` per a l’estat i les seues regles, `App` per a arrancar i coordinar la demostració, i `AutomovilTest` per a comprovar el comportament. Esta separació evita barrejar preguntes a l’usuari, impressions i regles del model.

L’error més freqüent en començar és confondre el nom del tipus amb el d’una variable: `Automovil` és la classe; `primero` és una referència que utilitzem per a accedir a un objecte. Els noms de classe comencen en majúscula i els de variables i mètodes en minúscula.
