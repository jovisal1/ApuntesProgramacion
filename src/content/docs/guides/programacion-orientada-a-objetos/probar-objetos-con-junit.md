---
title: "Probar objetos con JUnit"
description: "Probar objetos con JUnit."
sidebar:
  order: 12
---

Las pruebas de métodos estáticos nos permitían comparar una entrada con un resultado. Ahora también comprobaremos **el estado inicial de un objeto y cómo cambia tras una secuencia de llamadas**. Un retorno correcto no basta si el método deja los atributos en una situación incorrecta.

## Preparar un objeto para cada prueba

Utiliza la [versión final](/ApuntesProgramacion/guides/programacion-orientada-a-objetos/miembros-de-instancia-y-de-clase/) de `Automovil.java` y la configuración de [JUnit sin gestor](/ApuntesProgramacion/guides/testing-con-junit/preparar-proyecto/). Este es el primer archivo completo `test/AutomovilTest.java`:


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


El campo `auto` es de instancia y guarda el objeto que utilizará el test. `@BeforeEach` ejecuta `preparar()` antes de cada prueba, creando un automóvil nuevo y detenido. El método de test sigue sin ser estático: JUnit se encarga de crear la instancia de `AutomovilTest`.

`assertEquals(0, auto.getVelocidad())` llama a una consulta de nuestro objeto. Si el constructor lo iniciara a 10, la prueba fallaría indicando que esperaba 0 y obtuvo 10. Un nombre de test no comprueba nada por sí solo: la aserción expresa la promesa.

<aside class="java-document-note">
<p><strong>EN PALABRAS SENCILLAS</strong></p>
<p>Para comparar dos ensayos, empezamos cada uno con el juguete en la misma posición. No dejamos que el segundo ensayo dependa de dónde lo abandonó el primero. <code>BeforeEach</code> prepara ese punto de partida.</p>
</aside>


## Probar el rechazo y la independencia

Añade estos dos métodos dentro de la clase de test anterior. Usan el campo preparado y los imports ya escritos; no son archivos independientes:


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


El primer caso coloca la velocidad en 190 y pide 11 más. Verifica tanto el retorno `false` como que la velocidad se conserva: si el método devuelve `false` después de modificar el atributo, también incumple el contrato. El segundo crea otro automóvil y comprueba que solo cambia el que recibe la llamada.

![Antes de cada test, @BeforeEach crea un automóvil nuevo a velocidad 0; el test llama a acelerar(30) y la aserción comprueba que la velocidad es 30.](../../../../assets/poo/pruebas-es.svg)


No supongas un orden de ejecución de los tests. El objeto que prepara `@BeforeEach` evita depender de cambios realizados por otra prueba. La velocidad tampoco debe ser estática, o los objetos compartirían indebidamente su estado.

## Ejecutar e interpretar

Con solo el archivo inicial se ejecuta **1 test**. Si incorporas los dos métodos anteriores, serán **3**. En VS Code utiliza `Run Test` o el panel Testing; revisa que los tests se descubren y que el contador es el esperado.

El código completo de referencia amplía la batería a **18 tests**, sin ser una cantidad que debas obtener si solo has escrito los tres anteriores. Comprueba constructores, límites, frenado, color, alias y estado independiente. Cambiar `>` por `>=` al validar el margen impediría llegar exactamente a 200: un test específico del límite lo detecta.
