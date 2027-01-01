"""Construye el mazo, la guía y la aplicación a partir de los mismos datos."""

import argparse
import os
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

import pymupdf
from mazo import ROOT, WEB, caras, cartas, documento, read, teoremas, validar
from playwright.sync_api import sync_playwright
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from digital import aplicacion
from guia import guia

MAZO = ROOT / "pdf/Cartas-de-analisis-real.pdf"
GUIA = ROOT / "pdf/Guia-de-demostraciones.pdf"
HTML = ROOT / "Analisis-real.html"


def navegador(playwright):
    return playwright.chromium.launch(
        executable_path=os.getenv("CHROMIUM_PATH"), args=["--font-render-hinting=none"]
    )


def hojas():
    ids = list(cartas)
    return [ids[i : i + 4] for i in range(0, len(ids), 4)]


def imprimible():
    paginas = []
    lotes = hojas()
    for n, grupo in enumerate(lotes, 1):
        # Al girar el A4 por el borde largo, se intercambian las columnas.
        for lado, nombre in enumerate(["ANVERSOS", "REVERSOS"]):
            orden = [grupo[i] for i in (1, 0, 3, 2)] if lado else grupo
            contenido = "".join(caras(k)[lado] for k in orden)
            pie = (
                "Recorta por las marcas del anverso"
                if lado
                else "Doble cara · Borde largo · Escala 100 %"
            )
            paginas.append(
                f'<section class="sheet"><div class="paperhead">ANÁLISIS REAL &nbsp; / &nbsp; {nombre}'
                f' &nbsp; · &nbsp; {n:02d} / {len(lotes)}</div>{contenido}<div class="paperfoot">{pie}</div></section>'
            )
    return documento(
        "Análisis real · 44 cartas de demostración", read(WEB / "impresion.css"), "".join(paginas)
    )


def marcas():
    """Marcas fuera del área de corte. Se imprimen solo en los anversos."""
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4, invariant=1)
    c.setLineWidth(0.43)
    c.setStrokeColorRGB(0.31, 0.4, 0.44)
    ancho, alto = A4
    # 348 × 500 px por carta con separación de 16 px a 72/96 puntos por px.
    for dx in (-267, -6, 6, 267):
        for dy in (-381, -6, 6, 381):
            x, y = ancho / 2 + dx, alto / 2 + dy
            sx = 1 if dx in (-6, 267) else -1
            sy = 1 if dy in (-6, 381) else -1
            c.line(x, y + sy * 1.2, x, y + sy * (4.95 if abs(dy) == 6 else 10))
            c.line(x + sx * 1.2, y, x + sx * (4.95 if abs(dx) == 6 else 10), y)
    c.showPage()
    c.save()
    return pymupdf.open("pdf", buffer.getvalue())


def preparar(pagina, temporal, contenido, ajuste):
    temporal.write_text(contenido, encoding="utf-8")
    pagina.goto(temporal.as_uri())
    pagina.evaluate("document.fonts.ready")
    return pagina.evaluate("(" + read(WEB / ajuste) + ")()")


def imprimir(pagina):
    data = pagina.pdf(print_background=True, prefer_css_page_size=True)
    return pymupdf.open("pdf", data)


def mazo_pdf(pagina):
    pdf = imprimir(pagina)
    if len(pdf) != 2 * len(hojas()):
        raise ValueError(f"El mazo tiene {len(pdf)} páginas")
    with marcas() as guias:
        for n, p in enumerate(pdf):
            if n % 2 == 0:
                p.show_pdf_page(p.rect, guias, 0)
            p.clean_contents()
    pdf.set_metadata(
        {
            "title": "Análisis real | Cartas de demostración",
            "subject": "44 cartas a doble cara. A4, borde largo, escala 100 %.",
        }
    )
    pdf.set_toc(
        [[1, f"Hoja {i + 1} · " + " / ".join(grupo), 2 * i + 1] for i, grupo in enumerate(hojas())]
    )
    return pdf


def guia_pdf(pagina, temporal):
    errores = preparar(pagina, temporal, guia(), "ajuste-guia.js")
    pdf = imprimir(pagina)
    if errores or len(pdf) != 28:
        raise ValueError(f"Revisar la guía de {errores}, se generaron {len(pdf)} páginas")
    pdf.set_toc(
        [[1, "De las cartas al papel", 1], [1, "Índice de teoremas", 2], [1, "Cartas de apoyo", 3]]
        + [[1, k + " · " + cartas[k]["titulo"], n] for n, k in enumerate(teoremas, 4)]
        + [[1, "Modelos de final", 27], [1, "Hoja de práctica", 28]]
    )
    pdf.set_metadata({"title": "Análisis real | Guía de demostraciones"})
    return pdf


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--solo-html", action="store_true", help="Genera el visor sin modificar los PDF"
    )
    opciones = parser.parse_args()
    validar()
    salidas = [HTML]
    with TemporaryDirectory(dir=ROOT) as temporal, sync_playwright() as pw:
        carpeta = Path(temporal)
        browser = navegador(pw)
        pagina = browser.new_page(viewport={"width": 1100, "height": 1200}, offline=True)
        pagina.emulate_media(media="print")
        css, ajustes = preparar(pagina, carpeta / "print.html", imprimible(), "ajuste.js")
        errores = [c["k"] for c in ajustes if c["blank"] < 17 or c["max"] > 302]
        if errores:
            raise ValueError(f"Revisar el espacio en los reversos de {errores}")
        (carpeta / HTML.name).write_text(aplicacion(css), encoding="utf-8")
        if not opciones.solo_html:
            MAZO.parent.mkdir(exist_ok=True)
            with mazo_pdf(pagina) as pdf:
                pdf.save(carpeta / MAZO.name, deflate=True, garbage=4)
            with guia_pdf(pagina, carpeta / "guide.html") as pdf:
                pdf.save(carpeta / GUIA.name, deflate=True, garbage=4)
            salidas.extend([MAZO, GUIA])
        browser.close()
        for archivo in salidas:
            (carpeta / archivo.name).replace(archivo)
            print(archivo.relative_to(ROOT))


if __name__ == "__main__":
    main()
