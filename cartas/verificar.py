"""Pruebas sobre los tres archivos generados. Ejecutar después de generar.py."""

import pymupdf
from generar import GUIA, HTML, MAZO, navegador
from mazo import cartas, fuente, pruebas, teoremas, validar
from playwright.sync_api import sync_playwright


def verificar_pdf():
    codigos = list(cartas)
    with pymupdf.open(MAZO) as mazo:
        assert len(mazo) == 22
        for n, pagina in enumerate(mazo):
            # Solo las etiquetas de las esquinas. Ignorar los códigos del texto.
            encontrados = [
                palabra
                for x, y, _, _, palabra, *_ in pagina.get_text("words")
                if palabra in cartas
                and min(abs(x - 53), abs(x - 326)) < 3
                and min(abs(y - 57), abs(y - 444)) < 7
            ]
            inicio = n // 2 * 4
            esperados = codigos[inicio : inicio + 4]
            if n % 2:
                a, b, c, d = esperados
                esperados = [b, a, d, c]
            assert encontrados == esperados, (n + 1, encontrados, esperados)

    with pymupdf.open(GUIA) as guia:
        assert len(guia) == 28
        for n, k in enumerate(teoremas, 3):
            links = guia[n].get_links()
            assert any(link.get("uri") == fuente(k) for link in links), k
            assert any(link.get("nameddest") == "g2" or link.get("page") == 1 for link in links), k


def verificar_visor(p):
    p.locator("#flip").click()
    assert p.locator("#stage .back").is_visible()
    p.locator("#gather").click()
    assert p.locator("#spread .face").count() == 6
    p.locator("[data-item=L7] .face").click()
    assert p.locator("[data-item=L7] .back").is_visible()
    p.locator('[data-item=L7] [data-move="1"]').click()
    assert p.locator("[data-item]").nth(1).get_attribute("data-item") == "L7"
    p.locator("[data-item=L7] [data-remove]").click()
    p.locator("[data-item=D2] [data-open]").click()
    assert p.locator("#stage .face").get_attribute("data-code") == "D2"
    p.locator("#pin").click()
    p.locator("#pin").click()
    p.locator("#filter").fill("heine")
    p.locator("#list button").click()
    assert p.locator("#stage .face").get_attribute("data-code") == "T23"
    p.locator("#filter").fill("")
    p.locator("#showall").click()
    p.locator("#detail .point .ref").first.click()
    assert p.locator("#stage .face").get_attribute("data-code") == "L5"
    p.locator("[data-mode=help]").click()
    p.locator('[data-model="1"]').click()
    assert p.locator("[data-item]").count() == 4
    p.locator("#clear").click()
    p.locator(".tabs [data-mode=work]").click()


def verificar_diseno(p):
    assert p.evaluate("keys.length") == len(cartas)
    for ancho in [1320, 390, 330]:
        p.set_viewport_size({"width": ancho, "height": 890})
        errores = p.evaluate("""() => {
          const overflow = [];
          for(const k of keys){
            choose(k,false);
            document.querySelectorAll('#detail details').forEach(d=>d.open=true);
            for(const back of [false, true]){
              rev=back;
              draw();
              const box=document.querySelector('#stage .face');
              if(document.documentElement.scrollWidth > innerWidth+1 ||
                 box.scrollHeight > 501 || box.scrollWidth > 349 ||
                 box.querySelector('.content')?.scrollWidth > 309 ||
                 box.querySelector('.cross')?.getBoundingClientRect().bottom >
                   box.getBoundingClientRect().bottom-8) overflow.push([k,back]);
            }
            for (const id of [...deck[k].links, ...(deck[k].mesa || [])]) {
              if (!deck[id]) throw Error(k + ' enlaza con ' + id);
            }
          }
          return overflow;
        }""")
        assert not errores, (ancho, errores)


def main():
    validar()
    verificar_pdf()
    with sync_playwright() as pw:
        browser = navegador(pw)
        p = browser.new_page(viewport={"width": 1350, "height": 930}, offline=True)
        errores = []
        p.on("pageerror", lambda e: errores.append(str(e)))
        p.set_default_timeout(5000)
        p.goto(HTML.as_uri())
        p.evaluate("document.fonts.ready")
        verificar_visor(p)
        verificar_diseno(p)
        browser.close()
        assert not errores, errores
    total = sum(len(p["pasos"]) for p in pruebas.values())
    print(f"OK · {len(cartas)} cartas · {len(pruebas)} pruebas · {total} pasos")


if __name__ == "__main__":
    main()
