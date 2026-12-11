# Guió de vídeo: classes i objectes en Java

Guió preparat per a gravar una explicació amb pantalla, veu i demostracions. Duració orientativa: **41 minuts**, incloent escriptura, execucions, transicions i pauses; no és una mesura de la locució. Els blocs es poden gravar separadament. El text de narració és directament utilitzable; les accions en pantalla i les pauses completen cada escena.

Usar els [apunts de la unitat](../../src/content/docs/ca/guides/programacion-orientada-a-objetos.md), la [presentació valenciana](../../public/diapositivas/poo-clases-y-objetos-ca.html) i els [fonts per etapes](../../ejemplos/poo/ca/README.md). Obrir una etapa cada vegada en VS Code; no ajuntar versions d’Automovil.

Mostrar el cursor només per a assenyalar; ampliar el codi abans de gravar, verbalitzar les fletxes i els canvis d’estat, i no comunicar resultats només amb colors. Mantindre els identificadors Java dels apunts. Per a errors deliberats, utilitzar còpies temporals i restaurar sempre el projecte correcte.

## 1. Què és la programació orientada a objectes · 00:00–02:30

Este bloc explica què és la programació orientada a objectes, amb les diapositives 1–3. Els temps són una pauta de gravació ajustable.

**En pantalla:** Començar amb el títol «Què és la POO», sense codi d’Automovil. Mostrar l’esquema conceptual del reproductor: estat a l’esquerra i operacions a la dreta. Animar el canvi de volum 10 → 15 i presentar la flota només en tancar el bloc.

**Narració:**

> La programació orientada a objectes és una manera d’organitzar un programa al voltant d’objectes que reunixen dades i operacions. Esta manera de plantejar programes s’anomena paradigma. Un objecte és un element de programari; no ha de ser necessàriament una cosa física. Pensem primer en el reproductor de música d’una aplicació. El seu estat inclou una cançó seleccionada, el volum i si està en pausa. El seu comportament inclou reproduir, pausar i pujar el volum. Amb volum deu, demanar pujar cinc canvia l’estat a quinze. Consultar-lo permet conéixer-lo sense canviar-lo. Com amb els seus botons i la seua pantalla, podem demanar operacions sense manipular per separat tots els detalls interns. Continuarem usant mètodes, condicions i bucles, però ara decidirem quina informació i quines responsabilitats reunix cada objecte. Abstraure significa triar els detalls útils: no necessitem simular un altaveu per a guardar el títol d’una cançó. Després d’entendre estes idees, construirem una flota menuda amb Automovil com a exemple conductor.

**Pausa i demostració:** Pausa de 5 segons: amb el reproductor a volum 10, preguntar què canvia en pujar cinc i què passa en consultar. Revelar 15 i distingir la modificació de la consulta.

## 2. La classe i els seus objectes · 02:30–05:00

Este bloc explica la classe i els seus objectes, amb les diapositives 4–5. Els temps són una pauta de gravació ajustable.

**En pantalla:** Duplicar visualment una fitxa sense duplicar el plànol de la classe. Mostrar dos new i, després, la comparació d’identitat.

**Narració:**

> La classe és la descripció que ens permet crear automòbils. Un objecte és una instància concreta durant l’execució. Pensa en el plànol d’un cotxe de joguet i en dos cotxes fabricats amb eixe plànol. Els dos poden ser rojos i continuar sent dos joguets diferents. Anomenem estat els seus valors actuals, comportament les seues operacions i identitat l’objecte concret del qual parlem. Cada new crea un objecte diferent. Quan comparem dos referències amb doble igual, preguntarem si arriben al mateix objecte; no si els colors i les marques coincidixen. La classe també es convertix en un tipus que podrem usar en declarar variables, igual que abans triàvem int o String.

**Pausa i demostració:** Abans de revelar false, preguntar si tindre les mateixes dades fa que siga un únic cotxe. Mantindre les dos fletxes visibles.

