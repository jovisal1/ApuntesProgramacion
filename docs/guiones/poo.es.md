# Guion de vídeo: clases y objetos en Java

Guion preparado para grabar una explicación con pantalla, voz y demostraciones. Duración orientativa: **41 minutos**, incluyendo escritura, ejecuciones, transiciones y pausas; no es una medida de la locución. Los bloques se pueden grabar por separado. El texto de narración es directamente utilizable; las acciones en pantalla y las pausas completan cada escena.

Usar los [apuntes de la unidad](../../src/content/docs/guides/programacion-orientada-a-objetos.md), la [presentación castellana](../../public/diapositivas/poo-clases-y-objetos-es.html) y los [fuentes por etapas](../../ejemplos/poo/es/README.md). Abrir una etapa cada vez en VS Code; no juntar versiones de Automovil.

Mostrar el cursor solo para señalar; ampliar el código antes de grabar, verbalizar las flechas y los cambios de estado, y no comunicar resultados solo con colores. Mantener los identificadores Java de los apuntes. Para errores deliberados, utilizar copias temporales y restaurar siempre el proyecto correcto.

## 1. Qué es la programación orientada a objetos · 00:00–02:30

Este bloque explica qué es la programación orientada a objetos, con las diapositivas 1–3. Los tiempos son una pauta de grabación ajustable.

**En pantalla:** Comenzar con el título «Qué es la POO», sin código de Automovil. Mostrar el esquema conceptual del reproductor: estado a la izquierda y operaciones a la derecha. Animar el cambio de volumen 10 → 15 y presentar la flota solo al cerrar el bloque.

**Narración:**

> La programación orientada a objetos es una forma de organizar un programa alrededor de objetos que reúnen datos y operaciones. A esta manera de plantear programas la llamamos paradigma. Un objeto es un elemento de software; no tiene por qué ser una cosa física. Pensemos primero en el reproductor de música de una aplicación. Su estado incluye una canción seleccionada, el volumen y si está en pausa. Su comportamiento incluye reproducir, pausar y subir el volumen. Con volumen diez, pedir subir cinco cambia el estado a quince. Consultarlo permite conocerlo sin cambiarlo. Como con sus botones y su pantalla, podemos pedir operaciones sin manipular por separado todos los detalles internos. Seguiremos usando métodos, condiciones y bucles, pero ahora decidiremos qué información y qué responsabilidades reúne cada objeto. Abstraer significa elegir los detalles útiles: no necesitamos simular un altavoz para guardar el título de una canción. Después de entender estas ideas, construiremos una pequeña flota con Automovil como ejemplo conductor.

**Pausa y demostración:** Pausa de 5 segundos: con el reproductor a volumen 10, preguntar qué cambia al subir cinco y qué pasa al consultar. Revelar 15 y distinguir la modificación de la consulta.

## 2. La clase y sus objetos · 02:30–05:00

Este bloque explica la clase y sus objetos, con las diapositivas 4–5. Los tiempos son una pauta de grabación ajustable.

**En pantalla:** Duplicar visualmente una ficha sin duplicar el plano de la clase. Mostrar dos new y, después, la comparación de identidad.

**Narración:**

> La clase es la descripción que nos permite crear automóviles. Un objeto es una instancia concreta durante la ejecución. Piensa en el plano de un coche de juguete y en dos coches fabricados con ese plano. Los dos pueden ser rojos y seguir siendo dos juguetes distintos. Llamamos estado a sus valores actuales, comportamiento a sus operaciones e identidad al objeto concreto del que hablamos. Cada new crea un objeto diferente. Cuando comparemos dos referencias con doble igual, preguntaremos si llegan al mismo objeto; no si los colores y las marcas coinciden. La clase también se convierte en un tipo que podremos usar al declarar variables, igual que antes elegíamos int o String.

**Pausa y demostración:** Antes de revelar false, preguntar si tener los mismos datos hace que sea un único coche. Mantener ambas flechas visibles.

