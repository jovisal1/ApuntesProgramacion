---
title: "Encapsulació i accés"
description: "Encapsulació i accés."
sidebar:
  order: 8
---

**Encapsular** consistix a reunir l’estat i les seues operacions i controlar com s’utilitza eixe estat. Haver escrit `private` és un primer pas, però no és suficient si després oferim un mètode que permet qualsevol canvi sense respectar les regles de l’objecte. En esta pàgina construirem la **versió 4** d’`Automovil`: la mateixa classe dels constructors, ara amb regles que protegixen el seu estat.

## Fixar el contracte abans de programar

El nostre automòbil didàctic ha de mantindre una velocitat entre **0 i 200**, els dos inclosos. No representa una recomanació de circulació: és una regla del model per a practicar validacions i límits.

Abans d’escriure codi acordem el **contracte** de la classe: quines peticions accepta cada operació, què respon i com queda l’estat després. Esta taula serà la nostra guia en esta pàgina i, més avant, en les proves amb JUnit:

| Operació | Comportament acordat |
| --- | --- |
| Construcció | Rebutja dades inicials invàlides mitjançant `IllegalArgumentException`. |
| `acelerar` | Accepta un increment positiu que càpia; si no, retorna `false` sense canviar l’estat. |
| `frenar` | Rebutja quantitats no positives. Si la quantitat arriba o supera la velocitat, deixa el cotxe a zero. |
| `setColor` | Rebutja `null`, buit o només espais; conserva el valor anterior. |
| Consultes | Retornen dades sense modificar l’objecte. |

## Accelerar sense superar el límit

Este mètode **reemplaça** la versió `void` d’`acelerar`, dins d’`Automovil`. Encara usa el límit literal; en la pàgina següent li donarem nom amb una constant:


```java
public boolean acelerar(int incremento) {
    if (incremento <= 0 || incremento > 200 - velocidad) {
        return false;
    }
    velocidad += incremento;
    return true;
}
```


Ara el `boolean` informa de si s’ha acceptat la petició i l’atribut conserva el resultat. Amb velocitat 190, demanar 10 retorna `true` i arriba a 200; demanar 11 retorna `false` i manté 190. La condició compara l’increment amb el marge disponible, evitant calcular una suma que podria desbordar un `int`.

![Amb velocitat 190, acelerar(11) no cap en el marge de 10: retorna false i la velocitat continua en 190; acelerar(10) sí que cap i arriba a 200.](../../../../../assets/poo/encapsulacion-ca.svg)


<aside class="java-document-note">
<p><strong>EN PARAULES SENZILLES</strong></p>
<p>Un comandament de volum permet pujar o baixar dins d’un rang; no ens obliga a manipular els cables. Els mètodes públics són els comandaments de l’objecte. L’encapsulació també exigix que eixos comandaments respecten les regles, no sols que els cables estiguen ocults.</p>
</aside>


## Frenar sense baixar de zero

L’operació contrària també necessita regles. Afegim `frenar` dins d’`Automovil`:


```java
public boolean frenar(int cantidad) {
    if (cantidad <= 0) {
        return false;
    }
    if (cantidad >= velocidad) {
        velocidad = 0;
    } else {
        velocidad -= cantidad;
    }
    return true;
}
```


Una quantitat zero o negativa no té sentit i es rebutja amb `false`. Qualsevol quantitat positiva s’accepta: si és major o igual que la velocitat actual, el cotxe es deté en zero en lloc de restar fins a un número negatiu. Amb velocitat 30, `frenar(10)` deixa 20 i `frenar(50)` deixa 0. Fins i tot si ja estem a zero, una petició positiva és vàlida i la velocitat continua en zero.

## Getters i setters amb un propòsit

Un **getter** consulta una dada; un **setter** sol·licita modificar-la. No cal crear els dos per a tots els atributs. La potència es fixa en construir l’automòbil i no oferirem un `setPotencia`. Tampoc un `setVelocidad`: usem accelerar i frenar perquè expressen les operacions permeses.

Sí que permetrem canviar el color. Este fragment és un mètode complet dins d’`Automovil`:


```java
public boolean setColor(String color) {
    if (color == null || color.trim().isEmpty()) {
        return false;
    }
    this.color = color;
    return true;
}
```


`null` indica absència de referència. `||` evita avaluar la resta quan ja sabem que el color és nul. `trim()` obté un text sense espais en els extrems i `isEmpty()` pregunta si eixe text està buit; així també rebutgem `"   "`. Si el color és vàlid guardem el text rebut. Esta versió retorna `boolean` perquè qui crida puga distingir èxit i rebuig; eixe retorn és una decisió de disseny, no una obligació per a tots els setters.

## Evitar que un objecte nasca invàlid

Els constructors també han de respectar les regles. En la versió 3 suposàvem que les dades inicials eren correctes; ara el constructor de tres paràmetres les comprova **abans d’assignar atributs**:


```java
public Automovil(String marca, String color, int potencia) {
    if (marca == null || marca.trim().isEmpty()
            || color == null || color.trim().isEmpty()
            || potencia <= 0) {
        throw new IllegalArgumentException("Dades inicials no valides");
    }
    this.marca = marca;
    this.color = color;
    this.potencia = potencia;
    this.velocidad = 0;
}
```


`||` s’avalua d’esquerra a dreta i es deté en trobar una condició certa; així no es crida `trim()` sobre una referència nul·la. Si alguna dada és incorrecta, `throw` interromp eixa construcció assenyalant un argument invàlid: no retorna `false` ni deixa un automòbil preparat per a usar. Introduïm només este senyal d’error, sense desenvolupar encara la gestió d’excepcions. Els altres dos constructors criden este mitjançant `this(...)`, per la qual cosa també queden protegits.

**Accés privat no significa xifratge ni protecció de contrasenyes**: limita quin codi pot accedir directament als membres. En esta unitat treballem `public` i `private`; no necessitem desenvolupar `protected` ni herència per a encapsular esta classe.

## La versió 4 completa

En reunir els canvis obtenim la versió 4. Substituïx amb ella el teu `src/Automovil.java`; les línies ressaltades són les que han canviat respecte a la versió 3. Per a executar els exemples normals proporciona marca i color no buits i potència positiva.

<details>
<summary>Veure la versió 4 completa d’Automovil</summary>

```java title="src/Automovil.java · versió 4: regles" ins={8-12,32-38,40-50,52-58}
public class Automovil {
    private String marca;
    private String color;
    private int potencia;
    private int velocidad;

    public Automovil(String marca, String color, int potencia) {
        if (marca == null || marca.trim().isEmpty()
                || color == null || color.trim().isEmpty()
                || potencia <= 0) {
            throw new IllegalArgumentException("Dades inicials no valides");
        }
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

    public boolean acelerar(int incremento) {
        if (incremento <= 0 || incremento > 200 - velocidad) {
            return false;
        }
        velocidad += incremento;
        return true;
    }

    public boolean frenar(int cantidad) {
        if (cantidad <= 0) {
            return false;
        }
        if (cantidad >= velocidad) {
            velocidad = 0;
        } else {
            velocidad -= cantidad;
        }
        return true;
    }

    public boolean setColor(String color) {
        if (color == null || color.trim().isEmpty()) {
            return false;
        }
        this.color = color;
        return true;
    }
}
```

</details>

En la pàgina següent veurem per què el límit 200 pertany a la classe i no a cada automòbil.
