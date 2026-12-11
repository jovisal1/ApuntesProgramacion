---
title: "Membres d’instància i de classe"
description: "Membres d’instància i de classe."
sidebar:
  order: 9
---

Ja coneixem mètodes estàtics i mètodes que es criden sobre un objecte. La diferència no està en què un siga més important: **els membres d’instància pertanyen a cada objecte i els membres `static`, a la classe**. Triem segons quina informació necessiten i quina responsabilitat tenen. Amb esta idea completarem la **versió final** d’`Automovil`.

## Què ha de tindre cada automòbil

La velocitat d’un automòbil ha de ser independent de la dels altres. Per això `velocidad` no és `static`. En canvi, la regla didàctica que fixa el límit en 200 s’aplica a tots els automòbils d’esta classe.

Partim de la versió 4 i fem tres canvis: declarem la constant `VELOCIDAD_MAXIMA`, la usem en `acelerar` en lloc del literal `200` i afegim el mètode estàtic `esPotenciaValida`, que ara utilitza el constructor. Substituïx el teu `src/Automovil.java` per esta versió final; les línies ressaltades són les que canvien:


```java title="src/Automovil.java · versió final" ins={2,12,35,62-64}
public class Automovil {
    public static final int VELOCIDAD_MAXIMA = 200;

    private String marca;
    private String color;
    private int potencia;
    private int velocidad;

    public Automovil(String marca, String color, int potencia) {
        if (marca == null || marca.trim().isEmpty()
                || color == null || color.trim().isEmpty()
                || !esPotenciaValida(potencia)) {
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
        if (incremento <= 0 || incremento > VELOCIDAD_MAXIMA - velocidad) {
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

    public static boolean esPotenciaValida(int potencia) {
        return potencia > 0;
    }
}
```


`static` fa que la constant pertanga a la classe; `final` impedix reassignar-la després d’inicialitzar-la. És un enter constant, anomenat amb majúscules i guió baix. La consulta `Automovil.esPotenciaValida(100)` no necessita un automòbil perquè només utilitza l’argument, i retorna `true`.

Dins de la mateixa classe escrivim `VELOCIDAD_MAXIMA` i `esPotenciaValida(potencia)` sense el prefix `Automovil.`, perquè el codi ja està en la classe a la qual pertanyen; des d’altres classes, com `App`, sí que anomenem la classe. En el constructor, `!` nega el resultat: si la potència **no** és vàlida, la condició es complix i es llança l’excepció.

Esta és la classe que usarem en la resta de la unitat: en referències, arrays, proves amb JUnit i l’exemple complet.

![La classe Automovil guarda una sola VELOCIDAD_MAXIMA compartida; cada objecte guarda la seua pròpia velocitat.](../../../../../assets/poo/static-ca.svg)


<aside class="java-document-note">
<p><strong>EN PARAULES SENZILLES</strong></p>
<p>Les normes d’un joc poden indicar que tots els cotxes de joguet tenen un màxim de 200 punts. La norma és compartida; els punts que porta cada cotxe són propis. Fer compartit el marcador barrejaria les partides de tots.</p>
</aside>


## Els membres static en el diagrama UML

En UML, els atributs i les operacions `static` se **subratllen**: així es distingixen dels membres d’instància (els atributs que cada objecte guarda per separat i les operacions que es criden sobre un objecte concret). Per a indicar que un atribut no es pot reassignar, com la nostra constant `final`, s’afig `{readOnly}` i, si volem, el seu valor inicial després de `=`:

![Classe Automovil final en UML. L’atribut VELOCIDAD_MAXIMA: int = 200 {readOnly} i l’operació esPotenciaValida(potencia: int): boolean apareixen subratllats perquè són static. velocidad: int, getVelocidad(): int i acelerar(incremento: int): boolean no estan subratllats.](../../../../../assets/poo/uml-static-ca.svg)

El diagrama mostra només alguns membres de la versió final per a destacar la diferència. `velocidad` no està subratllada perquè cada automòbil guarda la seua; `esPotenciaValida` sí que ho està perquè es crida sobre la classe, sense objecte receptor.


## Un camp estàtic que sí que canvia

Compartit no significa necessàriament constant. Per a observar-ho, crea un projecte separat amb esta classe completa en `src/Contador.java`:


```java title="src/Contador.java"
public class Contador {
    private static int total;

    public void registrar() { total++; }
    public static int getTotal() { return total; }
}
```


Este fragment dins de `main` d’una altra classe mostra `2`:


```java
Contador primero = new Contador();
Contador segundo = new Contador();
primero.registrar();
segundo.registrar();
System.out.println(Contador.getTotal());
```


Encara que existixen dos objectes, hi ha un únic camp `total` per a esta classe carregada. No mesura objectes vius ni disminuïx en assignar `null`; només compta les crides a `registrar`. Este exemple és independent i no afig un comptador al model final, perquè les proves de l’automòbil no depenguen d’un estat global acumulat.

## Per què main necessita un objecte

`main` és estàtic i no té un objecte receptor implícit. Per això no pot utilitzar `this` ni accedir directament a un atribut d’instància. Sí que pot crear o rebre un objecte i utilitzar la seua referència:


```java
Automovil auto = new Automovil("Seat", "Rojo", 100);
auto.acelerar(20);
System.out.println(auto.getVelocidad());
System.out.println(Automovil.VELOCIDAD_MAXIMA);
```


Este fragment va en `App.main` amb la versió final. Mostra `20` i `200`. No escrigues `auto.VELOCIDAD_MAXIMA` encara que Java permeta accedir així al membre estàtic: anomenar la classe deixa clara la seua pertinença. Afegir `static` a `velocidad` per a evitar un error de compilació faria que tots els automòbils compartiren un únic valor.