## 3. Leer la primera clase · 05:00–08:00

Este bloque explica leer la primera clase, con las diapositivas 6–7. Los tiempos son una pauta de grabación ajustable.

**En pantalla:** Abrir 01-primer-objeto/src/Automovil.java en VS Code y el diagrama UML. Resaltar clase, campos y un getter por turnos; no escribir todo de golpe.

**Narración:**

> Este archivo se llama Automovil.java porque contiene la clase pública Automovil. Dentro de las llaves guardamos sus miembros. Marca y color son textos y potencia es un entero. Son atributos: datos que pertenecen a cada automóvil. Los hemos marcado private para impedir que App los cambie directamente. Para consultar la marca, ofrecemos getMarca, un método público que devuelve un String. No es estático: consultará la marca del objeto que reciba la llamada. Esta clase no necesita main, porque no se encarga de arrancar el programa. El diagrama resume la misma estructura: el signo menos representa acceso privado y el más, acceso público. Todavía usamos datos iniciales fijos; luego podremos elegirlos al construir.

**Pausa y demostración:** Detener el cursor sobre el atributo y después sobre return marca. Pedir que identifique dónde se guarda el dato y dónde se consulta.

## 4. Diagramas de clases UML · 08:00–11:00

Este bloque explica diagramas de clases UML, con las diapositivas 8–10. Los tiempos son una pauta de grabación ajustable.

**En pantalla:** Mostrar el diagrama de Automovil con sus tres compartimentos y señalar nombre, atributos y operaciones por turnos. Usar la diapositiva interactiva para traducir cada línea UML a Java. Después crear src/Conductor.java con el código de los apuntes en una copia de la etapa 01-primer-objeto y mostrar las dos formas de dibujarlo: el atributo dentro de la caja y la asociación con rol y multiplicidad.

**Narración:**

> Antes de seguir programando, aprendamos a dibujar una clase. UML es una notación estándar para describir programas orientados a objetos, y su diagrama de clases muestra la estructura sin escribir el código. Una clase es una caja con tres partes: arriba el nombre, en medio los atributos y abajo las operaciones. El signo menos significa privado y el más, público. Fijaos en el orden: en UML escribimos primero el nombre y, tras los dos puntos, el tipo; en Java el tipo va delante. Las operaciones muestran sus parámetros con el mismo formato y terminan con el tipo de retorno: acelerar recibe incremento, de tipo int, y devuelve void. El diagrama no dice cómo se calcula nada ni qué valores tiene cada coche: es el plano, no la fotografía. Ahora una clase nueva, Conductor. Tiene un nombre, que es un String, y un coche, que es un Automovil: el tipo de un atributo puede ser una clase que hemos escrito. Podemos escribir ese atributo dentro de la caja o, si las dos clases están en el diagrama, dibujar una línea de Conductor a Automovil. Junto a Automovil ponemos el rol, menos coche, y la multiplicidad cero punto punto uno: cada conductor tiene ninguno o un automóvil. La flecha indica que el conductor conoce su coche, pero el coche no guarda a su conductor. Usamos una forma u otra, nunca las dos a la vez. Por último, Conductor no copia los datos del coche: su atributo nos permitirá llegar a un automóvil que existe por separado, como veremos con las referencias.

**Pausa y demostración:** Pausa de 5 segundos: mostrar la línea «+ getMarca(): String» y pedir que digan su declaración Java antes de revelarla. Después preguntar qué significa 0..1 junto a Automovil y si un automóvil sabe quién lo conduce.

## 5. Crear y ejecutar · 11:00–13:30

Este bloque explica crear y ejecutar, con las diapositivas 11–12. Los tiempos son una pauta de grabación ajustable.

**En pantalla:** Abrir App.java de la misma etapa. Separar declaración y new en una copia temporal. Ejecutar la etapa y mostrar Seat, 100 y false.

**Narración:**

