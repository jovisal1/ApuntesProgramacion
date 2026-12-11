#!/usr/bin/env python3
"""Verifica las etapas, fragmentos y pruebas de POO sin modificar sus fuentes.

Uso: python3 scripts/verificar-poo.py --junit /ruta/al/junit-platform-console-standalone-1.13.4.jar
Sin --junit se comprueba todo excepto las pruebas JUnit.
Requiere Python 3, javac con --release 8, java y el JAR ya descargado.
"""
from pathlib import Path
import argparse
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
UNIT = "programacion-orientada-a-objetos"


def command(args, cwd, expected=0):
    result = subprocess.run(args, cwd=cwd, text=True, capture_output=True, timeout=45)
    output = result.stdout + result.stderr
    if expected == 0 and result.returncode != 0:
        raise RuntimeError(f"Falló {args[0]}:\n{output}")
    if expected != 0 and result.returncode == 0:
        raise RuntimeError(f"No se detectó el error deliberado: {args}")
    return output


def compile_java(files, folder, jar=None):
    args = ["javac", "--release", "8", "-encoding", "UTF-8", "-d", str(folder)]
    if jar:
        args += ["-cp", str(jar)]
    return command(args + [str(p) for p in files], folder)


def junit(jar, folder, count=None, fail=False):
    output = command(["java", "-jar", str(jar), "execute", "--class-path", str(folder),
                      "--scan-class-path", "--fail-if-no-tests", "--disable-ansi-colors"],
                     folder, expected=1 if fail else 0)
    if count is not None:
        assert re.search(rf"\b{count} tests found", output), output
        if not fail:
            assert re.search(rf"\b{count} tests successful", output), output
    return output


def blocks(lang, slug):
    folder = ROOT / "src/content/docs" / ("ca/guides" if lang == "ca" else "guides") / UNIT
    return re.findall(r"```java[^\n]*\n(.*?)```", (folder / f"{slug}.md").read_text(), re.S)


def write(folder, name, text):
    p = folder / name
    p.write_text(text)
    return p


