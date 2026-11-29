# Ejemplos de clases y objetos

Abre una sola etapa cada vez en VS Code. Las clases se repiten entre carpetas porque son versiones sucesivas; no compiles todos los Automovil.java a la vez. Los identificadores y literales de demostración son comunes entre idiomas, salvo los mensajes y el texto inicial sin marca.

| Etapa | Propósito |
| --- | --- |
| `01-primer-objeto` | Versión 1: clase con atributos y consultas; dos objetos. |
| `02-metodos` | Versión 2: aceleración provisional sin validación; salida 30 y 0. |
| `03-constructores` | Versión 3: tres constructores y this, con precondiciones de datos válidos; conserva `acelerar` provisional. |
| `04-completo` | Versión final de los apuntes (no la versión 4): modelo validado, flota, configuración VS Code y 18 tests. |

Para ejecutar una etapa, abre su carpeta en VS Code, abre `src/App.java` y pulsa `Run` sobre `main`. La versión 4 de los apuntes (Encapsulación) no tiene carpeta propia: sus reglas ya forman parte de `04-completo`.

Para los tests de `04-completo`, coloca el [JAR autónomo 1.13.4](https://repo.maven.apache.org/maven2/org/junit/platform/junit-platform-console-standalone/1.13.4/junit-platform-console-standalone-1.13.4.jar) en `lib`; no se incluye en el repositorio. No se necesita Maven ni Gradle. Ejecuta los tests con `Run Test` o desde el panel Testing de VS Code.

El test inicial de los apuntes tiene una prueba; al añadir los dos fragmentos pasa a tres. Este proyecto completo tiene 18. La configuración usa `src`, `test`, `lib` y `bin`. Los estados globales compartidos no forman parte del modelo final.
