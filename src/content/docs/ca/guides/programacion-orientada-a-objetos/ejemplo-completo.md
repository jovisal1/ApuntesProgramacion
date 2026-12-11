---
title: "Exemple complet integrat"
description: "Exemple complet integrat."
sidebar:
  order: 13
---

Reunirem allò que hem aprés en una flota menuda. `Automovil` serà responsable de les seues dades i regles, `App` coordinarà les crides i `AutomovilTest` verificarà el comportament. Usem la **versió final** d’`Automovil`, la mateixa que completàrem en [Membres d’instància i de classe](/ApuntesProgramacion/ca/guides/programacion-orientada-a-objetos/miembros-de-instancia-y-de-clase/); ací la reunim amb `App` i les proves.

## Un contracte que puguem comprovar

Recordem el contracte que acordàrem en [Encapsulació i accés](/ApuntesProgramacion/ca/guides/programacion-orientada-a-objetos/encapsulacion-y-acceso/): marca i color han de tindre text, potència ha de ser positiva i velocitat comença en zero i mai supera 200. `acelerar`, `frenar` i `setColor` retornen `false` quan rebutgen una petició, sense canviar l’estat. No pretenem modelar la mecànica real d’un vehicle.

![App usa Automovil per a crear i coordinar la flota; AutomovilTest prova les seues promeses; Automovil guarda l’estat privat i aplica les regles.](../../../../../assets/poo/flujo-ca.svg)


<aside class="java-document-note">
<p><strong>EN PARAULES SENZILLES</strong></p>
<p>Pensar el contracte és acordar com funcionen els comandaments abans de repartir el joguet. Si el botó de fre promet detindre’l en demanar més de la velocitat actual, tant el programa com les proves han de respectar eixa mateixa promesa.</p>
</aside>


## La classe del model

Este és el fitxer complet `src/Automovil.java`, sense canvis respecte a la versió final. Els constructors compartixen la validació i la inicialització; els mètodes només modifiquen els atributs quan la petició complix la seua regla.


```java title="src/Automovil.java · versió final"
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


Cada part ja l’hem estudiada: la validació del constructor i els mètodes `acelerar`, `frenar` i `setColor` en encapsulació, i la constant i la consulta estàtica `esPotenciaValida` en membres de classe. Ara ens interessa veure com col·laboren dins d’un programa.

## Coordinar la flota des de main

Guarda el segon fitxer complet en `src/App.java`. L’estructura del programa deixa que el model gestione les seues regles sense imprimir des dels seus mètodes.


```java title="src/App.java"
public class App {
    public static void main(String[] args) {
        Automovil[] flota = {
            new Automovil("Seat", "Rojo", 100),
            new Automovil("Renault", 120)
        };
        flota[0].acelerar(30);
        flota[1].acelerar(20);
        flota[0].frenar(10);
        for (Automovil auto : flota) {
            System.out.println(auto.getMarca() + ": "
                    + auto.getColor() + ", " + auto.getVelocidad());
        }
        Automovil alias = flota[0];
        alias.setColor("Azul");
        System.out.println(flota[0].getColor());
        System.out.println(flota[0].acelerar(190));
        System.out.println(flota[0].getVelocidad());
    }
}
```


L’eixida esperada és:


```text
Seat: Rojo, 20
Renault: Blanco, 20
Azul
false
20
```


El Seat accelera a 30 i frena fins a 20. El Renault manté la seua velocitat independent. `alias` no copia el Seat: canviar el seu color s’observa des de la casella zero. L’última petició, sumar 190 a una velocitat de 20, es rebutja sense alterar eixe 20.

## Comprovar el recorregut complet

Executa `App` en VS Code com en [crear objectes](/ApuntesProgramacion/ca/guides/programacion-orientada-a-objetos/crear-y-utilizar-objetos/), amb `Run` sobre `main`. Després utilitza els tests de [provar objectes](/ApuntesProgramacion/ca/guides/programacion-orientada-a-objetos/probar-objetos-con-junit/) per a comprovar promeses, no únicament el text de consola. Un informe amb zero tests no equival a una bateria superada.

Els errors tenen causes diferents: un membre privat mal accedit impedix compilar; un `null` usat com a objecte provoca un error en executar; un mètode que modifica un altre cotxe pot compilar i executar, però incomplir el disseny. Identificar la fase ajuda a corregir la causa.

La idea principal és connectar **classe, objecte, estat, operació i prova**. L’herència i el polimorfisme queden fora d’esta unitat; no fan falta per a construir i verificar estes primeres classes.