> Declarar Automovil primero crea una variable local, pero todavía no construye un coche. La expresión new Automovil crea e inicializa un objeto. La asignación guarda su referencia en primero. Una etiqueta no fabrica el juguete: nos permite encontrarlo. Al escribir primero punto getMarca, elegimos el objeto y le pedimos una consulta. El método devuelve Seat y println lo muestra. Ahora creamos un segundo automóvil y comparamos ambas referencias: false, porque hemos realizado dos creaciones. Ejecutamos App, que contiene main, no la clase del modelo. Si el editor no reconoce Automovil, revisaremos el nombre del archivo y la carpeta completa antes de cambiar el diseño.

**Pausa y demostración:** Pedir que anticipe cuántos objetos existen al señalar cada new. Ejecutar y comparar la salida, sin cambiar el resultado esperado para que coincida con un error.

## 6. Métodos y estado que permanece · 13:30–16:30

Este bloque explica métodos y estado que permanece, con las diapositivas 13–14. Los tiempos son una pauta de grabación ajustable.

**En pantalla:** Cambiar al proyecto independiente 02-metodos. Mostrar la traza de estado en la presentación y después ejecutar App.

**Narración:**

> En esta segunda etapa añadimos velocidad y una operación para acelerar. Es una versión provisional: admite los incrementos positivos pequeños de la demostración, sin validar todavía todas las reglas. Primero recibe veinte y después diez. El parámetro incremento cambia en cada llamada; el atributo velocidad conserva el resultado anterior. Por eso termina en treinta. El segundo automóvil sigue a cero porque no hemos llamado a su método. Es como pulsar el mando de un único juguete: no cambia el marcador de todos. Si escribiéramos una variable velocidad local dentro de acelerar, cada llamada tendría una variable nueva y dejaríamos de modificar el estado que queríamos conservar.

**Pausa y demostración:** Avanzar y retroceder la traza. Antes del último paso preguntar por las dos velocidades; revelar 30 y 0 y ejecutar el programa para contrastarlo.

## 7. Constructores y this · 16:30–20:00

Este bloque explica constructores y this, con las diapositivas 15–18. Los tiempos son una pauta de grabación ajustable.

**En pantalla:** Abrir 03-constructores. Mostrar parámetros y atributos en columnas, las tres firmas y los valores Rojo, Blanco y 100. Mostrar el diagrama UML del constructor de los apuntes.

**Narración:**

> Ahora queremos elegir los datos de cada coche al crearlo. El constructor tiene el mismo nombre que la clase y no declara retorno, ni siquiera void. Se utiliza durante la creación con new. En this punto marca igual a marca, la izquierda es el hueco de la ficha del objeto y la derecha es el dato recibido como parámetro. Si escribimos marca igual a marca, solo asignamos el parámetro sobre sí mismo. También podemos ofrecer varias formas de construir: tres argumentos, dos o ninguno. El constructor de dos aporta el color Blanco y llama al de tres con this y paréntesis. No confundas esta llamada con this punto marca. Y recuerda: el compilador solo genera un constructor sin argumentos cuando no hemos declarado ninguno. En el diagrama UML, los constructores se escriben en el compartimento de operaciones con el nombre de la clase y sin tipo de retorno.

**Pausa y demostración:** En una copia aislada, dejar solo el constructor de tres argumentos e intentar new Automovil(). Mostrar el error de compilación, explicar la causa y volver al proyecto correcto.

## 8. Encapsular significa respetar reglas · 20:00–24:00

Este bloque explica encapsular significa respetar reglas, con las diapositivas 19–23. Los tiempos son una pauta de grabación ajustable.

**En pantalla:** Abrir 04-completo y centrar la vista en acelerar y setColor. Mantener visible el diagrama 190 → petición 11 → rechazo. Después mostrar la validación del constructor.

**Narración:**

