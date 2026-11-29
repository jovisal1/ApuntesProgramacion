# Exemples de classes i objectes

Obri una sola etapa cada vegada en VS Code. Les classes es repetixen entre carpetes perquè són versions successives; no compiles tots els Automovil.java alhora. Els identificadors i literals de demostració són comuns entre idiomes, excepte els missatges i el text inicial sense marca.

| Etapa | Propòsit |
| --- | --- |
| `01-primer-objeto` | Versió 1: classe amb atributs i consultes; dos objectes. |
| `02-metodos` | Versió 2: acceleració provisional sense validació; eixida 30 i 0. |
| `03-constructores` | Versió 3: tres constructors i this, amb precondicions de dades vàlides; conserva `acelerar` provisional. |
| `04-completo` | Versió final dels apunts (no la versió 4): model validat, flota, configuració VS Code i 18 tests. |

Per a executar una etapa, obri la seua carpeta en VS Code, obri `src/App.java` i prem `Run` sobre `main`. La versió 4 dels apunts (Encapsulació) no té carpeta pròpia: les seues regles ja formen part de `04-completo`.

Per als tests de `04-completo`, col·loca el [JAR autònom 1.13.4](https://repo.maven.apache.org/maven2/org/junit/platform/junit-platform-console-standalone/1.13.4/junit-platform-console-standalone-1.13.4.jar) en `lib`; no s’inclou al repositori. No es necessita Maven ni Gradle. Executa els tests amb `Run Test` o des del panell Testing de VS Code.

El test inicial dels apunts té una prova; en afegir els dos fragments passa a tres. Este projecte complet té 18. La configuració usa `src`, `test`, `lib` i `bin`. Els estats globals compartits no formen part del model final.