## 3. Llegir la primera classe · 05:00–08:00

Este bloc explica llegir la primera classe, amb les diapositives 6–7. Els temps són una pauta de gravació ajustable.

**En pantalla:** Obrir 01-primer-objeto/src/Automovil.java en VS Code i el diagrama UML. Ressaltar classe, camps i un getter per torns; no escriure-ho tot de colp.

**Narració:**

> Este fitxer s’anomena Automovil.java perquè conté la classe pública Automovil. Dins de les claus guardem els seus membres. Marca i color són textos i potencia és un enter. Són atributs: dades que pertanyen a cada automòbil. Els hem marcat private per a impedir que App els canvie directament. Per a consultar la marca, oferim getMarca, un mètode públic que retorna un String. No és estàtic: consultarà la marca de l’objecte que reba la crida. Esta classe no necessita main, perquè no s’encarrega d’arrancar el programa. El diagrama resumix la mateixa estructura: el signe menys representa accés privat i el més, accés públic. Encara usem dades inicials fixes; després podrem triar-les en construir.

**Pausa i demostració:** Detindre el cursor sobre l’atribut i després sobre return marca. Demanar que identifique on es guarda la dada i on es consulta.

## 4. Diagrames de classes UML · 08:00–11:00

Este bloc explica diagrames de classes UML, amb les diapositives 8–10. Els temps són una pauta de gravació ajustable.

**En pantalla:** Mostrar el diagrama d’Automovil amb els seus tres compartiments i assenyalar nom, atributs i operacions per torns. Usar la diapositiva interactiva per a traduir cada línia UML a Java. Després crear src/Conductor.java amb el codi dels apunts en una còpia de l’etapa 01-primer-objeto i mostrar les dues formes de dibuixar-lo: l’atribut dins de la caixa i l’associació amb rol i multiplicitat.

**Narració:**

> Abans de continuar programant, aprenguem a dibuixar una classe. UML és una notació estàndard per a descriure programes orientats a objectes, i el seu diagrama de classes mostra l’estructura sense escriure el codi. Una classe és una caixa amb tres parts: dalt el nom, al mig els atributs i baix les operacions. El signe menys significa privat i el més, públic. Fixeu-vos en l’ordre: en UML escrivim primer el nom i, després dels dos punts, el tipus; en Java el tipus va davant. Les operacions mostren els seus paràmetres amb el mateix format i acaben amb el tipus de retorn: acelerar rep incremento, de tipus int, i retorna void. El diagrama no diu com es calcula res ni quins valors té cada cotxe: és el plànol, no la fotografia. Ara una classe nova, Conductor. Té un nom, que és un String, i un cotxe, que és un Automovil: el tipus d’un atribut pot ser una classe que hem escrit. Podem escriure eixe atribut dins de la caixa o, si les dues classes estan en el diagrama, dibuixar una línia de Conductor a Automovil. Al costat d’Automovil posem el rol, menys coche, i la multiplicitat zero punt punt u: cada conductor té cap o un automòbil. La fletxa indica que el conductor coneix el seu cotxe, però el cotxe no guarda el seu conductor. Usem una forma o l’altra, mai les dues alhora. Finalment, Conductor no copia les dades del cotxe: el seu atribut ens permetrà arribar a un automòbil que existix per separat, com veurem amb les referències.

**Pausa i demostració:** Pausa de 5 segons: mostrar la línia «+ getMarca(): String» i demanar que diguen la seua declaració Java abans de revelar-la. Després preguntar què significa 0..1 al costat d’Automovil i si un automòbil sap qui el conduïx.

## 5. Crear i executar · 11:00–13:30

Este bloc explica crear i executar, amb les diapositives 11–12. Els temps són una pauta de gravació ajustable.

**En pantalla:** Obrir App.java de la mateixa etapa. Separar declaració i new en una còpia temporal. Executar l’etapa i mostrar Seat, 100 i false.

**Narració:**

