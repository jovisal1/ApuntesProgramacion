---
title: "Programació orientada a objectes: classes i objectes"
description: "Programació orientada a objectes: classes i objectes."
sidebar:
  order: 1
---

La **programació orientada a objectes (POO)** és una manera d’organitzar un programa al voltant d’**objectes**: elements de programari que reunixen informació i operacions relacionades amb ella. Esta manera de plantejar i construir programes s’anomena **paradigma de programació**. La pregunta inicial deixa de ser només «quines instruccions necessite executar?» i passa a incloure «quins elements necessita el meu programa, quina informació manté cadascun i què pot fer?».

Un objecte no ha de ser necessàriament una cosa física. Pot representar un reproductor de música, una reserva, una partida o un compte d’usuari. L’important és que tinga una responsabilitat comprensible dins del programa. La POO no consistix simplement a posar codi dins de fitxers amb `class`: consistix a dissenyar com es repartixen les dades i el treball entre eixos objectes.

Esta unitat treballa **RA2**, en reconéixer els fonaments de la POO i utilitzar objectes, mètodes i constructors, i una part de **RA4**, en definir classes amb atributs, mètodes, constructors i control de l’accés. També reprenem els membres estàtics. **L’herència i el polimorfisme s’estudiaran en unitats posteriors**: esta introducció no completa tot el RA4. Reforcem **RA3** en comprovar el comportament i corregir errors, i **RA6** en organitzar referències a objectes en arrays.

## Entendre un objecte abans d’escriure una classe

Pensem en el reproductor de música d’una aplicació. En un moment concret té una cançó seleccionada, un volum i una situació de reproducció o pausa. A més, oferix operacions com reproduir, pausar i pujar el volum. Estes dos parts ens permeten introduir els conceptes fonamentals:

| Part de l’objecte | Què significa | En el reproductor |
| --- | --- | --- |
| **Estat** | La informació que manté l’objecte en un moment determinat. | Cançó seleccionada, volum 10 i reproducció en pausa. |
| **Comportament** | Les operacions que oferix i les regles que seguixen. | Reproduir, pausar o augmentar el volum sense superar el seu màxim. |

Si demanem pujar el volum en cinc unitats, una operació utilitza l’estat anterior i pot canviar-lo de 10 a 15. Consultar el volum permet conéixer-lo sense modificar-lo. Dos reproductors poden tindre cançons i volums diferents: cada objecte manté el seu estat.

<aside class="java-document-note">
<p><strong>EN PARAULES SENZILLES</strong></p>
<p>Pensa en un reproductor amb els seus botons i la seua pantalla. La pantalla ens ajuda a conéixer el seu estat; els botons permeten sol·licitar accions. No necessitem manipular els seus circuits per a demanar que puge el volum. En POO, un objecte reunix les dades que necessita i oferix operacions per a utilitzar-les. La comparació ajuda a entendre l’organització, encara que els objectes del programa no tinguen botons físics.</p>
</aside>

![Un objecte reunix estat i comportament](../../../../assets/poo/concepto-poo-ca.svg)

Les operacions s’implementen mitjançant **mètodes**, que ja hem aprés a escriure. Les dades que cada objecte conserva es representen amb **atributs**. No desapareixen els càlculs, les condicions ni els bucles: continuem utilitzant-los dins de les operacions.

## Què canvia en la nostra manera d’organitzar el programa

Fins ara hem practicat mètodes estàtics que reben dades i produïxen resultats. Amb POO també podem crear objectes que conserven informació entre crides i demanar-los que realitzen tasques amb ella. Esta organització resulta útil quan diverses operacions han de treballar sobre un mateix estat i respectar les seues regles.

Per exemple, reproduir i pausar afecten el mateix reproductor. Si les seues dades estigueren repartides sense una organització clara, seria més fàcil modificar el volum d’un i la cançó d’un altre per equivocació. Reunir dades i operacions ens ajuda a repartir responsabilitats, entendre cada part i provar el seu comportament. No garantix per si sol un bon disseny: haurem de triar què representa cada objecte i quines tasques li corresponen.

**Abstraure** consistix a seleccionar els detalls necessaris per al problema. El programa del reproductor pot necessitar el títol de la cançó sense simular els circuits d’un altaveu. Com ocorre amb un mapa, ometem detalls per a centrar-nos en allò que volem resoldre.

## De la idea a la nostra primera classe

Una **classe** descriu com seran els objectes d’un tipus: quina informació podran mantindre i quines operacions oferiran. A partir d’eixa descripció podrem crear objectes concrets. Desenvoluparem esta diferència en la pàgina següent; primer necessitàvem entendre per a què volem eixos objectes.

El nostre exemple conductor serà una flota menuda. Cada automòbil mantindrà la seua marca, el seu color, la seua potència i la seua velocitat, i tindrà operacions per a consultar dades, accelerar o frenar. Així aplicarem les idees anteriors a un mateix exemple que construirem pas a pas.

![La classe Automovil crea amb new dos objectes amb la mateixa marca, color i potència; la variable primero apunta al que té velocitat 30 i segundo al que té velocitat 0.](../../../../assets/poo/modelo-ca.svg)

## Un aprenentatge que es construïx per etapes

Partim de variables, condicions, arrays, [mètodes](/ApuntesProgramacion/ca/guides/funciones-en-java/) i [proves amb JUnit](/ApuntesProgramacion/ca/guides/testing-con-junit/). Primer distingirem classes d’objectes, construirem una classe menuda i aprendrem a dibuixar-la en un diagrama de classes UML. Després incorporarem comportament, constructors, encapsulació, membres de classe i referències; acabarem amb una flota i les seues proves.

Els exemples usen **VS Code sense Maven ni Gradle**, amb classes públiques en fitxers del mateix nom i el `main` tradicional. Cada programa complet indica els seus fitxers. Els fragments identifiquen la classe o el mètode on es col·loquen. `Automovil` creixerà per versions: **versió 1**, 2, 3, 4 i **final**. El títol de cada fitxer complet indica la seua versió i les línies ressaltades mostren què canvia respecte a l’anterior. Cada versió substituïx la prèvia: **no copies diverses versions d’`Automovil` dins del mateix projecte**.

L’objectiu és que pugues explicar quin objecte rep una crida, quines dades consulta o canvia i quina promesa complix. Saber escriure `new` és només el començament; raonar sobre l’estat i verificar-lo serà el que ens permetrà detectar errors.
