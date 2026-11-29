---
title: "Provar objectes amb JUnit"
description: "Provar objectes amb JUnit."
sidebar:
  order: 11
---

Les proves de mètodes estàtics ens permetien comparar una entrada amb un resultat. Ara també comprovarem **l’estat inicial d’un objecte i com canvia després d’una seqüència de crides**. Un retorn correcte no és suficient si el mètode deixa els atributs en una situació incorrecta.

## Preparar un objecte per a cada prova

Utilitza la [versió final](/ApuntesProgramacion/ca/guides/programacion-orientada-a-objetos/miembros-de-instancia-y-de-clase/) d’`Automovil.java` i la configuració de [JUnit sense gestor](/ApuntesProgramacion/ca/guides/testing-con-junit/preparar-proyecto/). Este és el primer fitxer complet `test/AutomovilTest.java`:


```java title="test/AutomovilTest.java"
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

public class AutomovilTest {
    private Automovil auto;

    @BeforeEach
    void preparar() {
        auto = new Automovil("Seat", "Rojo", 100);
    }

    @Test
    void empiezaDetenido() {
        assertEquals(0, auto.getVelocidad());
    }
}
```


El camp `auto` és d’instància i guarda l’objecte que utilitzarà el test. `@BeforeEach` executa `preparar()` abans de cada prova, creant un automòbil nou i parat. El mètode de test continua sense ser estàtic: JUnit s’encarrega de crear la instància d’`AutomovilTest`.

`assertEquals(0, auto.getVelocidad())` crida una consulta del nostre objecte. Si el constructor l’iniciara a 10, la prova fallaria indicant que esperava 0 i ha obtingut 10. Un nom de test no comprova res per si mateix: l’asserció expressa la promesa.

<aside class="java-document-note">
<p><strong>EN PARAULES SENZILLES</strong></p>
<p>Per a comparar dos assajos, comencem cadascun amb el joguet en la mateixa posició. No deixem que el segon assaig depenga d’on l’ha abandonat el primer. <code>BeforeEach</code> prepara eixe punt de partida.</p>
</aside>


## Provar el rebuig i la independència

Afig estos dos mètodes dins de la classe de test anterior. Usen el camp preparat i els imports ja escrits; no són fitxers independents:


```java
@Test
void rechazaExcesoSinCambiarElEstado() {
    auto.acelerar(190);
    assertFalse(auto.acelerar(11));
    assertEquals(190, auto.getVelocidad());
}

@Test
void losObjetosSonIndependientes() {
    Automovil otro = new Automovil("Renault", 120);
    auto.acelerar(30);
    assertEquals(30, auto.getVelocidad());
    assertEquals(0, otro.getVelocidad());
}
```


El primer cas col·loca la velocitat en 190 i demana 11 més. Verifica tant el retorn `false` com que la velocitat es conserva: si el mètode retorna `false` després de modificar l’atribut, també incomplix el contracte. El segon crea un altre automòbil i comprova que només canvia el que rep la crida.

![Abans de cada test, @BeforeEach crea un automòbil nou a velocitat 0; el test crida acelerar(30) i l’asserció comprova que la velocitat és 30.](../../../../../assets/poo/pruebas-ca.svg)


No suposes un ordre d’execució dels tests. L’objecte que prepara `@BeforeEach` evita dependre de canvis realitzats per una altra prova. La velocitat tampoc ha de ser estàtica, o els objectes compartirien indegudament el seu estat.

## Executar i interpretar

Amb només el fitxer inicial s’executa **1 test**. Si incorpores els dos mètodes anteriors, seran **3**. En VS Code utilitza `Run Test` o el panell Testing; revisa que els tests es descobrixen i que el comptador és l’esperat.

El codi complet de referència amplia la bateria a **18 tests**, sense ser una quantitat que hages d’obtindre si només has escrit els tres anteriors. Comprova constructors, límits, frenada, color, àlies i estat independent. Canviar `>` per `>=` en validar el marge impediria arribar exactament a 200: un test específic del límit ho detecta.