> Declarar Automovil primero crea una variable local, però encara no construïx un cotxe. L’expressió new Automovil crea i inicialitza un objecte. L’assignació guarda la seua referència en primero. Una etiqueta no fabrica el joguet: ens permet trobar-lo. En escriure primero punt getMarca, triem l’objecte i li demanem una consulta. El mètode retorna Seat i println ho mostra. Ara creem un segon automòbil i comparem les dos referències: false, perquè hem realitzat dos creacions. Executem App, que conté main, no la classe del model. Si l’editor no reconeix Automovil, revisarem el nom del fitxer i la carpeta completa abans de canviar el disseny.

**Pausa i demostració:** Demanar que anticipe quants objectes existixen en assenyalar cada new. Executar i comparar l’eixida, sense canviar el resultat esperat perquè coincidisca amb un error.

## 6. Mètodes i estat que roman · 13:30–16:30

Este bloc explica mètodes i estat que roman, amb les diapositives 13–14. Els temps són una pauta de gravació ajustable.

**En pantalla:** Canviar al projecte independent 02-metodos. Mostrar la traça d’estat en la presentació i després executar App.

**Narració:**

> En esta segona etapa afegim velocidad i una operació per a accelerar. És una versió provisional: admet els increments positius menuts de la demostració, sense validar encara totes les regles. Primero rep vint i després deu. El paràmetre incremento canvia en cada crida; l’atribut velocidad conserva el resultat anterior. Per això acaba en trenta. El segon automòbil continua a zero perquè no hem cridat el seu mètode. És com prémer el comandament d’un únic joguet: no canvia el marcador de tots. Si escriguérem una variable velocidad local dins d’acelerar, cada crida tindria una variable nova i deixaríem de modificar l’estat que volíem conservar.

**Pausa i demostració:** Avançar i retrocedir la traça. Abans de l’últim pas preguntar per les dos velocitats; revelar 30 i 0 i executar el programa per a contrastar-ho.

## 7. Constructors i this · 16:30–20:00

Este bloc explica constructors i this, amb les diapositives 15–18. Els temps són una pauta de gravació ajustable.

**En pantalla:** Obrir 03-constructores. Mostrar paràmetres i atributs en columnes, les tres signatures i els valors Rojo, Blanco i 100. Mostrar el diagrama UML del constructor dels apunts.

**Narració:**

> Ara volem triar les dades de cada cotxe en crear-lo. El constructor té el mateix nom que la classe i no declara retorn, ni tan sols void. S’utilitza durant la creació amb new. En this punt marca igual a marca, l’esquerra és el buit de la fitxa de l’objecte i la dreta és la dada rebuda com a paràmetre. Si escrivim marca igual a marca, només assignem el paràmetre sobre si mateix. També podem oferir diverses formes de construir: tres arguments, dos o cap. El constructor de dos aporta el color Blanco i crida el de tres amb this i parèntesis. No confongues esta crida amb this punt marca. I recorda: el compilador només genera un constructor sense arguments quan no n’hem declarat cap. En el diagrama UML, els constructors s’escriuen en el compartiment d’operacions amb el nom de la classe i sense tipus de retorn.

**Pausa i demostració:** En una còpia aïllada, deixar només el constructor de tres arguments i intentar new Automovil(). Mostrar l’error de compilació, explicar la causa i tornar al projecte correcte.

## 8. Encapsular significa respectar regles · 20:00–24:00

Este bloc explica encapsular significa respectar regles, amb les diapositives 19–23. Els temps són una pauta de gravació ajustable.

**En pantalla:** Obrir 04-completo i centrar la vista en acelerar i setColor. Mantindre visible el diagrama 190 → petició 11 → rebuig. Després mostrar la validació del constructor.

**Narració:**

