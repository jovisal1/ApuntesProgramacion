#!/usr/bin/env python3
"""Genera los esquemas SVG de la unidad de POO en castellano y valenciano.

Uso: python3 scripts/generar-diagramas-poo.py

Escribe src/assets/poo/<nombre>-{es,ca}.svg y actualiza las copias que usan las
diapositivas en public/diapositivas/assets/poo-<nombre>-{es,ca}.svg cuando existen.

Código visual común a todos los esquemas (la forma y la etiqueta superior
distinguen cada elemento; el color solo refuerza):
- CLASE: borde discontinuo largo, fondo violeta claro.
- OBJETO: borde continuo grueso, fondo verde claro.
- VARIABLE: caja pequeña gris con un punto del que sale la flecha de la referencia.
- PARÁMETRO: borde discontinuo corto, fondo ámbar claro; existe solo durante la llamada.
- null: la casilla o variable muestra «null» y no tiene flecha.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "src/assets/poo"
SLIDES = ROOT / "public/diapositivas/assets"

INK = "#152e39"
SANS = "system-ui,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
STYLE = {
    "clase": dict(fill="#efedf8", stroke="#4b3f9e", dash="10 6", width=2.5, rx=12),
    "objeto": dict(fill="#e8f2ed", stroke="#005e57", dash=None, width=3, rx=14),
    "variable": dict(fill="#f1efe8", stroke="#5f5e5a", dash=None, width=2, rx=6),
    "parametro": dict(fill="#fbf1df", stroke="#8a5300", dash="5 4", width=2, rx=6),
    "neutro": dict(fill="#ffffff", stroke="#8a8a84", dash=None, width=2, rx=10),
    "rechazo": dict(fill="#fbeaea", stroke="#a32d2d", dash=None, width=2.5, rx=10),
    "acepta": dict(fill="#eaf3de", stroke="#3b6d11", dash=None, width=2.5, rx=10),
    "marco": dict(fill="none", stroke="#8a8a84", dash="3 5", width=2, rx=14),
}
TAG = {
    "clase": ("CLASE", "CLASSE"), "objeto": ("OBJETO", "OBJECTE"),
    "variable": ("VARIABLE", "VARIABLE"), "parametro": ("PARÁMETRO", "PARÀMETRE"),
}


class Svg:
    def __init__(self, width, height, title, desc):
        self.w, self.h, self.parts = width, height, []
        self.title, self.desc = title, desc

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=20, bold=False, mono=False, anchor="start", fill=INK, italic=False):
        attrs = f'x="{x}" y="{y}" font-size="{size}"'
        if bold:
            attrs += ' font-weight="700"'
        if italic:
            attrs += ' font-style="italic"'
        if mono:
            attrs += f' font-family="{MONO}"'
        if anchor != "start":
            attrs += f' text-anchor="{anchor}"'
        if fill != INK:
            attrs += f' fill="{fill}"'
        if s.startswith(" "):
            attrs += ' xml:space="preserve" style="white-space:pre"'
        self.add(f"<text {attrs}>{escape(s)}</text>")

    def box(self, x, y, w, h, kind, lang=0, tag=None, title=None, lines=(), mono=True, title_mono=False):
        st = STYLE[kind]
        dash = f' stroke-dasharray="{st["dash"]}"' if st["dash"] else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{st["rx"]}" fill="{st["fill"]}" '
                 f'stroke="{st["stroke"]}" stroke-width="{st["width"]}"{dash}/>')
        cy = y + 26
        label = tag if tag is not None else (TAG[kind][lang] if kind in TAG else None)
        if label:
            self.text(x + 16, cy, label, size=14, bold=True, fill=st["stroke"])
            cy += 30
        if title:
            self.text(x + 16, cy, title, size=21, bold=True, mono=title_mono)
            cy += 30
        for line in lines:
            self.text(x + 16, cy, line, size=19, mono=mono)
            cy += 28
        return cy

    def dot(self, x, y):
        self.add(f'<circle cx="{x}" cy="{y}" r="6" fill="{INK}"/>')

    def arrow(self, points, dashed=False, color=INK, label=None, at=None):
        d = "M" + " L".join(f"{px} {py}" for px, py in points)
        dash = ' stroke-dasharray="7 6"' if dashed else ""
        marker = "g" if color != INK else "a"
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.5"{dash} marker-end="url(#{marker})"/>')
        if label:
            lx, ly = at if at else ((points[0][0] + points[-1][0]) / 2, (points[0][1] + points[-1][1]) / 2)
            self.pill(lx, ly, label)

    def pill(self, cx, cy, s, mono=False):
        width = len(s) * (10 if mono else 8.6) + 20
        self.add(f'<rect x="{cx - width / 2:.0f}" y="{cy - 15}" width="{width:.0f}" height="30" rx="15" '
                 f'fill="#fffefa" stroke="#c9c7bd" stroke-width="1.5"/>')
        self.text(cx, cy + 6, s, size=16, mono=mono, anchor="middle")

    def render(self):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                f'aria-labelledby="title desc"><title id="title">{escape(self.title)}</title>'
                f'<desc id="desc">{escape(self.desc)}</desc>'
                '<defs><marker id="a" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">'
                f'<path d="M0 0L10 5L0 10Z" fill="{INK}"/></marker>'
                '<marker id="g" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">'
                '<path d="M0 0L10 5L0 10Z" fill="#8a8a84"/></marker></defs>'
                f'<rect width="{self.w}" height="{self.h}" rx="14" fill="#fffefa"/>'
                f'<g font-family="{SANS}" fill="{INK}">')
        return head + "".join(self.parts) + "</g></svg>\n"


def t(es, ca, lang):
    return es if lang == 0 else ca


def variable(s, x, y, name, lang, w=150, value=None):
    """Variable con su nombre; devuelve el punto de salida de la flecha."""
    s.box(x, y, w, 92, "variable", lang)
    s.text(x + 16, y + 62, name, size=20, bold=True, mono=True)
    if value is not None:
        s.text(x + w - 16, y + 62, value, size=19, mono=True, anchor="end", italic=True)
        return None
    s.dot(x + w - 22, y + 56)
    return (x + w - 22, y + 56)


# ---------------------------------------------------------------- esquemas

def modelo(lang):
    s = Svg(960, 500, t("Una clase y dos objetos independientes", "Una classe i dos objectes independents", lang),
            t("La clase Automovil describe atributos y operaciones. Con new se crean dos objetos con los mismos datos iniciales; "
              "primero apunta al que tiene velocidad 30 y segundo al que sigue en 0.",
              "La classe Automovil descriu atributs i operacions. Amb new es creen dos objectes amb les mateixes dades inicials; "
              "primero apunta al que té velocitat 30 i segundo al que continua en 0.", lang))
    s.box(290, 20, 380, 140, "clase", lang, title="Automovil",
          lines=["marca, color, potencia,", "velocidad · acelerar(…)"])
    s.box(50, 220, 330, 130, "objeto", lang, title="Seat · Rojo · 100", lines=["velocidad = 30"], title_mono=False)
    s.box(580, 220, 330, 130, "objeto", lang, title="Seat · Rojo · 100", lines=["velocidad = 0"])
    s.arrow([(400, 162), (260, 214)], label="new", at=(330, 188))
    s.arrow([(560, 162), (700, 214)], label="new", at=(630, 188))
    p = variable(s, 140, 395, "primero", lang)
    s.arrow([p, (p[0], 358)])
    p = variable(s, 670, 395, "segundo", lang)
    s.arrow([p, (p[0], 358)])
    return s


def clase(lang):
    s = Svg(620, 350, t("Estructura de la primera clase", "Estructura de la primera classe", lang),
            t("Diagrama UML de Automovil: tres atributos privados y tres consultas públicas.",
              "Diagrama UML d'Automovil: tres atributs privats i tres consultes públiques.", lang))
    s.add('<rect x="20" y="15" width="580" height="320" rx="12" fill="#efedf8" stroke="#4b3f9e" stroke-width="2.5"/>')
    s.add('<path d="M20 70h580M20 195h580" stroke="#4b3f9e" stroke-width="2"/>')
    s.text(310, 52, "Automovil", size=26, bold=True, anchor="middle")
    for i, line in enumerate(["− marca: String", "− color: String", "− potencia: int"]):
        s.text(40, 105 + 35 * i, line, size=23, mono=True)
    for i, line in enumerate(["+ getMarca(): String", "+ getColor(): String", "+ getPotencia(): int"]):
        s.text(40, 235 + 35 * i, line, size=23, mono=True)
    return s


def creacion(lang):
    s = Svg(960, 330, t("Declarar, crear y asignar", "Declarar, crear i assignar", lang),
            t("Tres pasos: declarar la variable primero, que aún no tiene valor; crear un objeto con new; "
              "y guardar en primero la referencia que apunta a ese objeto.",
              "Tres passos: declarar la variable primero, que encara no té valor; crear un objecte amb new; "
              "i guardar en primero la referència que apunta a eixe objecte.", lang))
    heads = [(20, t("1. Declarar", "1. Declarar", lang), "Automovil primero;"),
             (300, t("2. Crear el objeto", "2. Crear l'objecte", lang), "new Automovil()"),
             (580, t("3. Guardar la referencia", "3. Guardar la referència", lang), "primero = new …;")]
    for x, head, code in heads:
        s.text(x, 42, head, size=21, bold=True)
        s.text(x, 74, code, size=19, mono=True)
    s.add('<path d="M285 30V300M565 30V300" stroke="#d9d7cd" stroke-width="2"/>')
    variable(s, 30, 130, "primero", lang, w=230, value=t("sin valor", "sense valor", lang))
    s.box(310, 115, 240, 130, "objeto", lang, title="Seat · Rojo", lines=["potencia = 100"])
    p = variable(s, 585, 130, "primero", lang, w=130)
    s.box(745, 115, 205, 130, "objeto", lang, title="Seat · Rojo", lines=["potencia = 100"])
    s.arrow([p, (737, p[1])])
    return s


def estado(lang):
    s = Svg(960, 330, t("Traza: el parámetro cambia, el atributo se conserva",
                        "Traça: el paràmetre canvia, l'atribut es conserva", lang),
            t("Tabla de traza. Tras crear dos objetos, ambas velocidades valen 0. primero.acelerar(20): incremento vale 20 y "
              "la velocidad de primero pasa de 0 a 20. primero.acelerar(10): incremento vale 10 y pasa de 20 a 30. "
              "segundo sigue en 0.",
              "Taula de traça. Després de crear dos objectes, les dos velocitats valen 0. primero.acelerar(20): incremento val 20 i "
              "la velocitat de primero passa de 0 a 20. primero.acelerar(10): incremento val 10 i passa de 20 a 30. "
              "segundo continua en 0.", lang))
    cols = [(20, 330), (350, 170), (520, 210), (730, 210)]
    heads = [(t("Instrucción", "Instrucció", lang), None, "neutro"),
             ("incremento", TAG["parametro"][lang], "parametro"),
             ("primero", t("velocidad (atributo)", "velocitat (atribut)", lang), "objeto"),
             ("segundo", t("velocidad (atributo)", "velocitat (atribut)", lang), "objeto")]
    y0, hh, rh = 20, 70, 56
    for (x, w), (head, sub, kind) in zip(cols, heads):
        st = STYLE[kind]
        dash = f' stroke-dasharray="{st["dash"]}"' if st["dash"] else ""
        s.add(f'<rect x="{x}" y="{y0}" width="{w}" height="{hh}" fill="{st["fill"]}" stroke="{st["stroke"]}" stroke-width="2"{dash}/>')
        s.text(x + w / 2, y0 + (30 if sub else 43), head, size=20, bold=True, anchor="middle", mono=head != heads[0][0])
        if sub:
            s.text(x + w / 2, y0 + 56, sub, size=15, anchor="middle", fill=st["stroke"])
    rows = [("2 × new Automovil()", "—", "0", "0", False),
            ("primero.acelerar(20)", "20", "0 → 20", "0", True),
            ("primero.acelerar(10)", "10", "20 → 30", "0", True)]
    for r, (ins, inc, a, b, changed) in enumerate(rows):
        y = y0 + hh + r * rh
        for c, ((x, w), value) in enumerate(zip(cols, (ins, inc, a, b))):
            kind = ("neutro", "parametro", "objeto", "objeto")[c]
            st = STYLE[kind]
            strong = (c == 2 and changed) or (c == 1 and changed)
            fill = st["fill"] if strong else "#ffffff"
            dash = ' stroke-dasharray="5 4"' if kind == "parametro" else ""
            s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{rh}" fill="{fill}" stroke="#b9b7ad" stroke-width="1.5"{dash}/>')
            s.text(x + (16 if c == 0 else w / 2), y + 36, value, size=20, mono=True, bold=strong,
                   anchor="start" if c == 0 else "middle")
    y = y0 + hh + 3 * rh + 40
    s.text(20, y, t("El parámetro incremento existe solo durante cada llamada;",
                    "El paràmetre incremento només existix durant cada crida;", lang), size=18)
    s.text(20, y + 28, t("el atributo velocidad permanece en su objeto entre llamadas.",
                         "l'atribut velocidad roman en el seu objecte entre crides.", lang), size=18)
    return s


def constructor(lang):
    s = Svg(960, 330, t("Del argumento al atributo", "De l'argument a l'atribut", lang),
            t("La llamada new Automovil(\"Seat\", \"Rojo\", 100) pasa tres argumentos a los parámetros del constructor; "
              "this.marca = marca copia cada valor en el atributo del objeto que se está creando.",
              "La crida new Automovil(\"Seat\", \"Rojo\", 100) passa tres arguments als paràmetres del constructor; "
              "this.marca = marca copia cada valor en l'atribut de l'objecte que s'està creant.", lang))
    s.box(10, 60, 200, 200, "neutro", lang, tag=t("LLAMADA", "CRIDA", lang),
          lines=["new Automovil(", '  "Seat",', '  "Rojo",', "  100)"])
    s.box(290, 60, 230, 200, "parametro", lang, lines=['marca = "Seat"', 'color = "Rojo"', "potencia = 100"])
    s.text(405, 245, t("solo durante el constructor", "només durant el constructor", lang), size=15,
           anchor="middle", fill="#8a5300")
    s.box(670, 40, 275, 240, "objeto", lang, tag=t("OBJETO = this", "OBJECTE = this", lang),
          title=None, lines=['marca = "Seat"', 'color = "Rojo"', "potencia = 100", "velocidad = 0"])
    s.arrow([(214, 160), (282, 160)])
    s.arrow([(524, 160), (662, 160)])
    s.pill(593, 160, "this.x = x", mono=True)
    return s


def encapsulacion(lang):
    s = Svg(960, 390, t("Acelerar valida antes de cambiar el estado", "Accelerar valida abans de canviar l'estat", lang),
            t("Con velocidad 190, el margen hasta 200 es 10. acelerar(11) no cabe: devuelve false y la velocidad sigue en 190. "
              "acelerar(10) cabe: devuelve true y la velocidad pasa a 200.",
              "Amb velocitat 190, el marge fins a 200 és 10. acelerar(11) no cap: retorna false i la velocitat continua en 190. "
              "acelerar(10) cap: retorna true i la velocitat passa a 200.", lang))
    s.box(20, 135, 230, 120, "objeto", lang, lines=["velocidad = 190"])
    s.box(300, 120, 260, 150, "neutro", lang, tag=t("COMPROBACIÓN", "COMPROVACIÓ", lang),
          title=t("margen libre", "marge lliure", lang), lines=["200 − 190 = 10"])
    s.box(620, 20, 320, 160, "rechazo", lang, tag=t("✗ NO CABE", "✗ NO CAP", lang), title="acelerar(11)",
          lines=["11 > 10", "return false;", "velocidad = 190"])
    s.box(620, 210, 320, 160, "acepta", lang, tag=t("✓ CABE", "✓ CAP", lang), title="acelerar(10)",
          lines=["10 ≤ 10", "return true;", "velocidad = 200"])
    s.arrow([(254, 195), (292, 195)])
    s.arrow([(564, 170), (612, 110)])
    s.arrow([(564, 220), (612, 285)])
    return s


def static(lang):
    s = Svg(960, 440, t("Clase compartida, estado propio", "Classe compartida, estat propi", lang),
            t("La clase Automovil guarda una única constante VELOCIDAD_MAXIMA = 200 que comparten todos los objetos. "
              "Cada objeto guarda su propia velocidad: el Seat 30 y el Renault 0.",
              "La classe Automovil guarda una única constant VELOCIDAD_MAXIMA = 200 que compartixen tots els objectes. "
              "Cada objecte guarda la seua pròpia velocitat: el Seat 30 i el Renault 0.", lang))
    s.box(250, 20, 460, 150, "clase", lang, title="Automovil",
          lines=["VELOCIDAD_MAXIMA = 200"])
    s.text(266, 152, t("static: una sola copia para la clase", "static: una sola còpia per a la classe", lang), size=17,
           fill="#4b3f9e")
    s.box(40, 270, 380, 140, "objeto", lang, title='marca = "Seat"', lines=["velocidad = 30"], title_mono=True)
    s.box(540, 270, 380, 140, "objeto", lang, title='marca = "Renault"', lines=["velocidad = 0"], title_mono=True)
    s.text(56, 398, t("instancia: una por objeto", "instància: una per objecte", lang), size=17, fill="#005e57")
    s.text(556, 398, t("instancia: una por objeto", "instància: una per objecte", lang), size=17, fill="#005e57")
    s.arrow([(230, 264), (380, 176)], dashed=True, label=t("comparte", "compartix", lang), at=(305, 220))
    s.arrow([(730, 264), (580, 176)], dashed=True, label=t("comparte", "compartix", lang), at=(655, 220))
    return s


def referencias(lang):
    s = Svg(960, 330, t("Dos referencias, un objeto", "Dues referències, un objecte", lang),
            t("Solo hay un new: las variables primero y alias apuntan al mismo objeto Seat, que tiene velocidad 20. "
              "Un cambio hecho mediante alias se observa desde primero.",
              "Només hi ha un new: les variables primero i alias apunten al mateix objecte Seat, que té velocitat 20. "
              "Un canvi fet mitjançant alias s'observa des de primero.", lang))
    p1 = variable(s, 60, 30, "primero", lang, w=180)
    p2 = variable(s, 60, 200, "alias", lang, w=180)
    s.box(560, 85, 340, 160, "objeto", lang, title="Seat · Rojo · 100",
          lines=["velocidad = 20", t("un solo new", "un sol new", lang)])
    s.arrow([p1, (552, 140)])
    s.arrow([p2, (552, 195)])
    return s


def reasignacion(lang):
    s = Svg(960, 400, t("Reasignar una variable no cambia las demás", "Reassignar una variable no canvia les altres", lang),
            t("Antes: primero y alias apuntan al Seat. Después de alias = new Automovil(\"Renault\", 120) y alias.acelerar(5): "
              "primero sigue apuntando al Seat con velocidad 20 y alias apunta al Renault nuevo con velocidad 5.",
              "Abans: primero i alias apunten al Seat. Després d'alias = new Automovil(\"Renault\", 120) i alias.acelerar(5): "
              "primero continua apuntant al Seat amb velocitat 20 i alias apunta al Renault nou amb velocitat 5.", lang))
    s.text(20, 40, t("Antes", "Abans", lang), size=22, bold=True)
    s.text(500, 40, t("Después", "Després", lang), size=22, bold=True)
    s.text(500, 70, "alias = new Automovil(…);", size=18, mono=True)
    s.add('<path d="M480 20V380" stroke="#d9d7cd" stroke-width="2"/>')
    for ox, after in ((0, False), (480, True)):
        p1 = variable(s, ox + 20, 100, "primero", lang, w=150)
        p2 = variable(s, ox + 20, 250, "alias", lang, w=150)
        s.box(ox + 245, 90, 215, 120, "objeto", lang, title="Seat", lines=["velocidad = 20"])
        s.arrow([p1, (ox + 238, p1[1])])
        if after:
            s.box(ox + 245, 240, 215, 120, "objeto", lang, title="Renault", lines=["velocidad = 5"])
            s.arrow([p2, (ox + 238, p2[1])])
        else:
            s.arrow([p2, (ox + 238, 180)])
    return s


def paso_argumentos(lang):
    s = Svg(960, 430, t("Pasar una referencia a un método", "Passar una referència a un mètode", lang),
            t("main tiene la variable coche y preparar tiene el parámetro auto, que recibe una copia de la referencia. "
              "Ambos apuntan primero al mismo Seat, que acelera a 10. Después auto se reasigna a un Renault nuevo, que acelera a 50; "
              "coche sigue apuntando al Seat.",
              "main té la variable coche i preparar té el paràmetre auto, que rep una còpia de la referència. "
              "Tots dos apunten primer al mateix Seat, que accelera a 10. Després auto es reassigna a un Renault nou, que accelera a 50; "
              "coche continua apuntant al Seat.", lang))
    s.box(20, 20, 270, 160, "marco", lang, tag=None)
    s.text(40, 52, "main", size=20, bold=True, mono=True)
    p1 = variable(s, 50, 70, "coche", lang, w=200)
    s.box(670, 20, 270, 160, "marco", lang, tag=None)
    s.text(690, 52, "preparar(auto)", size=20, bold=True, mono=True)
    s.box(700, 70, 200, 92, "parametro", lang)
    s.text(716, 132, "auto", size=20, bold=True, mono=True)
    s.dot(878, 126)
    s.box(130, 270, 300, 130, "objeto", lang, title="Seat", lines=["velocidad = 10"])
    s.box(530, 270, 300, 130, "objeto", lang, title=t("Renault (nuevo)", "Renault (nou)", lang), lines=["velocidad = 50"])
    s.arrow([p1, (p1[0], 230), (280, 230), (280, 262)])
    s.arrow([(878, 126), (878, 220), (680, 220), (680, 262)])
    s.arrow([(872, 132), (420, 262)], dashed=True, color="#8a8a84",
            label=t("antes de reasignar", "abans de reassignar", lang), at=(610, 196))
    return s


def array(lang):
    s = Svg(960, 420, t("Crear casillas no crea automóviles", "Crear caselles no crea automòbils", lang),
            t("La variable flota apunta a un array de longitud 3. La casilla 0 apunta al Seat, la casilla 1 al Renault "
              "y la casilla 2 contiene null: no apunta a ningún automóvil.",
              "La variable flota apunta a un array de longitud 3. La casella 0 apunta al Seat, la casella 1 al Renault "
              "i la casella 2 conté null: no apunta a cap automòbil.", lang))
    p = variable(s, 20, 30, "flota", lang, w=150)
    s.box(250, 20, 470, 150, "objeto", lang, tag=t("OBJETO ARRAY · length = 3", "OBJECTE ARRAY · length = 3", lang))
    for i in range(3):
        x = 270 + i * 145
        s.add(f'<rect x="{x}" y="62" width="135" height="90" rx="4" fill="#ffffff" stroke="#005e57" stroke-width="2"/>')
        s.text(x + 10, 88, f"[{i}]", size=18, mono=True, bold=True)
        if i < 2:
            s.dot(x + 67, 120)
        else:
            s.text(x + 67, 130, "null", size=20, mono=True, anchor="middle", italic=True)
    s.arrow([p, (242, p[1])])
    s.box(60, 270, 330, 120, "objeto", lang, title="Seat · Rojo · 100", lines=["velocidad = 0"])
    s.box(470, 270, 380, 120, "objeto", lang, title="Renault · Blanco · 120", lines=["velocidad = 0"])
    s.arrow([(337, 126), (230, 262)])
    s.arrow([(482, 126), (620, 262)])
    return s


def pruebas(lang):
    s = Svg(960, 320, t("Cada prueba empieza con un objeto nuevo", "Cada prova comença amb un objecte nou", lang),
            t("Antes de cada test, @BeforeEach crea un automóvil nuevo con velocidad 0. El test llama a acelerar(30) "
              "y la aserción comprueba que la velocidad es 30. Para el siguiente test se vuelve a crear otro objeto.",
              "Abans de cada test, @BeforeEach crea un automòbil nou amb velocitat 0. El test crida acelerar(30) "
              "i l'asserció comprova que la velocitat és 30. Per al test següent es torna a crear un altre objecte.", lang))
    s.box(15, 30, 285, 190, "neutro", lang, tag=t("1. PREPARAR", "1. PREPARAR", lang), title="@BeforeEach",
          lines=["auto = new", "  Automovil(…);", "velocidad = 0"])
    s.box(338, 30, 285, 190, "neutro", lang, tag=t("2. EJECUTAR", "2. EXECUTAR", lang), title="@Test",
          lines=["auto.acelerar(30);", "velocidad = 30"])
    s.box(660, 30, 285, 190, "acepta", lang, tag=t("3. COMPROBAR", "3. COMPROVAR", lang), title="assertEquals",
          lines=[t("esperado: 30", "esperat: 30", lang), t("obtenido: 30", "obtingut: 30", lang),
                 t("✓ test superado", "✓ test superat", lang)], mono=False)
    s.arrow([(303, 125), (330, 125)])
    s.arrow([(626, 125), (652, 125)])
    s.text(480, 275, t("↻ Se repite para cada @Test con un automóvil nuevo",
                       "↻ Es repetix per a cada @Test amb un automòbil nou", lang), size=19, anchor="middle")
    return s


def flujo(lang):
    s = Svg(960, 240, t("Tres clases con responsabilidades distintas", "Tres classes amb responsabilitats diferents", lang),
            t("App usa Automovil para crear y coordinar la flota y muestra resultados. Automovil guarda el estado privado y "
              "aplica las reglas. AutomovilTest prueba las promesas de Automovil.",
              "App usa Automovil per a crear i coordinar la flota i mostra resultats. Automovil guarda l'estat privat i "
              "aplica les regles. AutomovilTest prova les promeses d'Automovil.", lang))
    s.box(10, 30, 240, 170, "clase", lang, title="App",
          lines=[t("crea objetos", "crea objectes", lang), t("coordina llamadas", "coordina crides", lang),
                 t("muestra resultados", "mostra resultats", lang)], mono=False)
    s.box(360, 30, 240, 170, "clase", lang, title="Automovil",
          lines=[t("estado privado", "estat privat", lang), t("reglas del contrato", "regles del contracte", lang)], mono=False)
    s.box(710, 30, 240, 170, "clase", lang, title="AutomovilTest",
          lines=[t("prepara objetos", "prepara objectes", lang), t("comprueba promesas", "comprova promeses", lang)],
          mono=False)
    s.arrow([(254, 125), (352, 125)], label="usa", at=(303, 90))
    s.arrow([(706, 125), (608, 125)], label=t("prueba", "prova", lang), at=(657, 90))
    return s


# ------------------------------------------------------------ diagramas UML
# Notación UML estándar (distinta del código visual de los esquemas de objetos):
# caja con tres compartimentos, borde continuo, miembros static subrayados.
UML_FILL, UML_STROKE = "#efedf8", "#4b3f9e"


def uml_class(s, x, y, w, name, attrs, ops, size=20, underline=()):
    """Dibuja una clase UML y devuelve (x, y, w, h). underline: miembros static."""
    line = size + 12
    h_name, h_attrs, h_ops = 52, max(1, len(attrs)) * line + 18, max(1, len(ops)) * line + 18
    h = h_name + h_attrs + h_ops
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{UML_FILL}" stroke="{UML_STROKE}" stroke-width="2.5"/>')
    s.add(f'<path d="M{x} {y + h_name}h{w}M{x} {y + h_name + h_attrs}h{w}" stroke="{UML_STROKE}" stroke-width="2"/>')
    s.text(x + w / 2, y + 34, name, size=size + 4, bold=True, anchor="middle")
    cy = y + h_name + 12 + size
    for text in attrs:
        uml_member(s, x + 18, cy, text, size, text in underline)
        cy += line
    cy = y + h_name + h_attrs + 12 + size
    for text in ops:
        uml_member(s, x + 18, cy, text, size, text in underline)
        cy += line
    return x, y, w, h


def uml_member(s, x, y, text, size, underline):
    s.text(x, y, text, size=size, mono=True)
    if underline:
        # Subrayado con la propia fuente: text-decoration se ajusta al ancho real del texto.
        s.parts[-1] = s.parts[-1].replace("<text ", '<text text-decoration="underline" ', 1)


def callout(s, x1, y1, x2, y2, label, anchor="start"):
    s.add(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#8a5300" stroke-width="1.6" stroke-dasharray="4 4"/>')
    s.add(f'<circle cx="{x1}" cy="{y1}" r="4" fill="#8a5300"/>')
    s.text(x2 + (8 if anchor == "start" else -8), y2 + 6, label, size=17, anchor=anchor, fill="#8a5300")


def uml_partes(lang):
    s = Svg(960, 560, t("Partes de un diagrama de clase UML", "Parts d'un diagrama de classe UML", lang),
            t("Clase Automovil en UML con tres compartimentos: nombre; atributos privados marca, color, potencia y "
              "velocidad; y operaciones públicas getMarca(): String, getVelocidad(): int y acelerar(incremento: int): void. "
              "Debajo se desglosan dos líneas: en «− velocidad: int» el signo indica visibilidad, después va el nombre y, "
              "tras los dos puntos, el tipo; en «+ acelerar(incremento: int): void» aparecen visibilidad, nombre, "
              "parámetros entre paréntesis y tipo de retorno.",
              "Classe Automovil en UML amb tres compartiments: nom; atributs privats marca, color, potencia i velocidad; "
              "i operacions públiques getMarca(): String, getVelocidad(): int i acelerar(incremento: int): void. "
              "Davall es desglossen dues línies: en «− velocidad: int» el signe indica visibilitat, després va el nom i, "
              "després dels dos punts, el tipus; en «+ acelerar(incremento: int): void» apareixen visibilitat, nom, "
              "paràmetres entre parèntesis i tipus de retorn.", lang))
    uml_class(s, 30, 20, 520, "Automovil",
              ["− marca: String", "− color: String", "− potencia: int", "− velocidad: int"],
              ["+ getMarca(): String", "+ getVelocidad(): int", "+ acelerar(incremento: int): void"])
    callout(s, 552, 46, 600, 46, t("1. nombre de la clase", "1. nom de la classe", lang))
    callout(s, 552, 150, 600, 150, t("2. atributos (datos)", "2. atributs (dades)", lang))
    callout(s, 552, 280, 600, 280, t("3. operaciones (métodos)", "3. operacions (mètodes)", lang))
    s.add('<path d="M20 378H940" stroke="#d9d7cd" stroke-width="2"/>')
    size, cw = 24, 24 * 0.6

    def anatomy(x, y, text, parts):
        s.text(x, y, text, size=size, mono=True, bold=True)
        for k, (start, end, label) in enumerate(parts):
            x1, x2 = x + start * cw, x + end * cw - 3
            yb = y + 12
            s.add(f'<path d="M{x1:.0f} {yb}v8H{x2:.0f}v-8" fill="none" stroke="#8a5300" stroke-width="2"/>')
            ly = y + 48 + (k % 2) * 30
            s.add(f'<path d="M{(x1 + x2) / 2:.0f} {yb + 8}V{ly - 18}" stroke="#8a5300" stroke-width="1.4"/>')
            s.text((x1 + x2) / 2, ly, label, size=16, anchor="middle", fill="#8a5300")

    vis, nom = t("visibilidad", "visibilitat", lang), t("nombre", "nom", lang)
    anatomy(40, 430, "− velocidad: int", [(0, 1, vis), (2, 11, nom), (11, 16, t("tipo", "tipus", lang))])
    anatomy(370, 430, "+ acelerar(incremento: int): void",
            [(0, 1, vis), (2, 10, nom), (10, 27, t("parámetros", "paràmetres", lang)),
             (27, 33, t("tipo de retorno", "tipus de retorn", lang))])
    return s


def uml_conductor(lang):
    s = Svg(960, 270, t("Atributo de otra clase dentro de la caja", "Atribut d'una altra classe dins de la caixa", lang),
            t("Clase Conductor en UML con los atributos privados nombre: String y coche: Automovil, y las operaciones "
              "getNombre(): String y getCoche(): Automovil. El tipo del atributo coche es otra clase.",
              "Classe Conductor en UML amb els atributs privats nombre: String i coche: Automovil, i les operacions "
              "getNombre(): String i getCoche(): Automovil. El tipus de l'atribut coche és una altra classe.", lang))
    uml_class(s, 30, 30, 460, "Conductor", ["− nombre: String", "− coche: Automovil"],
              ["+ getNombre(): String", "+ getCoche(): Automovil"])
    callout(s, 300, 128, 560, 128, t("el tipo es otra clase", "el tipus és una altra classe", lang))
    s.text(560, 175, t("Útil si Automovil no aparece", "Útil si Automovil no apareix", lang), size=17)
    s.text(560, 200, t("en el mismo diagrama.", "en el mateix diagrama.", lang), size=17)
    return s


def uml_asociacion(lang):
    s = Svg(960, 320, t("Asociación entre Conductor y Automovil", "Associació entre Conductor i Automovil", lang),
            t("Conductor, con el atributo nombre, se une con una línea terminada en flecha a Automovil. Junto a Automovil "
              "aparecen el rol − coche y la multiplicidad 0..1: cada conductor tiene ninguno o un automóvil. "
              "La flecha indica que Conductor conoce su coche; Automovil no guarda su conductor.",
              "Conductor, amb l'atribut nombre, s'unix amb una línia acabada en fletxa a Automovil. Al costat d'Automovil "
              "apareixen el rol − coche i la multiplicitat 0..1: cada conductor té cap o un automòbil. "
              "La fletxa indica que Conductor coneix el seu cotxe; Automovil no guarda el seu conductor.", lang))
    _, _, _, h1 = uml_class(s, 20, 40, 330, "Conductor", ["− nombre: String"],
                            ["+ getNombre(): String", "+ getCoche(): Automovil"], size=18)
    uml_class(s, 640, 40, 300, "Automovil", ["− marca: String", "− color: String"],
              ["+ getMarca(): String"], size=18)
    y = 40 + 26
    s.add(f'<path d="M350 {y + 70}H632" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    s.add(f'<path d="M616 {y + 60}L636 {y + 70}L616 {y + 80}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    s.text(624, y + 52, "− coche", size=19, mono=True, anchor="end")
    s.text(624, y + 102, "0..1", size=19, mono=True, anchor="end", bold=True)
    s.text(480, 270, t("rol (nombre del atributo) y multiplicidad junto a la clase destino",
                       "rol (nom de l'atribut) i multiplicitat al costat de la classe destí", lang), size=17, anchor="middle",
           fill="#8a5300")
    s.text(480, 298, t("la flecha: Conductor conoce su coche; Automovil no conoce al conductor",
                       "la fletxa: Conductor coneix el seu cotxe; Automovil no coneix el conductor", lang), size=17,
           anchor="middle", fill="#8a5300")
    return s


def uml_constructor(lang):
    s = Svg(960, 450, t("Constructores en un diagrama UML", "Constructors en un diagrama UML", lang),
            t("Clase Automovil de la versión 3 en UML. En el compartimento de operaciones aparecen primero tres "
              "constructores con el nombre de la clase y sin tipo de retorno: Automovil(marca: String, color: String, "
              "potencia: int), Automovil(marca: String, potencia: int) y Automovil(). Después, getMarca(): String, "
              "getVelocidad(): int y acelerar(incremento: int): void.",
              "Classe Automovil de la versió 3 en UML. En el compartiment d'operacions apareixen primer tres constructors "
              "amb el nom de la classe i sense tipus de retorn: Automovil(marca: String, color: String, potencia: int), "
              "Automovil(marca: String, potencia: int) i Automovil(). Després, getMarca(): String, getVelocidad(): int "
              "i acelerar(incremento: int): void.", lang))
    uml_class(s, 30, 20, 900, "Automovil",
              ["− marca: String", "− color: String", "− potencia: int", "− velocidad: int"],
              ["+ Automovil(marca: String, color: String, potencia: int)", "+ Automovil(marca: String, potencia: int)",
               "+ Automovil()", "+ getMarca(): String", "+ getVelocidad(): int", "+ acelerar(incremento: int): void"],
              size=19)
    s.add('<path d="M712 226h10v88h-10" fill="none" stroke="#8a5300" stroke-width="2"/>')
    s.text(736, 256, t("constructores:", "constructors:", lang), size=17, fill="#8a5300", bold=True)
    s.text(736, 280, t("nombre de la clase,", "nom de la classe,", lang), size=17, fill="#8a5300")
    s.text(736, 304, t("sin tipo de retorno", "sense tipus de retorn", lang), size=17, fill="#8a5300")
    return s


def uml_static(lang):
    s = Svg(960, 330, t("Miembros static en un diagrama UML", "Membres static en un diagrama UML", lang),
            t("Clase Automovil final en UML. El atributo VELOCIDAD_MAXIMA: int = 200 {readOnly} y la operación "
              "esPotenciaValida(potencia: int): boolean aparecen subrayados porque son static. velocidad: int, "
              "getVelocidad(): int y acelerar(incremento: int): boolean no están subrayados: son de instancia.",
              "Classe Automovil final en UML. L'atribut VELOCIDAD_MAXIMA: int = 200 {readOnly} i l'operació "
              "esPotenciaValida(potencia: int): boolean apareixen subratllats perquè són static. velocidad: int, "
              "getVelocidad(): int i acelerar(incremento: int): boolean no estan subratllats: són d'instància.", lang))
    static_attr = "+ VELOCIDAD_MAXIMA: int = 200 {readOnly}"
    static_op = "+ esPotenciaValida(potencia: int): boolean"
    uml_class(s, 30, 20, 640, "Automovil", [static_attr, "− marca: String", "− velocidad: int"],
              [static_op, "+ getVelocidad(): int", "+ acelerar(incremento: int): boolean"], size=19,
              underline=(static_attr, static_op))
    callout(s, 650, 98, 690, 98, t("subrayado: static", "subratllat: static", lang))
    s.text(698, 128, t("{readOnly}: final", "{readOnly}: final", lang), size=17, fill="#8a5300")
    callout(s, 650, 210, 690, 210, t("subrayado: static", "subratllat: static", lang))
    s.text(698, 266, t("Sin subrayar: de instancia", "Sense subratllar: d'instància", lang), size=17, fill="#8a5300")
    s.text(698, 290, t("(datos de cada objeto u", "(dades de cada objecte o", lang), size=17, fill="#8a5300")
    s.text(698, 314, t("operaciones sobre un objeto)", "operacions sobre un objecte)", lang), size=17, fill="#8a5300")
    return s


DIAGRAMAS = {
    "modelo": modelo, "clase": clase, "creacion": creacion, "estado": estado, "constructor": constructor,
    "encapsulacion": encapsulacion, "static": static, "referencias": referencias, "reasignacion": reasignacion,
    "paso-argumentos": paso_argumentos, "array": array, "pruebas": pruebas, "flujo": flujo,
    "uml-partes": uml_partes, "uml-conductor": uml_conductor, "uml-asociacion": uml_asociacion,
    "uml-constructor": uml_constructor, "uml-static": uml_static,
}

# Esquemas nuevos que también usan las diapositivas (los demás se copian si ya existen allí).
EN_DIAPOSITIVAS = {"uml-partes", "uml-asociacion"}

if __name__ == "__main__":
    for name, build in DIAGRAMAS.items():
        for lang, suffix in ((0, "es"), (1, "ca")):
            svg = build(lang).render()
            (ASSETS / f"{name}-{suffix}.svg").write_text(svg)
            copy = SLIDES / f"poo-{name}-{suffix}.svg"
            if copy.exists() or name in EN_DIAPOSITIVAS:
                copy.write_text(svg)
    print(f"{len(DIAGRAMAS) * 2} esquemas generados en {ASSETS.relative_to(ROOT)}")
