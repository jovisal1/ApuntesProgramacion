---
title: "Diagrames de classes UML"
description: "Com llegir i dibuixar una classe en UML i com representar un atribut el tipus del qual és una altra classe."
sidebar:
  order: 4
---

Abans d’escriure una classe, o per a explicar a una altra persona com està organitzat un programa, convé veure-la d’un colp d’ull. **UML** (*Unified Modeling Language*, llenguatge unificat de modelatge) és una notació gràfica estàndard per a descriure programes orientats a objectes. El seu **diagrama de classes** mostra quines classes hi ha, quines dades i operacions té cadascuna i com es relacionen entre si. En la pàgina anterior llegírem un primer diagrama; ara aprendrem a dibuixar una classe completa i a representar una classe amb un atribut el tipus del qual és una altra classe.

## Els tres compartiments d’una classe

Una classe es dibuixa com una caixa dividida en tres parts, de dalt a baix:

1. El **nom** de la classe, en negreta i centrat.
2. Els **atributs**: les dades que guardarà cada objecte.
3. Les **operacions**: els mètodes que li podrem demanar.

![Classe Automovil en UML amb tres compartiments: nom; atributs privats marca, color, potencia i velocidad; i operacions públiques getMarca(): String, getVelocidad(): int i acelerar(incremento: int): void. Davall es desglossen les línies «− velocidad: int» i «+ acelerar(incremento: int): void» en visibilitat, nom, paràmetres i tipus.](../../../../../assets/poo/uml-partes-ca.svg)

El diagrama mostra només alguns membres: omet `getColor()` i `getPotencia()` i ja inclou `velocidad` i `acelerar`, que afegirem a la classe en la pàgina de mètodes d’instància. Així veiem com es dibuixa una operació amb paràmetres. Un diagrama de classes descriu l’**estructura**: no mostra valors concrets ni l’ordre en què s’executen les instruccions.

## Com s’escriu cada membre

Cada línia comença per un símbol de **visibilitat**: `-` (o `−`) significa privat i `+`, públic. Hi ha altres símbols que no necessitarem en esta unitat. Després va el nom i, **després de dos punts, el tipus**: l’ordre és el contrari del de Java. Les operacions afigen entre parèntesis els seus paràmetres, també amb el format `nom: tipus`, i acaben amb el tipus de retorn.

| Diagrama UML | Codi Java |
| --- | --- |
| `- marca: String` | `private String marca;` |
| `- velocidad: int` | `private int velocidad;` |
| `+ getMarca(): String` | `public String getMarca()` |
| `+ acelerar(incremento: int): void` | `public void acelerar(int incremento)` |

UML no copia la sintaxi de Java: no escriu claus, `return` ni punt i coma, i no detalla què fa cada mètode per dins. Per això el mateix diagrama servix per a explicar un disseny abans de programar-lo o per a resumir una classe ja escrita. Quan estudiem constructors i membres `static`, veurem també com es representen.

<aside class="java-document-note">
<p><strong>EN PARAULES SENZILLES</strong></p>
<p>Un diagrama de classes és com el plànol d’un habitatge: indica quines habitacions hi ha i com es comuniquen, però no mostra els mobles que tindrà cada pis construït. Els esquemes d’objectes d’esta unitat, amb fletxes i valors, són les fotografies d’eixos pisos ja moblats.</p>
</aside>

Els diagrames UML seguixen la seua pròpia notació estàndard: caixes de vora contínua amb tres compartiments. Són diferents dels esquemes d’objectes i referències d’esta unitat, que usen les etiquetes CLASSE, OBJECTE i VARIABLE.

## Una classe amb un atribut d’una altra classe

El tipus d’un atribut no ha de ser per força `int` o `String`: pot ser una classe que hem escrit nosaltres. Suposem que la nostra aplicació també necessita representar qui conduïx. Cada **conductor** té un nom i pot tindre assignat un automòbil. Esta classe completa va en `src/Conductor.java`, en el mateix projecte que la versió 1 d’`Automovil`:


```java title="src/Conductor.java"
public class Conductor {
    private String nombre;
    private Automovil coche;

    public String getNombre() { return nombre; }
    public Automovil getCoche() { return coche; }
}
```


L’atribut `coche` és de tipus `Automovil`, igual que `nombre` és de tipus `String`. Encara no li donem cap valor. En la pàgina següent aprendrem a crear automòbils amb `new`; per a guardar-ne un en `coche`, la classe necessitaria a més un constructor o un mètode que el reba. Mentrestant, el conductor **no té cotxe assignat**; en «Referències, assignació i null» veurem com representa Java eixa absència.

Hi ha dues maneres de dibuixar este atribut en UML. La més directa és escriure’l dins de la caixa, com qualsevol altre:

![Classe Conductor en UML amb els atributs privats nombre: String i coche: Automovil, i les operacions getNombre(): String i getCoche(): Automovil.](../../../../../assets/poo/uml-conductor-ca.svg)

Quan les dues classes apareixen en el mateix diagrama, és més clar dibuixar una **associació**: una línia que unix `Conductor` amb `Automovil`. L’atribut deixa d’escriure’s dins de la caixa i el seu nom passa a la línia. D’`Automovil` mostrem només alguns membres:

![Conductor s’unix amb una línia acabada en fletxa a Automovil. Al costat d’Automovil apareixen el rol − coche i la multiplicitat 0..1.](../../../../../assets/poo/uml-asociacion-ca.svg)

Cada element de la línia respon a una pregunta:

- **Rol** (`- coche`): quin nom i quina visibilitat té l’atribut. S’escriu al costat de la classe a la qual apunta.
- **Multiplicitat** (`0..1`): quants automòbils pot tindre cada conductor. Ací, cap o un.
- **Fletxa**: qui coneix qui. `Conductor` guarda el seu cotxe; en este diagrama, `Automovil` no té cap atribut que guarde el seu conductor.

| Multiplicitat | Significat |
| --- | --- |
| `1` | Exactament un. |
| `0..1` | Cap o un. |
| `*` o `0..*` | Cap, un o diversos. |

Si cada conductor haguera de tindre sempre un cotxe, escriuríem `1`. Si un objecte poguera guardar diversos automòbils, per exemple en un array, escriuríem `*`.

`Conductor` no conté una còpia de la marca, el color o la potència de l’automòbil. El seu atribut permet arribar a un objecte `Automovil` que existix per separat i que es podria compartir amb altres parts del programa. Veurem este comportament amb detall en «Referències, assignació i null».

## Errors freqüents

Un error habitual és escriure l’atribut dins de la caixa i, a més, dibuixar l’associació: el diagrama semblaria indicar dos atributs diferents. Tria una de les dues formes. També és freqüent escriure els tipus a l’estil de Java, com `String nombre`; en UML el tipus va darrere del nom i dels dos punts. Finalment, la multiplicitat s’escriu en l’extrem de la classe que es compta: `0..1` al costat d’`Automovil` respon a quants automòbils té un conductor, no a quants conductors té un automòbil.

En la pàgina següent passarem del plànol als objectes: crearem automòbils a partir de la classe i els demanarem informació.
