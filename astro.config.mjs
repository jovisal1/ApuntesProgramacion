// @ts-check
import { defineConfig } from "astro/config";
import starlight from "@astrojs/starlight";
import starlightThemeNova from "starlight-theme-nova";

// https://astro.build/config
export default defineConfig({
  site: "https://jovisal1.github.io",
  base: "/ApuntesProgramacion",
  integrations: [
    starlight({
      plugins: [starlightThemeNova()],
      customCss: ["./src/styles/custom.css"],
      title: {
        es: "Programación 1DAW-1DAM",
        ca: "Programació 1DAW-1DAM",
      },
      defaultLocale: "root",
      locales: {
        root: { label: "Castellano", lang: "es" },
        ca: { label: "Valencià", lang: "ca" },
      },
      social: [
        {
          icon: "github",
          label: "GitHub",
          href: "https://github.com/withastro/starlight",
        },
      ],
      sidebar: [
        {
          label: "Inicio",
          translations: { ca: "Inici" },
          slug: "",
        },
        {
          label: "Unidades",
          translations: { ca: "Unitats" },
          items: [
            {
              label: "Introducción a la programación",
              translations: { ca: "Introducció a la programació" },
              items: [
                {
                  label: "Introducción",
                  translations: { ca: "Introducció" },
                  slug: "guides/introduccion-a-la-programacion",
                },
                {
                  label: "Algoritmos y programas",
                  translations: { ca: "Algoritmes i programes" },
                  slug: "guides/introduccion-a-la-programacion/algoritmos-y-programas",
                },
                {
                  label: "PSeInt: de los algoritmos a la práctica",
                  translations: { ca: "PSeInt: dels algoritmes a la pràctica" },
                  slug: "guides/introduccion-a-la-programacion/pseint",
                },
              ],
            },
            {
              label: "Introducción a Java",
              translations: { ca: "Introducció a Java" },
              items: [
                {
                  label: "Introducción",
                  translations: { ca: "Introducció" },
                  slug: "guides/introduccion-a-java",
                },
                {
                  label: "Historia y características de Java",
                  translations: { ca: "Història i característiques de Java" },
                  slug: "guides/introduccion-a-java/historia-y-caracteristicas",
                },
                {
                  label: "Tipos de datos, variables y constantes",
                  translations: { ca: "Tipus de dades, variables i constants" },
                  slug: "guides/introduccion-a-java/tipos-de-datos-variables-y-mas",
                },
                {
                  label: "Operadores y expresiones",
                  translations: { ca: "Operadors i expressions" },
                  slug: "guides/introduccion-a-java/operadores-y-expresiones",
                },
                {
                  label: "Cadenas de texto y conversiones",
                  translations: { ca: "Cadenes de text i conversions" },
                  slug: "guides/introduccion-a-java/cadenas-de-texto-y-conversiones",
                },
                {
                  label: "Estructuras de control",
                  translations: { ca: "Estructures de control" },
                  collapsed: true,
                  items: [
                    {
                      label: "Introducción",
                      translations: { ca: "Introducció" },
                      slug: "guides/introduccion-a-java/estructuras-de-control",
                    },
                    {
                      label: "Estructuras de selección",
                      translations: { ca: "Estructures de selecció" },
                      slug: "guides/introduccion-a-java/estructuras-de-control/estructuras-de-seleccion",
                    },
                    {
                      label: "Estructuras de iteración",
                      translations: { ca: "Estructures d’iteració" },
                      slug: "guides/introduccion-a-java/estructuras-de-control/estructuras-de-iteracion",
                    },
                    {
                      label: "Estructuras de salto",
                      translations: { ca: "Estructures de salt" },
                      slug: "guides/introduccion-a-java/estructuras-de-control/estructuras-de-salto",
                    },
                  ],
                },
                {
                  label: "Entrada y salida de datos",
                  translations: { ca: "Entrada i eixida de dades" },
                  collapsed: true,
                  items: [
                    {
                      label: "Introducción",
                      translations: { ca: "Introducció" },
                      slug: "guides/introduccion-a-java/entrada-y-salida-de-datos",
                    },
                    {
                      label: "Salida por consola",
                      translations: { ca: "Eixida per consola" },
                      slug: "guides/introduccion-a-java/entrada-y-salida-de-datos/salida-por-consola",
                    },
                    {
                      label: "Entrada con Scanner",
                      translations: { ca: "Entrada amb Scanner" },
                      slug: "guides/introduccion-a-java/entrada-y-salida-de-datos/entrada-con-scanner",
                    },
                    {
                      label: "Tokens, líneas y decimales",
                      translations: { ca: "Tokens, línies i decimals" },
                      slug: "guides/introduccion-a-java/entrada-y-salida-de-datos/tokens-lineas-y-decimales",
                    },
                    {
                      label: "Validación de entradas",
                      translations: { ca: "Validació d’entrades" },
                      slug: "guides/introduccion-a-java/entrada-y-salida-de-datos/validacion-de-entradas",
                    },
                    {
                      label: "Ejemplos completos",
                      translations: { ca: "Exemples complets" },
                      slug: "guides/introduccion-a-java/entrada-y-salida-de-datos/ejemplos-completos",
                    },
                    {
                      label: "Ventanas con JOptionPane",
                      translations: { ca: "Finestres amb JOptionPane" },
                      slug: "guides/introduccion-a-java/entrada-y-salida-de-datos/ventanas-con-joptionpane",
                    },
                  ],
                },
                {
                  label: "Arrays",
                  collapsed: true,
                  items: [
                    {
                      label: "Introducción",
                      translations: { ca: "Introducció" },
                      slug: "guides/introduccion-a-java/arrays",
                    },
                    {
                      label: "Declarar, crear y recorrer arrays",
                      translations: { ca: "Declarar, crear i recórrer arrays" },
                      slug: "guides/introduccion-a-java/arrays/declarar-crear-y-recorrer",
                    },
                    {
                      label: "Resolver problemas con arrays",
                      translations: { ca: "Resoldre problemes amb arrays" },
                      slug: "guides/introduccion-a-java/arrays/resolver-problemas",
                    },
                    {
                      label: "Arrays multidimensionales",
                      translations: { ca: "Arrays multidimensionals" },
                      slug: "guides/introduccion-a-java/arrays/arrays-multidimensionales",
                    },
                    {
                      label: "La clase java.util.Arrays",
                      translations: { ca: "La classe java.util.Arrays" },
                      slug: "guides/introduccion-a-java/arrays/clase-arrays",
                    },
                    {
                      label: "Errores frecuentes y repaso",
                      translations: { ca: "Errors freqüents i repàs" },
                      slug: "guides/introduccion-a-java/arrays/errores-y-repaso",
                    },
                  ],
                },
              ],
            },
            {
              label: "Funciones en Java",
              translations: { ca: "Funcions en Java" },
              collapsed: true,
              items: [
                {
                  label: "Introducción",
                  translations: { ca: "Introducció" },
                  slug: "guides/funciones-en-java",
                },
                {
                  label: "Declaración y llamada",
                  translations: { ca: "Declaració i crida" },
                  slug: "guides/funciones-en-java/declaracion-y-llamada",
                },
                {
                  label: "Flujo de ejecución",
                  translations: { ca: "Flux d’execució" },
                  slug: "guides/funciones-en-java/flujo-de-ejecucion",
                },
                {
                  label: "Ámbito de las variables",
                  translations: { ca: "Àmbit de les variables" },
                  slug: "guides/funciones-en-java/ambito-de-las-variables",
                },
                {
                  label: "Paso de argumentos",
                  translations: { ca: "Pas d’arguments" },
                  slug: "guides/funciones-en-java/paso-de-argumentos",
                },
                {
                  label: "Sobrecarga y varargs",
                  translations: { ca: "Sobrecàrrega i varargs" },
                  slug: "guides/funciones-en-java/sobrecarga-y-varargs",
                },
                {
                  label: "Recursión",
                  translations: { ca: "Recursió" },
                  slug: "guides/funciones-en-java/recursion",
                },
              ],
            },
            {
              label: "Testing con JUnit",
              translations: { ca: "Testing amb JUnit" },
              collapsed: true,
              items: [
                {
                  label: "Introducción",
                  translations: { ca: "Introducció" },
                  slug: "guides/testing-con-junit",
                },
                {
                  label: "Preparar el proyecto",
                  translations: { ca: "Preparar el projecte" },
                  slug: "guides/testing-con-junit/preparar-proyecto",
                },
                {
                  label: "Primera prueba",
                  translations: { ca: "Primera prova" },
                  slug: "guides/testing-con-junit/primera-prueba",
                },
                {
                  label: "Ejecutar las pruebas",
                  translations: { ca: "Executar les proves" },
                  slug: "guides/testing-con-junit/ejecutar-pruebas",
                },
                {
                  label: "Elegir casos de prueba",
                  translations: { ca: "Triar casos de prova" },
                  slug: "guides/testing-con-junit/casos-de-prueba",
                },
                {
                  label: "Métodos de aserción",
                  translations: { ca: "Mètodes d’asserció" },
                  slug: "guides/testing-con-junit/aserciones",
                },
                {
                  label: "Ciclo de vida",
                  translations: { ca: "Cicle de vida" },
                  slug: "guides/testing-con-junit/ciclo-de-vida",
                },
                {
                  label: "Fallos y correcciones",
                  translations: { ca: "Errors i correccions" },
                  slug: "guides/testing-con-junit/fallos-y-correcciones",
                },
              ],
            },
            {
              "label": "Programación orientada a objetos",
              "translations": {
                "ca": "Programació orientada a objectes"
              },
              "collapsed": true,
              "items": [
                {
                  "label": "Introducción",
                  "translations": {
                    "ca": "Introducció"
                  },
                  "slug": "guides/programacion-orientada-a-objetos"
                },
                {
                  "label": "Clases y objetos",
                  "translations": {
                    "ca": "Classes i objectes"
                  },
                  "slug": "guides/programacion-orientada-a-objetos/clases-y-objetos"
                },
                {
                  "label": "Nuestra primera clase",
                  "translations": {
                    "ca": "La nostra primera classe"
                  },
                  "slug": "guides/programacion-orientada-a-objetos/primera-clase"
                },
                {
                  "label": "Diagramas de clases UML",
                  "translations": {
                    "ca": "Diagrames de classes UML"
                  },
                  "slug": "guides/programacion-orientada-a-objetos/diagramas-de-clases-uml"
                },
                {
                  "label": "Crear y utilizar objetos",
                  "translations": {
                    "ca": "Crear i utilitzar objectes"
                  },
                  "slug": "guides/programacion-orientada-a-objetos/crear-y-utilizar-objetos"
                },
                {
                  "label": "Métodos de instancia",
                  "translations": {
                    "ca": "Mètodes d’instància"
                  },
                  "slug": "guides/programacion-orientada-a-objetos/metodos-de-instancia"
                },
                {
                  "label": "Constructores y this",
                  "translations": {
                    "ca": "Constructors i this"
                  },
                  "slug": "guides/programacion-orientada-a-objetos/constructores-y-this"
                },
                {
                  "label": "Encapsulación y acceso",
                  "translations": {
                    "ca": "Encapsulació i accés"
                  },
                  "slug": "guides/programacion-orientada-a-objetos/encapsulacion-y-acceso"
                },
                {
                  "label": "Miembros de instancia y de clase",
                  "translations": {
                    "ca": "Membres d’instància i de classe"
                  },
                  "slug": "guides/programacion-orientada-a-objetos/miembros-de-instancia-y-de-clase"
                },
                {
                  "label": "Referencias, asignación y null",
                  "translations": {
                    "ca": "Referències, assignació i null"
                  },
                  "slug": "guides/programacion-orientada-a-objetos/referencias-y-null"
                },
                {
                  "label": "Arrays de objetos",
                  "translations": {
                    "ca": "Arrays d’objectes"
                  },
                  "slug": "guides/programacion-orientada-a-objetos/arrays-de-objetos"
                },
                {
                  "label": "Probar objetos con JUnit",
                  "translations": {
                    "ca": "Provar objectes amb JUnit"
                  },
                  "slug": "guides/programacion-orientada-a-objetos/probar-objetos-con-junit"
                },
                {
                  "label": "Ejemplo completo integrado",
                  "translations": {
                    "ca": "Exemple complet integrat"
                  },
                  "slug": "guides/programacion-orientada-a-objetos/ejemplo-completo"
                }
              ]
            },
          ],
        },
      ],
    }),
  ],
});
