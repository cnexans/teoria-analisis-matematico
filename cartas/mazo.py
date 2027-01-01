"""Datos de estudio, notación matemática y caras compartidas por HTML y PDF."""

import base64
import json
import re
import subprocess
import tomllib
from functools import cache
from html import escape
from pathlib import Path

from graficos import figure

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"
MODULES = ROOT / "node_modules"
REPO = "https://github.com/cnexans/teoria-analisis-matematico"
REVISION = "ae50f3fab1195e197fa5ebeac865f8b1ae52b3e4"
MODELOS = [[17, 1, 6, 22], [18, 3, 10, 21], [24, 13, 5, 9], [19, 7, 11, 15], [16, 8, 23, 20]]
CODIGO = re.compile(r"\b[LPHDT]\d+\b")


def read(path):
    return path.read_text(encoding="utf-8")


cartas = tomllib.loads(read(ROOT / "contenido/cartas.toml"))
pruebas = tomllib.loads(read(ROOT / "contenido/demostraciones.toml"))
teoremas = [k for k in cartas if k.startswith("T")]


def validar():
    if len(cartas) != 44 or len(teoremas) != 23 or set(pruebas) != set(teoremas):
        raise ValueError(
            "Se esperan 44 cartas con una demostración por cada uno de los 23 teoremas"
        )
    for k, p in pruebas.items():
        codigos = p["mesa"] + [paso["carta"] for paso in p["pasos"]]
        if faltan := set(codigos).difference(cartas):
            raise ValueError(f"{k} menciona cartas inexistentes {faltan}")
    for grupo in MODELOS:
        if any(f"T{n}" not in pruebas for n in grupo):
            raise ValueError(f"Modelo de final inválido {grupo}")


TEMAS = [
    ("#12625f", "#e1f2ed", "Completitud"),
    ("#185c87", "#e5f1f8", "Sucesiones"),
    ("#146b54", "#e2f2e7", "Continuidad"),
    ("#95402c", "#f9e9de", "Derivación"),
    ("#374f8f", "#e8ecfb", "Integración"),
]
APOYOS = {
    "L": ("#664390", "#f0e9f9", "Método lógico"),
    "D": ("#195c7e", "#e4f0f7", "Definición"),
    "P": ("#865113", "#faf0d9", "Proposición"),
    "H": ("#983961", "#f8e7ee", "Herramienta"),
}


def seccion(k):
    n = int(k[1:])
    if n <= 4:
        return 1
    if n <= 7:
        return 2
    if n <= 11 or n == 23:
        return 3
    return 4 if n <= 19 else 5


def palette(k):
    return TEMAS[seccion(k) - 1] if k.startswith("T") else APOYOS[k[0]]


def color(k):
    acento, fondo, _ = palette(k)
    return f"--ac:{acento};--wash:{fondo}"


def tema(k):
    return palette(k)[2]


def categoria(k):
    return "Teorema" if k.startswith("T") else tema(k)


def fuente(k):
    archivo = f"tex/sec{seccion(k)}.tex"
    for i, linea in enumerate(read(ROOT.parent / archivo).splitlines(), 1):
        if linea.startswith(r"\subsection{" + k + "."):
            return f"{REPO}/blob/{REVISION}/{archivo}#L{i}"
    raise ValueError(f"No se encontró {k} en {archivo}")


def encoded(path):
    return base64.b64encode(path.read_bytes()).decode("ascii")


