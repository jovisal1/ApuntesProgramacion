# Pla confirmat: classes i objectes

Abast confirmat el 24 de novembre de 2026. Unitat independent de dotze pàgines (tretze des de l’11/12/2026, amb la pàgina d’UML), es/ca, amb Automovil com a fil conductor. Herència i polimorfisme s’estudiaran després. Sense apartat independent d’activitats ni proves de comprensió intercalades.

1. Introducció
2. Classes i objectes
3. La nostra primera classe
4. Diagrames de classes UML
5. Crear i utilitzar objectes
6. Mètodes d’instància
7. Constructors i this
8. Encapsulació i accés
9. Membres d’instància i de classe
10. Referències, assignació i null
11. Arrays d’objectes
12. Provar objectes amb JUnit
13. Exemple complet integrat

Quatre etapes executables independents. La versió provisional d’accelerar retorna void i té precondicions; la final retorna boolean i valida el rang 0..200. El límit és una regla didàctica, no una norma de trànsit. Constructors amb validació mínima i IllegalArgumentException explicada sense desenvolupar gestió d’excepcions. No fixar el JDK docent segons la màquina local.

Suports: esquemes SVG per idioma en src/assets/poo, generats amb scripts/generar-diagramas-poo.py; els dotze originals també estan en la carpeta estàtica de diapositives i els de reassignació i pas d’arguments només en els apunts; presentacions de 38 diapositives per idioma en public/diapositivas; guions docs/guiones/poo.{es,ca}.md amb tretze blocs i narració utilitzable. Sense enllaços de diapositives en els apunts ni en el menú. El revisor independent comprovarà els tres suports i les traduccions.

Fonts consultades:

- [Document aportat](https://docs.google.com/document/d/1bQyR_wxOcFbOXlbZ5h6BuHrHE1MGq_d585kjusPlvR0/edit?tab=t.0): llegit mitjançant exportació de text.
- [Sergarb1, classes i objectes](https://sergarb1.github.io/ApuntesProgramacion/09-poo-clases-objetos/): índex i seqüència consultats; no es copien activitats ni format.
- [Oracle: constructors](https://docs.oracle.com/javase/tutorial/java/javaOO/constructors.html) i [membres de classe](https://docs.oracle.com/javase/tutorial/java/javaOO/classvars.html).
- [RA del mòdul 0485](https://www.boe.es/eli/es/rd/2023/05/29/405): verificació docent, sense afegir la frase de referència retirada en els apunts.

Correccions conceptuals respecte a la font: constructor predeterminat només si no es declara cap constructor; el constructor no és un mètode ordinari ni té retorn implícit; this referencia l’objecte, static no significa genèric i les referències no són adreces manipulables. La forma this(...) al principi es tria per compatibilitat, sense formular una regla universal sobre versions recents.

Ampliació de l’11 de desembre de 2026, demanada i confirmada pel professor: pàgina «Diagrames de classes UML» just després de «La nostra primera classe» (ordre 4; les següents avancen un lloc, tretze pàgines). Contingut: compartiments, visibilitat, `nom: tipus`, operacions amb paràmetres i retorn, taula UML ↔ Java, i `Conductor` amb `coche: Automovil` dibuixat com a atribut o com a associació amb rol `- coche`, fletxa de navegabilitat i multiplicitat `0..1`. La notació del constructor s’afig en «Constructors i this» i la de `static` (subratllat, `{readOnly}`) en «Membres d’instància i de classe». Agregació, composició i herència queden fora. Cinc esquemes UML nous en el generador; tres diapositives noves (38 per idioma), una amb traducció interactiva UML → Java en `poo.js`; bloc 4 nou en el guió (41 minuts). `Conductor` es verifica amb `verificar-poo.py`.

Revisió del 24 de novembre de 2026, demanada pel professor: versions numerades d’`Automovil` (1, 2, 3, 4 i final) amb títol de fitxer i línies ressaltades; la versió 4 reunix contracte, `acelerar`, `frenar`, `setColor` i constructor validat en Encapsulació; la final es presenta en Membres i les pàgines posteriors hi remeten. La versió 3 conserva `acelerar` provisional. Esquemes regenerats amb `scripts/generar-diagramas-poo.py` i codi visual comú; nous esquemes de reassignació i pas d’arguments només en els apunts. Les quatre etapes executables es mantenen; la versió 4 es verifica amb el script. Sense capçaleres de recorregut, activitats ni enllaços a descarregables. L’alumnat no executa des del terminal: els apunts i els README d’exemples expliquen l’execució amb VS Code. Validació d’esta revisió: `verificar-poo.py` superat sense JUnit (sense JAR disponible); build i revisió en navegador pendents.

Ajust sol·licitat: explicar el concepte de POO abans de l’exemple conductor. Introducció amb definició de paradigma/objecte i reproductor de música; distingir estat, comportament i consulta/canvi abans de presentar classes i Automovil. Mateix ordre en les 35 diapositives i en el bloc inicial del guió.

## Validació i revisió de tancament

Compilació de 109 pàgines superada. Les quatre etapes es compilaren amb JDK 24 i compatibilitat `--release 8`, sense fixar amb això la versió docent. S’executaren els programes i fragments; es detectaren l’error deliberat de null i cinc errors de compilació. Passaren les bateries d’1, 3 i 18 tests per idioma i es detectaren quatre implementacions defectuoses. Verificador reproduïble: `scripts/verificar-poo.py`.

Revisades les 24 pàgines en navegador, castellà i valencià, clar/fosc i amplàries 1440/390; imatges i absència de desbordament de pàgina comprovades. Després de l’ampliació conceptual es repetí la revisió de les dos introduccions i de les 70 diapositives actuals: teclat, límits, respostes, revelats i dos traces amb reinici. Comprovats enllaços locals, paritat de SVG i còpia estàtica. L’UML final es renderitzà i s’inspeccionà després de millorar-ne la llegibilitat.

Revisió independent dels tres suports i traduccions tancada sense incidències pendents després de corregir un possible camp duplicat, el reinici d’una traça i un separador UML. El revisor comprovà els fonts i reutilitzà l’evidència del principal; no duplicà les execucions. Es verificaren estructura TOML i les tres skills. L’atenció real de l’alumnat no s’ha mesurat; s’entrega un guió, no un vídeo gravat. No s’ha comprovat ací l’execució amb botons de VS Code: les proves Java s’executaren per CLI.
