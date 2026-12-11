---
title: "Constructors i this"
description: "Constructors i this."
sidebar:
  order: 7
---

Un **constructor** inicialitza un objecte en crear-lo. Permet que `new Automovil("Seat", "Rojo", 100)` prepare les seues dades des del principi, en lloc d’obligar-nos a completar diverses assignacions després. No és un mètode ordinari ni declara un tipus de retorn.

## Inicialitzar amb paràmetres

Substituïx la versió 2 per esta **versió 3** completa. Les línies ressaltades són les que canvien: els tres constructors nous i els atributs, que ja no porten un valor escrit en la seua declaració perquè ara el reben en crear l’objecte. `acelerar` es conserva igual. En esta etapa suposem marca i color no nuls ni buits i potència positiva; en la pàgina d’encapsulació incorporarem la seua comprovació.


```java title="src/Automovil.java · versió 3: constructors" ins={2-4,7-20}
public class Automovil {
    private String marca;
    private String color;
    private int potencia;
    private int velocidad;

    public Automovil(String marca, String color, int potencia) {
        this.marca = marca;
        this.color = color;
        this.potencia = potencia;
        this.velocidad = 0;
    }

    public Automovil(String marca, int potencia) {
        this(marca, "Blanco", potencia);
    }

    public Automovil() {
        this("Sense especificar", "Blanco", 100);
    }

    public String getMarca() { return marca; }
    public String getColor() { return color; }
    public int getPotencia() { return potencia; }
    public int getVelocidad() { return velocidad; }

    public void acelerar(int incremento) {
        velocidad += incremento;
    }
}
```


El constructor té el mateix nom que la classe. **No porta `void`, `int` ni `Automovil` davant del nom**. L’expressió amb `new` produïx la referència; no hi ha un tipus de retorn implícit del constructor que hàgem d’escriure.

`this` és la **referència a l’objecte actual**, no a la classe. En `this.marca = marca`, l’esquerra identifica l’atribut d’eixe objecte i la dreta el paràmetre rebut. Escriure només `marca = marca` assignaria el paràmetre a si mateix: l’atribut conservaria el seu valor anterior.

![Els arguments de la crida arriben als paràmetres del constructor, que només existixen durant el constructor; this.x = x copia cada valor en l’atribut de l’objecte creat.](../../../../../assets/poo/constructor-ca.svg)


<aside class="java-document-note">
<p><strong>EN PARAULES SENZILLES</strong></p>
<p>En preparar una fitxa nova, el formulari té un buit «marca» i rebem una resposta també anomenada «marca». <code>this.marca</code> assenyala el buit de la fitxa que estem omplint; <code>marca</code> és la resposta que guardarem.</p>
</aside>


## Sobrecarregar i reutilitzar la inicialització

Els tres constructors d’esta classe admeten arguments diferents. El de dos paràmetres aporta el color `Blanco`; el de zero proporciona tots els valors inicials. `this(...)` crida un altre constructor **de la mateixa classe**, mentre que `this.marca` accedix a un atribut de l’objecte.

En estos exemples col·loquem `this(...)` al principi del constructor, una forma compatible amb les versions de Java que usem en el curs. Així centralitzem les assignacions i evitem que cada constructor inicialitze d’una manera diferent. No necessitem estudiar ací altres possibilitats de versions recents.

Amb esta classe, el fragment següent dins d’`App.main` mostra `Rojo`, `Blanco` i `100`:


```java
Automovil primero = new Automovil("Seat", "Rojo", 100);
Automovil segundo = new Automovil("Renault", 120);
Automovil tercero = new Automovil();
System.out.println(primero.getColor());
System.out.println(segundo.getColor());
System.out.println(tercero.getPotencia());
```


## Els constructors en el diagrama UML

En un diagrama de classes, els constructors s’escriuen en el compartiment d’operacions, normalment al principi. Porten el nom de la classe i els seus paràmetres, però **no tenen tipus de retorn**, igual que en Java. Així queda la versió 3:

![Classe Automovil de la versió 3 en UML. En el compartiment d’operacions apareixen primer tres constructors amb el nom de la classe i sense tipus de retorn: Automovil(marca: String, color: String, potencia: int), Automovil(marca: String, potencia: int) i Automovil(). Després, getMarca(): String, getVelocidad(): int i acelerar(incremento: int): void.](../../../../../assets/poo/uml-constructor-ca.svg)

Els tres constructors compartixen nom i es distingixen pels seus paràmetres, igual que en el codi. Per a estalviar espai, el diagrama només mostra `getMarca()` i `getVelocidad()` entre les consultes.


## Quan existix el constructor predeterminat

El compilador proporciona un constructor sense arguments **només si no hem declarat cap constructor**. Per això funcionava `new Automovil()` en les versions 1 i 2. Si ara deixàrem únicament el constructor de tres arguments, eixa crida deixaria de compilar.

Un constructor sense arguments escrit per nosaltres no és el constructor predeterminat generat pel compilador, encara que els dos s’invoquen amb parèntesis buits. Afegir `void` per error crearia un mètode ordinari amb un nom confús; no inicialitzaria automàticament l’objecte durant `new`.