def main(jar):
    with tempfile.TemporaryDirectory(prefix="poo-verificacion-") as tmp:
        tmp = Path(tmp)
        for lang in ("es", "ca"):
            base = ROOT / f"ejemplos/poo/{lang}"
            final = base / "04-completo/src/Automovil.java"
            original = final.read_text()
            outputs = {
                "01-primer-objeto": "Seat\n100\nfalse",
                "02-metodos": "30\n0",
                "03-constructores": "Seat\nBlanco\n100",
                "04-completo": "Seat: Rojo, 20\nRenault: Blanco, 20\nAzul\nfalse\n20",
            }
            for stage, expected in outputs.items():
                folder = tmp / lang / stage
                folder.mkdir(parents=True)
                compile_java(list((base / stage / "src").glob("*.java")), folder)
                output = command(["java", "-cp", str(folder), "App"], folder).strip()
                assert output == expected, (stage, output)
            print(f"{lang}: cuatro etapas compiladas y ejecutadas con salida comprobada.", flush=True)

            # Los archivos completos mostrados son exactamente los usados en las etapas.
            assert blocks(lang, "primera-clase")[0].strip() == (base / "01-primer-objeto/src/Automovil.java").read_text().strip()
            assert blocks(lang, "crear-y-utilizar-objetos")[1].strip() == (base / "01-primer-objeto/src/App.java").read_text().strip()
            assert blocks(lang, "metodos-de-instancia")[0].strip() == (base / "02-metodos/src/Automovil.java").read_text().strip()
            assert blocks(lang, "constructores-y-this")[0].strip() == (base / "03-constructores/src/Automovil.java").read_text().strip()
            complete = blocks(lang, "ejemplo-completo")
            assert complete[0].strip() == original.strip()
            assert complete[1].strip() == (base / "04-completo/src/App.java").read_text().strip()
            # La versión final se presenta completa en Miembros de instancia y de clase.
            assert blocks(lang, "miembros-de-instancia-y-de-clase")[0].strip() == original.strip()

            # Fragmentos de main en su versión de Automovil, compilados juntos por etapa.
            cases = [
                ("01-primer-objeto", blocks(lang, "clases-y-objetos")[0], "false"),
                ("01-primer-objeto", blocks(lang, "crear-y-utilizar-objetos")[0], "Seat"),
                ("02-metodos", blocks(lang, "metodos-de-instancia")[1], "30\n0"),
                ("03-constructores", blocks(lang, "constructores-y-this")[1], "Rojo\nBlanco\n100"),
                ("04-completo", "\n".join(blocks(lang, "referencias-y-null")[:2]), "20\ntrue\n20\n5"),
                ("04-completo", blocks(lang, "arrays-de-objetos")[0] + blocks(lang, "arrays-de-objetos")[2], "Seat\nRenault"),
                ("04-completo", blocks(lang, "arrays-de-objetos")[1] + blocks(lang, "arrays-de-objetos")[2], "Seat\nRenault"),
                ("04-completo", blocks(lang, "miembros-de-instancia-y-de-clase")[3], "20\n200"),
            ]
            for i, (stage, body, expected) in enumerate(cases):
                folder = tmp / lang / stage
                name = f"Fragmento{i}"
                source = write(folder, f"{name}.java", f"class {name} {{public static void main(String[] args){{{body}}}}}")
                compile_java([base / stage / "src/Automovil.java", source], folder)
                assert command(["java", "-cp", str(folder), name], folder).strip() == expected

            # Diagramas de clases UML: Conductor compila junto a la versión 1 y empieza sin coche ni nombre.
            uml = tmp / lang / "uml"
            uml.mkdir()
            conductor = blocks(lang, "diagramas-de-clases-uml")
            assert len(conductor) == 1
            prueba = write(uml, "PruebaConductor.java", """class PruebaConductor {
public static void main(String[] args) {
 Conductor c = new Conductor();
 Automovil coche = c.getCoche();
 if (coche != null || c.getNombre() != null) throw new AssertionError();
}}
""")
            compile_java([base / "01-primer-objeto/src/Automovil.java", write(uml, "Conductor.java", conductor[0]), prueba], uml)
            command(["java", "-cp", str(uml), "PruebaConductor"], uml)

            folder = tmp / lang / "extras"
            folder.mkdir()
            # Métodos sueltos y declaraciones con contexto mínimo explícito.
            enc = blocks(lang, "encapsulacion-y-acceso")
            stat = blocks(lang, "miembros-de-instancia-y-de-clase")
            # Encapsulación: acelerar, frenar, setColor y constructor sueltos; después la versión 4 completa.
            scope = "class Miembros { private int velocidad; private String color=\"Rojo\";" + "\n".join(enc[:3]) + "}"
            compile_java([final, write(folder, "Miembros.java", scope),
                          write(folder, "Contador.java", stat[1])], folder)
            version4 = enc[4]
            normalizar = lambda texto: [linea.strip() for linea in texto.strip().splitlines()]
            for pieza in enc[:4]:
                lineas = normalizar(pieza)
                completas = normalizar(version4)
                assert any(completas[i:i + len(lineas)] == lineas for i in range(len(completas))), pieza[:40]
            v4 = tmp / lang / "version4"
            v4.mkdir()
            comportamiento = write(v4, "Version4.java", '''class Version4 {
public static void main(String[] args) {
 Automovil a = new Automovil("Seat", "Rojo", 100);
 if (!a.acelerar(190) || a.acelerar(11) || a.getVelocidad() != 190) throw new AssertionError();
 if (!a.acelerar(10) || a.getVelocidad() != 200 || a.acelerar(Integer.MAX_VALUE)) throw new AssertionError();
 if (a.frenar(0) || !a.frenar(170) || a.getVelocidad() != 30) throw new AssertionError();
 if (!a.frenar(50) || a.getVelocidad() != 0 || !a.frenar(5) || a.getVelocidad() != 0) throw new AssertionError();
 if (a.setColor("   ") || a.setColor(null) || !a.setColor("Azul") || !a.getColor().equals("Azul")) throw new AssertionError();
 if (!new Automovil("Renault", 120).getColor().equals("Blanco") || new Automovil().getPotencia() != 100) throw new AssertionError();
 int invalidos = 0;
 try { new Automovil(null, "Rojo", 100); } catch (IllegalArgumentException error) { invalidos++; }
 try { new Automovil("Seat", "  ", 100); } catch (IllegalArgumentException error) { invalidos++; }
 try { new Automovil("Seat", 0); } catch (IllegalArgumentException error) { invalidos++; }
 if (invalidos != 3) throw new AssertionError();
}}
''')
            compile_java([write(v4, "Automovil.java", version4), comportamiento], v4)
            command(["java", "-cp", str(v4), "Version4"], v4)
            counter = write(folder, "ProgramaContador.java", "class ProgramaContador{public static void main(String[] args){" + stat[2] + "}}")
            compile_java([counter, folder / "Contador.java"], folder)
            assert command(["java", "-cp", str(folder), "ProgramaContador"], folder).strip() == "2"
            refs = blocks(lang, "referencias-y-null")
            params = write(folder, "PasoValor.java", "class PasoValor{" + refs[3] + '''
public static void main(String[] args){
Automovil coche=new Automovil("Seat","Rojo",100);
preparar(coche);
if(coche.getVelocidad()!=10) throw new AssertionError();
}}
''')
            edge = write(folder, "Limites.java", '''class Limites {
public static void main(String[] args) {
 Automovil a=new Automovil("Seat","Rojo",100);
 if(a.acelerar(Integer.MAX_VALUE)||a.getVelocidad()!=0)throw new AssertionError();
 if(!a.acelerar(200)||!a.frenar(Integer.MAX_VALUE)||a.getVelocidad()!=0)throw new AssertionError();
 int invalidos=0;
 try{new Automovil(null,"Rojo",100);}catch(IllegalArgumentException error){invalidos++;}
 try{new Automovil("Seat","   ",100);}catch(IllegalArgumentException error){invalidos++;}
 try{new Automovil("Seat","Rojo",0);}catch(IllegalArgumentException error){invalidos++;}
 if(invalidos!=3)throw new AssertionError();
 Automovil[] flota = new Automovil[3];
 flota[0]=a; flota[1]=a;
 for(Automovil auto:flota){auto=new Automovil();}
 if(flota[0]!=a||flota[1]!=a||flota[2]!=null)throw new AssertionError();
}}
''')
            compile_java([final, params, edge], folder)
            command(["java", "-cp", str(folder), "PasoValor"], folder)
            command(["java", "-cp", str(folder), "Limites"], folder)
            null = write(folder, "NullDeliberado.java", "class NullDeliberado{public static void main(String[] args){" + refs[2] + "}}")
            compile_java([final, null], folder)
            assert "NullPointerException" in command(["java", "-cp", str(folder), "NullDeliberado"], folder, expected=1)
            # Errores conceptuales que deben impedir compilar.
            for i, body in enumerate([
                "Automovil.getVelocidad();", "Automovil a = new Automovil(); a.velocidad = 30;",
                "Automovil a; System.out.println(a.getMarca());", "System.out.println(this);",
            ]):
                error = write(folder, f"Error{i}.java", f"class Error{i}{{public static void main(String[] args){{{body}}}}}")
                command(["javac", "--release", "8", "-cp", str(folder), "-d", str(folder), str(error)], folder, expected=1)
            default = write(folder, "SoloConstructor.java", "class SoloConstructor {SoloConstructor(int dato){} public static void main(String[] args){new SoloConstructor();}}")
            command(["javac", "--release", "8", str(default)], folder, expected=1)
            print(f"{lang}: fragmentos, Conductor (UML), versión 4, paso por valor, arrays y límites verificados; null y cinco errores de compilación detectados.", flush=True)

            if jar is None:
                print(f"{lang}: pruebas JUnit omitidas (no se indicó --junit).", flush=True)
                continue
            # Un test, tres tests incrementales y la batería de 18, en carpetas separadas.
            tutorial = blocks(lang, "probar-objetos-con-junit")
            for name, source, count in [
                ("inicial", tutorial[0], 1),
                ("incremental", tutorial[0].rstrip()[:-1] + tutorial[1] + "\n}", 3),
                ("completo", (base / "04-completo/test/AutomovilTest.java").read_text(), 18),
            ]:
                tests = tmp / lang / name
                tests.mkdir()
                path = write(tests, "AutomovilTest.java", source)
                compile_java([final, path], tests, jar)
                junit(jar, tests, count)
            tests = tmp / lang / "completo"
            mutations = {
                "velocidad compartida": original.replace("private int velocidad;", "private static int velocidad;"),
                "límite excluido": original.replace("incremento > VELOCIDAD_MAXIMA", "incremento >= VELOCIDAD_MAXIMA"),
                "aceptación de cero": original.replace("incremento <= 0", "incremento < 0"),
                "rechazo que modifica": original.replace("return false;\n        }\n        velocidad += incremento;", "velocidad = 201;\n            return false;\n        }\n        velocidad += incremento;"),
            }
            for label, mutated in mutations.items():
                assert mutated != original, label
                bad = write(tests, "Automovil.java", mutated)
                compile_java([bad], tests)
                output = junit(jar, tests, 18, fail=True)
                assert "tests failed" in output
            print(f"{lang}: 1, 3 y 18 tests correctos; cuatro variantes defectuosas detectadas.", flush=True)
    print("Verificación POO completada. No se modifica ningún fuente del proyecto.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--junit", type=Path,
                        help="JAR autónomo de JUnit; sin él se omiten solo las pruebas JUnit")
    args = parser.parse_args()
    if args.junit is not None and not args.junit.is_file():
        parser.error("No existe el JAR indicado; descárgalo según los apuntes de JUnit.")
    main(args.junit.resolve() if args.junit else None)