@cache
def recursos():
    """Incorpora las fuentes y sus licencias para poder leer el mazo sin red."""
    dist = MODULES / "katex/dist"
    css = re.sub(
        r"src:url\(([^)]+\.woff2)\)[^}]+",
        lambda m: "src:url(data:font/woff2;base64," + encoded(dist / m[1]) + ') format("woff2")',
        read(dist / "katex.min.css"),
    )
    licencias = [read(MODULES / "katex/LICENSE")]
    for alias, nombre, prefijo in [
        ("Plex", "ibm-plex-sans", "IBMPlexSans"),
        ("Mono", "dm-mono", "DMMono"),
        ("Fraunces", "fraunces", "Fraunces"),
    ]:
        base = MODULES / "@expo-google-fonts" / nombre
        licencias.append(read(base / "LICENSE_FONT"))
        pesos = ["400Regular", "700Bold"] if alias == "Plex" else ["400Regular"]
        for peso in pesos:
            font = encoded(base / peso / f"{prefijo}_{peso}.ttf")
            css += (
                f"@font-face{{font-family:{alias};font-weight:{peso[:3]};"
                f'src:url(data:font/ttf;base64,{font}) format("truetype")}}\n'
            )
    return css + read(WEB / "base.css"), "\n".join(licencias).replace("--", "- -")


def documento(titulo, estilo, cuerpo, js=""):
    css, licencias = recursos()
    return (
        f'<!doctype html><html lang="es"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{escape(titulo)}</title><style>{css}{estilo}</style>"
        f"<body>{cuerpo}<script>{js}</script><!--\n{licencias}\n--></body></html>"
    )


@cache
def formulas():
    """Una llamada a KaTeX para todas las fórmulas distintas de la edición."""
    expresiones = set()
    for c in cartas.values():
        expresiones.update(c["formulas"])
        for texto in [c["pregunta"], c["concepto"], c["uso"], *c["conexiones"]]:
            expresiones.update(re.findall(r"\$(.*?)\$", texto))
    for p in pruebas.values():
        for texto in [
            p["idea"],
            p["enunciado"],
            p["pregunta"],
            p["respuesta"],
            *(paso["texto"] for paso in p["pasos"]),
        ]:
            expresiones.update(re.findall(r"\$(.*?)\$", texto))
    result = subprocess.run(
        ["node", str(WEB / "formulas.cjs")],
        input=json.dumps(sorted(expresiones)),
        stdout=subprocess.PIPE,
        check=True,
        encoding="utf-8",
    )
    return json.loads(result.stdout)


def ref(k):
    titulo = escape(cartas[k]["titulo"])
    return f'<a class="ref" href="#{k}" title="{titulo}">{k}</a>'


def rich(texto):
    partes = texto.split("$")
    if len(partes) % 2 == 0:
        raise ValueError(f"Expresión sin cerrar en {texto!r}")
    return "".join(
        f'<span role="math" aria-label="{escape(s)}">{formulas()[s]}</span>'
        if i % 2
        else CODIGO.sub(lambda m: ref(m[0]), escape(s))
        for i, s in enumerate(partes)
    )


def pasos(k):
    return [(escape(p["titulo"]), p["carta"], rich(p["texto"])) for p in pruebas[k]["pasos"]]


@cache
def caras(k):
    c = cartas[k]
    familia = tema(k) if k in pruebas else "Análisis real"
    header = (
        f'<div class="meta"><span class="id">{k}</span>{categoria(k)}'
        f'<span class="family">{familia}</span></div><h2>{escape(c["titulo"])}</h2>'
    )
    inicio = f'<div style="{color(k)}" data-code="{k}" class="face '
    dibujo = figure(k, c["titulo"] + ". " + c["pregunta"])
    frente = (
        inicio + f'front">{header}<div class="art">{dibujo}</div>'
        f'<div class="prompt"><div>{rich(c["pregunta"])}</div></div></div>'
    )
    formal = "".join(
        f'<div class="mathline" role="math" aria-label="{escape(s)}">{formulas()[s]}</div>'
        for s in c["formulas"]
    )
    accion = "Cómo demostrarlo" if k in pruebas else "Cómo usarla"
    links = "".join(f"<div>{rich(t)}</div>" for t in c["conexiones"])
    dorso = (
        inicio + f'back">{header}<div class="content"><div>{rich(c["concepto"])}</div>'
        f'<div class="math">{formal}</div><div><h4 class="label">{accion}</h4>{rich(c["uso"])}</div>'
        f'<div class="cross"><h4 class="label">Conexiones</h4>{links}</div></div></div>'
    )
    return frente, dorso