> En els apunts, açò és la versió 4 del model, la de les regles; en pantalla la veiem ja dins de 04-completo, que conté la versió final. Acelerar reemplaça el mètode provisional: ara retorna un booleà per a indicar acceptació o rebuig. El límit dos-cents és una regla didàctica de la nostra simulació, no una recomanació de conducció. Des de cent noranta queden deu: demanar onze ha de retornar false i deixar la velocitat en cent noranta. Comparem amb el marge disponible per a no calcular una suma que poguera desbordar. L’encapsulació s’assembla a un comandament: ocultem els cables, però també exigim que els botons respecten les seues regles. Frenar seguix la mateixa idea: rebutja quantitats no positives i mai deixa la velocitat per davall de zero. No creem un setter per cada atribut. Sí que permetem canviar el color, rebutjant null, buit i espais. El constructor també comprova les dades abans d’assignar-les: throw IllegalArgumentException assenyala que no pot completar-se una construcció vàlida. No desenvoluparem encara la gestió d’excepcions.

**Pausa i demostració:** Comparar per separat 190 + 10 i 190 + 11 des d’un estat inicial de 190 en cada assaig. Ressaltar || i explicar que no es crida trim sobre null.

## 9. Allò propi i allò compartit · 24:00–27:00

Este bloc explica allò propi i allò compartit, amb les diapositives 24–26. Els temps són una pauta de gravació ajustable.

**En pantalla:** Mostrar l’esquema static: una norma i dos marcadors. Obrir la constant i esPotenciaValida. L’exemple Contador es mostra en un projecte separat. Mostrar el diagrama UML amb els membres static subratllats dels apunts.

**Narració:**

> Cada automòbil conserva la seua velocitat. La norma del joc és compartida: per això VELOCIDAD_MAXIMA és static. També és final, per la qual cosa no podem reassignar-la. Però static per si sol no significa constant. En l’exemple separat Contador, dos objectes poden incrementar un únic total compartit. No mesura objectes vius, sinó crides a registrar. esPotenciaValida també és estàtic: només necessita l’argument i no un cotxe concret. En canvi, per a consultar velocitat hem de triar quin cotxe. main no disposa de this perquè no té un receptor implícit, però pot crear un automòbil i cridar els seus mètodes. Fer velocidad estàtica per a arreglar una crida seria barrejar els marcadors de tots. En un diagrama UML, la constant i esPotenciaValida apareixen subratllades perquè són static; velocidad no, perquè cada automòbil té la seua.

**Pausa i demostració:** Preguntar què hauria de compartir la flota: el límit o la velocitat actual. Revelar la diferència amb el diagrama i conservar els identificadors en tornar al codi.

## 10. Seguir referències i tractar null · 27:00–31:00

Este bloc explica seguir referències i tractar null, amb les diapositives 27–30. Els temps són una pauta de gravació ajustable.

**En pantalla:** Usar la traça alias. Partir sempre d’un Seat nou a zero. Animar fletxes entre variables i objectes, sense mostrar suposades adreces reals de memòria.

**Narració:**

> Donar una còpia de la clau d’un garatge no construïx un altre garatge. Automovil alias igual a primero copia una referència. Si accelerem mitjançant alias, primero veu el canvi perquè arriba al mateix objecte. Després new crea un segon automòbil i reassignem alias: primero continua apuntant a l’original. No hem vinculat les variables per sempre. Null significa que una referència no assenyala cap objecte; cridar getMarca sobre ella provoca NullPointerException. Posar una variable a null tampoc destruïx els altres àlies ni controla quan s’allibera memòria. En passar un cotxe a un mètode, Java copia la seua referència per valor: modificar l’objecte compartit s’observa fora, però reassignar el paràmetre no reassigna la variable de qui crida.

**Pausa i demostració:** Detindre la traça abans de la reassignació i demanar les dos velocitats finals. Mostrar després 20 i 5. L’exemple preparar del text comença de nou a zero i acaba amb el cotxe original a 10; anunciar eixe reinici.

## 11. Una flota en un array · 31:00–34:00

Este bloc explica una flota en un array, amb les diapositives 31–32. Els temps són una pauta de gravació ajustable.

