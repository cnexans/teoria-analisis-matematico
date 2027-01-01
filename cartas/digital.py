"""Empaqueta el visor, la mesa y las demostraciones en un HTML autónomo."""

import json
from html import escape
from string import Template

from mazo import (
    CODIGO,
    MODELOS,
    REPO,
    WEB,
    caras,
    cartas,
    categoria,
    color,
    documento,
    fuente,
    pasos,
    pruebas,
    read,
    ref,
    rich,
    tema,
    teoremas,
)


def ficha(k):
    c = cartas[k]
    enlaces = CODIGO.findall(" ".join(c["conexiones"] + [c["uso"]]))
    frente, dorso = caras(k)
    ficha = {
        "title": escape(c["titulo"]),
        "links": list(dict.fromkeys(enlaces)),
        "front": frente,
        "back": dorso,
        "style": color(k),
        "group": tema(k),
        "find": " ".join(
            [c["titulo"], k, c["concepto"], c["uso"], tema(k), categoria(k), c["pregunta"]]
        ),
    }
    if k in pruebas:
        p = pruebas[k]
        ficha.update(
            steps=pasos(k),
            source=fuente(k),
            idea=rich(p["idea"]),
            statement=rich(p["enunciado"]),
            question=rich(p["pregunta"]),
            answer=rich(p["respuesta"]),
            mesa=p["mesa"],
        )
    return ficha


def aplicacion(ajustes):
    orden = teoremas + [k for k in cartas if k not in pruebas]
    mazo = {k: ficha(k) for k in orden}
    grupos = dict.fromkeys(tema(k) for k in orden)
    cuerpo = Template(read(WEB / "aplicacion.html")).substitute(
        opciones="".join(f"<option>{s}</option>" for s in grupos),
        repositorio=REPO,
        modelos=" ".join(
            f'<button class="slim" data-model="{i}">Modelo {i + 1}</button>'
            for i in range(len(MODELOS))
        ),
        **{k: ref(k) for k in cartas},
    )
    data = json.dumps(mazo, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    js = f"const deck={data};const exams={json.dumps(MODELOS)};\n" + read(WEB / "digital.js")
    return documento(
        "Análisis real · Cartas de demostración", ajustes + read(WEB / "digital.css"), cuerpo, js
    )