> En los apuntes, esto es la versión 4 del modelo, la de las reglas; en pantalla la vemos ya dentro de 04-completo, que contiene la versión final. Acelerar reemplaza al método provisional: ahora devuelve un booleano para indicar aceptación o rechazo. El límite doscientos es una regla didáctica de nuestra simulación, no una recomendación de conducción. Desde ciento noventa quedan diez: pedir once debe devolver false y dejar la velocidad en ciento noventa. Comparamos con el margen disponible para no calcular una suma que pudiera desbordar. La encapsulación se parece a un mando: ocultamos los cables, pero también exigimos que los botones respeten sus reglas. Frenar sigue la misma idea: rechaza cantidades no positivas y nunca deja la velocidad por debajo de cero. No creamos un setter por cada atributo. Sí permitimos cambiar el color, rechazando null, vacío y espacios. El constructor también comprueba los datos antes de asignarlos: throw IllegalArgumentException señala que no puede completarse una construcción válida. No desarrollaremos aún la gestión de excepciones.

**Pausa y demostración:** Comparar por separado 190 + 10 y 190 + 11 desde un estado inicial de 190 en cada ensayo. Resaltar || y explicar que no se llama trim sobre null.

## 9. Lo propio y lo compartido · 24:00–27:00

Este bloque explica lo propio y lo compartido, con las diapositivas 24–26. Los tiempos son una pauta de grabación ajustable.

**En pantalla:** Mostrar el esquema static: una norma y dos marcadores. Abrir la constante y esPotenciaValida. El ejemplo Contador se muestra en un proyecto separado. Mostrar el diagrama UML con los miembros static subrayados de los apuntes.

**Narración:**

> Cada automóvil conserva su velocidad. La norma del juego es compartida: por eso VELOCIDAD_MAXIMA es static. También es final, por lo que no podemos reasignarla. Pero static por sí solo no significa constante. En el ejemplo separado Contador, dos objetos pueden incrementar un único total compartido. No mide objetos vivos, sino llamadas a registrar. esPotenciaValida también es estático: solo necesita el argumento y no un coche concreto. En cambio, para consultar velocidad debemos elegir qué coche. main no dispone de this porque no tiene un receptor implícito, pero puede crear un automóvil y llamar a sus métodos. Hacer velocidad estática para arreglar una llamada sería mezclar los marcadores de todos. En un diagrama UML, la constante y esPotenciaValida aparecen subrayadas porque son static; velocidad no, porque cada automóvil tiene la suya.

**Pausa y demostración:** Preguntar qué debería compartir la flota: el límite o la velocidad actual. Revelar la diferencia con el diagrama y conservar los identificadores al volver al código.

## 10. Seguir referencias y tratar null · 27:00–31:00

Este bloque explica seguir referencias y tratar null, con las diapositivas 27–30. Los tiempos son una pauta de grabación ajustable.

**En pantalla:** Usar la traza alias. Partir siempre de un Seat nuevo a cero. Animar flechas entre variables y objetos, sin mostrar supuestas direcciones reales de memoria.

**Narración:**

> Dar una copia de la llave de un garaje no construye otro garaje. Automovil alias igual a primero copia una referencia. Si aceleramos mediante alias, primero ve el cambio porque llega al mismo objeto. Después new crea un segundo automóvil y reasignamos alias: primero sigue apuntando al original. No hemos vinculado las variables para siempre. Null significa que una referencia no señala ningún objeto; llamar a getMarca sobre ella provoca NullPointerException. Poner una variable a null tampoco destruye los demás alias ni controla cuándo se libera memoria. Al pasar un coche a un método, Java copia su referencia por valor: modificar el objeto compartido se observa fuera, pero reasignar el parámetro no reasigna la variable del llamador.

**Pausa y demostración:** Detener la traza antes de la reasignación y pedir las dos velocidades finales. Mostrar después 20 y 5. El ejemplo preparar del texto comienza de nuevo a cero y termina con el coche original a 10; anunciar ese reinicio.

## 11. Una flota en un array · 31:00–34:00

Este bloque explica una flota en un array, con las diapositivas 31–32. Los tiempos son una pauta de grabación ajustable.

**En pantalla:** Dibujar tres casillas numeradas y dos objetos separados. Rellenar las flechas solo tras ejecutar cada new Automovil. Mostrar el for-each con el guardia de null.

