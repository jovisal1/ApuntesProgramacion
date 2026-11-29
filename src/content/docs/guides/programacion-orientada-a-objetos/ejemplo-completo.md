---
title: "Ejemplo completo integrado"
description: "Ejemplo completo integrado."
sidebar:
  order: 12
---

Reuniremos lo aprendido en una pequeña flota. `Automovil` será responsable de sus datos y reglas, `App` coordinará las llamadas y `AutomovilTest` verificará el comportamiento. Usamos la **versión final** de `Automovil`, la misma que completamos en [Miembros de instancia y de clase](/ApuntesProgramacion/guides/programacion-orientada-a-objetos/miembros-de-instancia-y-de-clase/); aquí la reunimos con `App` y las pruebas.

## Un contrato que podamos comprobar

Recordemos el contrato que acordamos en [Encapsulación y acceso](/ApuntesProgramacion/guides/programacion-orientada-a-objetos/encapsulacion-y-acceso/): marca y color deben tener texto, potencia debe ser positiva y velocidad comienza en cero y nunca supera 200. `acelerar`, `frenar` y `setColor` devuelven `false` cuando rechazan una petición, sin cambiar el estado. No pretendemos modelar la mecánica real de un vehículo.

![App usa Automovil para crear y coordinar la flota; AutomovilTest prueba sus promesas; Automovil guarda el estado privado y aplica las reglas.](../../../../assets/poo/flujo-es.svg)


<aside class="java-document-note">
<p><strong>EN PALABRAS SENCILLAS</strong></p>
<p>Pensar el contrato es acordar cómo funcionan los mandos antes de repartir el juguete. Si el botón de freno promete detenerlo al pedir más de la velocidad actual, tanto el programa como las pruebas deben respetar esa misma promesa.</p>
</aside>


## La clase del modelo

Este es el archivo completo `src/Automovil.java`, sin cambios respecto a la versión final. Los constructores comparten la validación y la inicialización; los métodos solo modifican los atributos cuando la petición cumple su regla.


```java title="src/Automovil.java · versión final"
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
            throw new IllegalArgumentException("Datos iniciales no validos");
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
        this("Sin especificar", "Blanco", 100);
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


Cada parte ya la hemos estudiado: la validación del constructor y los métodos `acelerar`, `frenar` y `setColor` en encapsulación, y la constante y la consulta estática `esPotenciaValida` en miembros de clase. Ahora nos interesa ver cómo colaboran dentro de un programa.

## Coordinar la flota desde main

Guarda el segundo archivo completo en `src/App.java`. La estructura del programa deja que el modelo gestione sus reglas sin imprimir desde sus métodos.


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


La salida esperada es:


```text
Seat: Rojo, 20
Renault: Blanco, 20
Azul
false
20
```


El Seat acelera a 30 y frena hasta 20. El Renault mantiene su velocidad independiente. `alias` no copia el Seat: cambiar su color se observa desde la casilla cero. La última petición, sumar 190 a una velocidad de 20, se rechaza sin alterar ese 20.

## Comprobar el recorrido completo

Ejecuta `App` en VS Code como en [crear objetos](/ApuntesProgramacion/guides/programacion-orientada-a-objetos/crear-y-utilizar-objetos/), con `Run` sobre `main`. Después utiliza los tests de [probar objetos](/ApuntesProgramacion/guides/programacion-orientada-a-objetos/probar-objetos-con-junit/) para comprobar promesas, no únicamente el texto de consola. Un informe con cero tests no equivale a una batería superada.

Los errores tienen causas distintas: un miembro privado mal accedido impide compilar; un `null` usado como objeto provoca un error al ejecutar; un método que modifica otro coche puede compilar y ejecutar, pero incumplir el diseño. Identificar la fase ayuda a corregir la causa.

La idea principal es conectar **clase, objeto, estado, operación y prueba**. Herencia y polimorfismo quedan fuera de esta unidad; no hacen falta para construir y verificar estas primeras clases.