**En pantalla:** Dibuixar tres caselles numerades i dos objectes separats. Omplir les fletxes només després d’executar cada new Automovil. Mostrar el for-each amb la comprovació de null.

**Narració:**

> Crear tres places d’aparcament no fabrica tres cotxes. New Automovil amb claudàtors i tres crea un array amb tres referències inicialment nul·les. Hem de crear els automòbils i guardar-los en les seues posicions. Per això la longitud pot ser tres encara que només hi haja dos cotxes. En recórrer-lo, comprovem que la referència no és null abans de cridar els seus mètodes. La variable auto del for-each rep la referència d’una casella: accelerar mitjançant ella canvia l’objecte. Reassignar auto, en canvi, no canvia la casella. Per a substituir una posició usem flota i el seu índex. També podem guardar la mateixa referència en diverses caselles; una casella ocupada no demostra que existisca un cotxe diferent.

**Pausa i demostració:** Preguntar què conté flota[2] abans de la comprovació. Revelar null i justificar per què no es crida getMarca en eixa volta.

## 12. Comprovar objectes amb JUnit · 34:00–38:00

Este bloc explica comprovar objectes amb JUnit, amb les diapositives 33–35. Els temps són una pauta de gravació ajustable.

**En pantalla:** Mostrar primer la classe d’un test inicial dels apunts; afegir després els dos mètodes d’exemple. Separar esta classe incremental de la bateria de 18 tests de referència.

**Narració:**

> Provar un objecte inclou comprovar el seu estat inicial i els seus canvis. Abans de cada prova, BeforeEach construïx un cotxe nou: així el segon assaig no depén d’on ha deixat el primer el seu joguet. El primer test comprova que velocidad comença en zero. Després afegim el rebuig des de cent noranta i la independència de dos automòbils. En el rebuig no és suficient rebre false: també verifiquem que la velocitat continua en cent noranta. En la independència n’accelerem un i comprovem que l’altre continua a zero. Si fem velocidad estàtica, este test descobrix l’error encara que el programa compile. Revisa sempre el comptador: l’exemple inicial en té un, amb estos dos afegits en té tres, i la bateria completa de referència en té díhuit. Zero tests no demostra que tot funcione.

**Pausa i demostració:** En una còpia temporal del model, canviar velocidad a static i executar el test d’independència. Explicar l’error i restaurar la classe correcta; no canviar l’esperat a 30.

## 13. Reunir les peces · 38:00–41:00

Este bloc explica reunir les peces, amb les diapositives 36–38. Els temps són una pauta de gravació ajustable.

**En pantalla:** Executar App de 04-completo i contrastar l’eixida amb els apunts. Mostrar l’esquema App–Automovil–AutomovilTest. Acabar assenyalant un objecte, una crida i una asserció relacionada.

**Narració:**

> L’aplicació final crea dos automòbils. El Seat accelera a trenta i frena fins a vint; el Renault accelera a vint. App mostra les dades, però Automovil decidix quines peticions són vàlides. Després una segona referència canvia el color del Seat a Azul: no s’ha creat una còpia. Demanar cent noranta punts més es rebutja i el Seat conserva vint. Hem connectat la descripció d’una classe amb objectes, estat, operacions i proves. En llegir un programa, pregunta sempre quina referència s’utilitza, quin objecte rep la crida i quins atributs canvia. Eixa forma de raonar és la base que necessitarem en les unitats següents, on abordarem herència i polimorfisme.

**Pausa i demostració:** Abans d’executar el canvi de color, deixar 5 segons per a anticipar Azul. Tancar amb el contrast entre codi i diagrama; no introduir sintaxi nova en el comiat.

## Comprovació abans de gravar

Verificar que les etapes compilen i que la demostració final produïx Seat: Rojo, 20; Renault: Blanco, 20; Azul; false; 20, en línies separades. Comprovar els comptadors de JUnit segons la classe usada i que el projecte correcte queda restaurat. La validació del codi no equival a haver gravat ni comprovat un vídeo final.
