# Plan confirmado: clases y objetos

Alcance confirmado el 24 de noviembre de 2026. Unidad independiente de doce páginas (trece desde el 11/12/2026, con la página de UML), es/ca, con Automovil como hilo conductor. Herencia y polimorfismo se estudiarán después. Sin apartado independiente de actividades ni pruebas de comprensión intercaladas.

1. Introducción
2. Clases y objetos
3. Nuestra primera clase
4. Diagramas de clases UML
5. Crear y utilizar objetos
6. Métodos de instancia
7. Constructores y this
8. Encapsulación y acceso
9. Miembros de instancia y de clase
10. Referencias, asignación y null
11. Arrays de objetos
12. Probar objetos con JUnit
13. Ejemplo completo integrado

Cuatro etapas ejecutables independientes. La versión provisional de acelerar devuelve void y tiene precondiciones; la final devuelve boolean y valida el rango 0..200. El límite es una regla didáctica, no una norma de tráfico. Constructores con validación mínima e IllegalArgumentException explicada sin desarrollar gestión de excepciones. No fijar el JDK docente según la máquina local.

Soportes: esquemas SVG por idioma en src/assets/poo, generados con scripts/generar-diagramas-poo.py; los doce originales también están en la carpeta estática de diapositivas y los de reasignación y paso de argumentos solo en los apuntes; presentaciones de 38 diapositivas por idioma en public/diapositivas; guiones docs/guiones/poo.{es,ca}.md con trece bloques y narración utilizable. Sin enlaces de diapositivas en los apuntes ni en el menú. El revisor independiente comprobará los tres soportes y las traducciones.

Fuentes consultadas:

- [Document aportat](https://docs.google.com/document/d/1bQyR_wxOcFbOXlbZ5h6BuHrHE1MGq_d585kjusPlvR0/edit?tab=t.0): leído mediante exportación de texto.
- [Sergarb1, classes i objectes](https://sergarb1.github.io/ApuntesProgramacion/09-poo-clases-objetos/): índice y secuencia consultados; no se copian actividades ni formato.
- [Oracle: constructors](https://docs.oracle.com/javase/tutorial/java/javaOO/constructors.html) i [membres de classe](https://docs.oracle.com/javase/tutorial/java/javaOO/classvars.html).
- [RA del mòdul 0485](https://www.boe.es/eli/es/rd/2023/05/29/405): verificación docente, sin añadir la frase de referencia retirada en los apuntes.

Correcciones conceptuales respecto a la fuente: constructor predeterminado solo si no se declara ningún constructor; el constructor no es un método ordinario ni tiene retorno implícito; this referencia el objeto, static no significa genérico y las referencias no son direcciones manipulables. La forma this(...) al principio se elige por compatibilidad, sin formular una regla universal sobre versiones recientes.

Ampliación del 11 de diciembre de 2026, pedida y confirmada por el profesor: página «Diagramas de clases UML» justo después de «Nuestra primera clase» (orden 4; las siguientes avanzan un puesto, trece páginas). Contenido: compartimentos, visibilidad, `nombre: tipo`, operaciones con parámetros y retorno, tabla UML ↔ Java, y `Conductor` con `coche: Automovil` dibujado como atributo o como asociación con rol `- coche`, flecha de navegabilidad y multiplicidad `0..1`. La notación del constructor se añade en «Constructores y this» y la de `static` (subrayado, `{readOnly}`) en «Miembros de instancia y de clase». Agregación, composición y herencia quedan fuera. Cinco esquemas UML nuevos en el generador; tres diapositivas nuevas (38 por idioma), una con traducción interactiva UML → Java en `poo.js`; bloque 4 nuevo en el guion (41 minutos). `Conductor` se verifica con `verificar-poo.py`.

Revisión del 24 de noviembre de 2026, pedida por el profesor: versiones numeradas de `Automovil` (1, 2, 3, 4 y final) con título de archivo y líneas resaltadas; la versión 4 reúne contrato, `acelerar`, `frenar`, `setColor` y constructor validado en Encapsulación; la final se presenta en Miembros y las páginas posteriores remiten a ella. La versión 3 conserva `acelerar` provisional. Esquemas regenerados con `scripts/generar-diagramas-poo.py` y código visual común; nuevos esquemas de reasignación y paso de argumentos solo en los apuntes. Las cuatro etapas ejecutables se mantienen; la versión 4 se verifica con el script. Sin cabeceras de recorrido, actividades ni enlaces a descargables. El alumnado no ejecuta desde el terminal: los apuntes y los README de ejemplos explican la ejecución con VS Code. Validación de esta revisión: `verificar-poo.py` superado sin JUnit (sin JAR disponible); build y revisión en navegador pendientes.

Ajuste solicitado: explicar el concepto de POO antes del ejemplo conductor. Introducción con definición de paradigma/objeto y reproductor de música; distinguir estado, comportamiento y consulta/cambio antes de presentar clases y Automovil. Mismo orden en las 35 diapositivas y en el bloque inicial del guion.

## Validación y revisión de cierre

Compilación de 109 páginas superada. Las cuatro etapas se compilaron con JDK 24 y compatibilidad `--release 8`, sin fijar con ello la versión docente. Se ejecutaron los programas y fragmentos; se detectaron el error deliberado de null y cinco errores de compilación. Pasaron las baterías de 1, 3 y 18 tests por idioma y se detectaron cuatro implementaciones defectuosas. Verificador reproducible: `scripts/verificar-poo.py`.

Revisadas las 24 páginas en navegador, castellano y valenciano, claro/oscuro y anchos 1440/390; imágenes y ausencia de desbordamiento de página comprobadas. Tras la ampliación conceptual se repitió la revisión de ambas introducciones y de las 70 diapositivas actuales: teclado, límites, respuestas, revelados y dos trazas con reinicio. Comprobados enlaces locales, paridad de SVG y copia estática. El UML final se renderizó e inspeccionó tras mejorar su legibilidad.

Revisión independiente de los tres soportes y traducciones cerrada sin hallazgos pendientes tras corregir un posible campo duplicado, el reinicio de una traza y un separador UML. El revisor comprobó las fuentes y reutilizó la evidencia del principal; no duplicó las ejecuciones. Se verificaron estructura TOML y las tres skills. La atención real del alumnado no se ha medido; se entrega un guion, no un vídeo grabado. No se ha comprobado aquí la ejecución con botones de VS Code: las pruebas Java se ejecutaron por CLI.