**Narración:**

> Crear tres plazas de aparcamiento no fabrica tres coches. New Automovil con corchetes y tres crea un array con tres referencias inicialmente nulas. Tenemos que crear los automóviles y guardarlos en sus posiciones. Por eso la longitud puede ser tres aunque solo haya dos coches. Al recorrerlo, comprobamos que la referencia no es null antes de llamar a sus métodos. La variable auto del for-each recibe la referencia de una casilla: acelerar mediante ella cambia el objeto. Reasignar auto, en cambio, no cambia la casilla. Para sustituir una posición usamos flota y su índice. También podemos guardar la misma referencia en varias casillas; una casilla ocupada no demuestra que exista un coche diferente.

**Pausa y demostración:** Preguntar qué contiene flota[2] antes de la comprobación. Revelar null y justificar por qué no se llama a getMarca en esa vuelta.

## 12. Comprobar objetos con JUnit · 34:00–38:00

Este bloque explica comprobar objetos con JUnit, con las diapositivas 33–35. Los tiempos son una pauta de grabación ajustable.

**En pantalla:** Mostrar primero la clase de un test inicial de los apuntes; añadir luego los dos métodos de ejemplo. Separar esta clase incremental de la batería de 18 tests de referencia.

**Narración:**

> Probar un objeto incluye comprobar su estado inicial y sus cambios. Antes de cada prueba, BeforeEach construye un coche nuevo: así el segundo ensayo no depende de dónde dejó el primero su juguete. El primer test comprueba que velocidad empieza en cero. Después añadimos el rechazo desde ciento noventa y la independencia de dos automóviles. En el rechazo no basta con recibir false: también verificamos que la velocidad sigue en ciento noventa. En la independencia aceleramos uno y comprobamos que el otro sigue a cero. Si hacemos velocidad estática, este test descubre el error aunque el programa compile. Revisa siempre el contador: el ejemplo inicial tiene uno, con estos dos añadidos tiene tres, y la batería completa de referencia tiene dieciocho. Cero tests no demuestra que todo funcione.

**Pausa y demostración:** En una copia temporal del modelo, cambiar velocidad a static y ejecutar el test de independencia. Explicar el fallo y restaurar la clase correcta; no cambiar el esperado a 30.

## 13. Reunir las piezas · 38:00–41:00

Este bloque explica reunir las piezas, con las diapositivas 36–38. Los tiempos son una pauta de grabación ajustable.

**En pantalla:** Ejecutar App de 04-completo y cotejar la salida con los apuntes. Mostrar el esquema App–Automovil–AutomovilTest. Terminar señalando un objeto, una llamada y una aserción relacionada.

**Narración:**

> La aplicación final crea dos automóviles. El Seat acelera a treinta y frena hasta veinte; el Renault acelera a veinte. App muestra los datos, pero Automovil decide qué peticiones son válidas. Después una segunda referencia cambia el color del Seat a Azul: no se ha creado una copia. Pedir ciento noventa puntos más se rechaza y el Seat conserva veinte. Hemos conectado la descripción de una clase con objetos, estado, operaciones y pruebas. Al leer un programa, pregunta siempre qué referencia se utiliza, qué objeto recibe la llamada y qué atributos cambia. Esa forma de razonar es la base que necesitaremos en las siguientes unidades, donde abordaremos herencia y polimorfismo.

**Pausa y demostración:** Antes de ejecutar el cambio de color, dejar 5 segundos para anticipar Azul. Cerrar con el contraste entre código y diagrama; no introducir sintaxis nueva en la despedida.

## Comprobación antes de grabar

Verificar que las etapas compilan y que la demostración final produce Seat: Rojo, 20; Renault: Blanco, 20; Azul; false; 20, en líneas separadas. Comprobar los contadores de JUnit según la clase usada y que el proyecto correcto queda restaurado. La validación del código no equivale a haber grabado ni comprobado un vídeo final.
