"""Composición de la guía A4 y sus enlaces a los apuntes de la materia."""

from html import escape

from mazo import (
    MODELOS,
    REPO,
    REVISION,
    WEB,
    cartas,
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

from graficos import figure


def steps(k):
    return "".join(
        f'<section class="step"><div class="steplabel"><span class="mini">{i:02d} · {ref(code)}</span>{a}</div><p>{b}</p></section>'
        for i, (a, code, b) in enumerate(pasos(k), 1)
    )


def qa(k):
    return (
        '<div class="qa"><h4 class="kicker">Para comprobar tu prueba</h4><p><b>'
        + rich(pruebas[k]["pregunta"])
        + "</b></p><p>"
        + rich(pruebas[k]["respuesta"])
        + "</p></div>"
    )


def slide(n, heading, body, kind="", k="", link=""):
    return f'''<article class="page {kind}" style="{color(k) if k else ""}" id="{k or "g" + str(n)}">
 <div class="head"><span>ANÁLISIS REAL &nbsp; / &nbsp; {heading}</span><span>{"CARTAS DE DEMOSTRACIÓN" if not k else k + " &nbsp; · &nbsp; " + tema(k)}</span></div>
 {body}<div class="foot"><a href="#g2">Índice</a>{link or "<span>Guía de estudio</span>"}<span>{n:02d} / 28</span></div></article>'''


def ex(k, t):
    return f'<div class="ex" style="{color(k)}"><span class="id">{k}</span><h2>{escape(cartas[k]["titulo"])}</h2>{figure(k, cartas[k]["titulo"])}<p>{t}</p></div>'


def theorem(k, n):
    title = cartas[k]["titulo"]
    content = f"""<div class="overview"><div><h1>{escape(title)}</h1><p class="lead">{rich(pruebas[k]["idea"])}</p></div>{figure(k, title)}</div>
 <div class="claim"><h4 class="kicker">Enunciado</h4><p>{rich(pruebas[k]["enunciado"])}</p></div><div class="steps">{steps(k)}</div>{qa(k)}"""
    return slide(
        n, "Demostración", content, "proof", k, f'<a href="{fuente(k)}">Ver prueba fuente · {k}</a>'
    )


def guia():
    intro = slide(
        1,
        "GUÍA DE ESTUDIO",
        """
    <h1>De las cartas<br>al papel</h1>
    <p class="lead">Cómo reconstruir las 23 demostraciones del curso con 21 cartas de apoyo.</p>
    <div class="three">"""
        + ex("T9", "Obtén un máximo y un mínimo en el intervalo.")
        + ex("T16", "Si uno es interior, la derivada se anula allí.")
        + ex("T17", "Si ambos caen en los bordes y sus valores coinciden, la función es constante.")
        + """</div>
    <h2>Una primera prueba con Rolle</h2>
    <p style="margin-top:9px">Deja T17 a la vista. Escribe las hipótesis y la tesis sin mirar el reverso. Coloca T9 y T16 a su izquierda. Entre ambas coloca L8 para recordar que debes distinguir dos casos. T14 resuelve el caso constante.</p>
    <div class="bloc"><h2>Cómo leer las cartas</h2><p>El anverso plantea una pregunta sobre el dibujo. Al girarlo encontrarás el enunciado, la fórmula y el paso que conviene escribir. Las conexiones indican qué aporta otra carta o dónde volverás a usar esta idea.</p><p>En la guía, el código junto a cada paso señala una ayuda concreta. Para practicar, tapa el texto de la derecha y reconstruye cada línea a partir del margen. Luego escribe la prueba sin las cartas.</p></div>
    <div class="bloc note"><p>Imprime el mazo por ambas caras en A4 vertical, a tamaño real y con giro por el borde largo. Prueba primero las páginas 1 y 2. Al girar L1 debe seguir apareciendo L1. Recorta por las marcas del frente. Imprime esta guía por separado.</p></div>
    """,
        "intro",
    )
    index = slide(
        2,
        "ÍNDICE",
        """<h1>Las 23 demostraciones</h1><p class="lead">Busca el código de tu carta. Cada fila enlaza con la prueba y cada prueba con su sección del repositorio.</p>"""
        + "".join(
            f'<a class="tocrow" style="{color(k)}" href="#{k}"><b>{k}</b><span>{escape(cartas[k]["titulo"])}</span><small>{tema(k)}</small><span>{n:02d}</span></a>'
            for n, k in enumerate(teoremas, 4)
        )
        + """<p class="note" style="margin-top:14px"><a href="#g3">03 · Cartas de apoyo</a> &nbsp; / &nbsp; <a href="#g27">27 · Modelos de final</a> &nbsp; / &nbsp; <a href="#g28">28 · Hoja de práctica</a></p><p class="note" style="margin-top:12px">Se mantiene la numeración de las cinco secciones de la edición ae50f3f. El README excluye T12 (Heine-Borel) y sitúa T23 en continuidad. T14 agrupa cinco reglas. T24 reúne el teorema fundamental y la regla de Barrow.</p>""",
        link=f'<a href="{REPO}">Fuente · cnexans / GitHub</a>',
    )
    support = slide(
        3,
        "ÍNDICE",
        """<h1>Las 21 cartas de apoyo</h1><p class="lead">Las letras distinguen métodos lógicos (L), definiciones (D), proposiciones (P) y herramientas (H).</p><div class="indexlist sub">"""
        + "".join(
            f'<div style="{color(k)}"><span class="indexcode">{k}</span>{escape(cartas[k]["titulo"])}</div>'
            for k in cartas
            if k not in pruebas
        )
        + """</div>
    <div class="bloc"><h2>Qué cartas poner juntas</h2></div>
    <div class="band"><h2>¿Cómo aparece el límite?</h2><p>T2 permite aproximar el supremo en P1. Con P1 controlas los extremos de T5. Aplica T5 a las bisecciones de T6 y lleva esa subsucesión a T7. Allí necesitas también D3 y H1 para controlar el resto de la sucesión.</p></div>
    <div class="band" style="--ac:#95402c;--wash:#f9e9de"><h2>¿Qué transformación permite usar Rolle?</h2><p>Con H2 resta una secante en T18 o combina dos funciones en T19. En ambos casos comprueba que la auxiliar toma el mismo valor en los bordes antes de aplicar T17. Así obtienes un mismo punto para ambas derivadas en T19.</p></div>
    <div class="band" style="--ac:#374f8f;--wash:#e8ecfb"><h2>¿Cómo controlar la suma completa?</h2><p>D6 y P3 expresan el error por tramos. T20 indica cuánto debe valer. T23 aporta una distancia común y T9 permite comprobar la oscilación en cada tramo de T22.</p></div>
    <p class="note" style="margin-top:16px">Trabajamos en los reales con lógica clásica, índices desde 1 e intervalos con a &lt; b. C([a,b]) denota las funciones continuas y R[a,b] las integrables de Riemann. Lee las fórmulas de cada carta con sus hipótesis.</p>""",
    )
    models = slide(
        27,
        "Práctica",
        """<h1>Cinco modelos de final</h1><p class="lead">Para practicar con el formato del repositorio, oculta las cartas y escribe primero el enunciado de cada teorema que recuerdes solo por su nombre.</p>"""
        + "".join(
            '<div class="band"><h2>Modelo '
            + str(i)
            + '</h2><div class="indexlist sub">'
            + "".join(
                f'<div><a class="ref" href="#T{n}">T{n} </a><span>{escape(cartas["T" + str(n)]["titulo"])}</span></div>'
                for n in group
            )
            + "</div></div>"
            for i, group in enumerate(MODELOS, 1)
        )
        + """<div class="bloc"><h2>Tres pruebas para completar el repaso</h2><p class="sub">Los modelos reúnen veinte teoremas distintos. Añade <a href="#T2">T2</a> para ejercitar ambas implicaciones, <a href="#T4">T4</a> para construir un testigo por completitud y <a href="#T14">T14</a> para justificar el producto y el cociente desde la definición.</p></div>
    <p class="note" style="margin-top:15px">Al comparar tu versión, revisa si explicaste dónde entra cada hipótesis. Si omitiste una, vuelve a escribir el primer paso que dependía de ella.</p>""",
        link=f'<a href="{REPO}/blob/{REVISION}/tex/finales.pdf">Modelos originales · GitHub</a>',
    )
    practice = slide(
        28,
        "Hoja de práctica",
        """<h1>Reconstruir una prueba</h1><p class="lead">Teorema &nbsp; _____________________________________</p>"""
        + "".join(
            f'<div class="task"><h2>{a}</h2><p class="sub">{b}</p><div class="ruling" style="height:{33 * n}px"></div></div>'
            for a, b, n in [
                (
                    "Hipótesis y tesis",
                    "Escribe el dominio, los cuantificadores y la conclusión exacta.",
                    3,
                ),
                (
                    "Cartas de apoyo",
                    "Anota los códigos en orden y qué necesitas obtener de cada carta.",
                    2,
                ),
                (
                    "Demostración",
                    "Justifica cada paso. Comprueba las hipótesis antes de invocar un teorema.",
                    9,
                ),
                (
                    "Control",
                    "¿Qué paso fallaría si retiraras una hipótesis? ¿Puedes dar un contraejemplo?",
                    2,
                ),
            ]
        ),
    )

    fichas = "".join(theorem(k, n) for n, k in enumerate(teoremas, 4))
    return documento(
        "Guía de demostraciones · Análisis real",
        read(WEB / "guia.css"),
        intro + index + support + fichas + models + practice,
    )
