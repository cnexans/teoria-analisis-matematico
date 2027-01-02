# Cartas de demostración

El mazo reúne los 23 teoremas del curso y 21 apoyos.
La [guía](pdf/Guia-de-demostraciones.pdf) conecta cada paso con una carta y cada
demostración con los apuntes en LaTeX.

## Imprimir el mazo

**En imprenta** · Enviá el [PDF con sangrado](pdf/Analisis-real-imprenta-3mm-total.pdf)
junto con la [ficha técnica y el mensaje para cotizar](IMPRENTA.md).
Son 88 páginas, una por cara, con cada frente seguido por su propio dorso.

**En casa** · Usá el [PDF en A4](pdf/Cartas-de-analisis-real.pdf).
Para imprimir las 44 cartas usá 11 hojas A4 verticales, a doble cara, con giro
por el borde largo y escala del 100 %. Probá primero con las páginas 1 y 2.
El reverso de L1 debe quedar detrás de L1. Recortá por las marcas del anverso.

## Generar el visor, el mazo A4 y la guía

Usá Python 3.11 o posterior y Node.js 22.12 o posterior con npm.
Desde la raíz del repositorio, en Linux o macOS, ejecutá lo siguiente.

```bash
cd cartas
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
npm ci
python -m playwright install --only-shell chromium
python generar.py
python verificar.py
```

Si ya tenés Chromium, podés omitir su descarga y definir `CHROMIUM_PATH`
con la ruta absoluta al ejecutable antes de generar y verificar los archivos.
En Linux, si faltan bibliotecas del sistema, Playwright ofrece
`python -m playwright install --with-deps chromium`.

Abrí `Analisis-real.html` en un navegador. Se puede copiar a otro equipo y
funciona sin servidor ni conexión, salvo los enlaces al repositorio. El generador
escribe el mazo A4 y la guía en `pdf/`. La edición para imprenta se prepara por
separado. Si editás las cartas, revisá esa edición antes de enviarla a imprimir.
Para generar solo el visor, ejecutá `python generar.py --solo-html`.

El visor arranca en T7, el criterio de Cauchy. Con **Reunir cartas** podés
ver los apoyos de esa prueba en la mesa. Al cerrar la pestaña se vacía la mesa.

## Editar una carta

- [contenido/cartas.toml](contenido/cartas.toml) define título, pregunta,
  concepto, fórmulas, uso y conexiones. El orden determina la posición al imprimir.
- [contenido/demostraciones.toml](contenido/demostraciones.toml) agrupa los pasos
  por teorema. En cada paso, `carta` identifica su fundamento. La lista `mesa`
  selecciona y ordena los apoyos que se reúnen en el visor.
- [graficos.py](graficos.py) dibuja las figuras SVG por código de carta.
- [mazo.py](mazo.py) asigna temas, prepara las fórmulas con KaTeX y construye
  ambas caras. Los enlaces apuntan a la revisión de los apuntes que se estudió.
  Si cambia la numeración o la posición de los teoremas, revisá `REVISION` y
  `fuente()` junto con las secciones de [tex/](../tex/).
- [web/](web/) contiene la plantilla, los estilos y la interacción del visor.
  [guia.py](guia.py) compone las páginas de la guía y [generar.py](generar.py)
  prepara la impresión y empaqueta el HTML.

En el texto usá `$...$` para matemática en línea. En `formulas` escribí cada
renglón de LaTeX sin delimitadores. Las cadenas literales de TOML entre comillas
simples conservan las barras invertidas. Para derivadas con apóstrofos se pueden
usar tres comillas simples.

Después de editar, volvé a ejecutar `python generar.py` y `python verificar.py`.
La verificación comprueba los anversos y reversos, los enlaces a los apuntes,
la búsqueda, la mesa y el tamaño de las cartas en tres anchos de pantalla.
Los PDF pueden diferir en metadatos al regenerarlos.

El HTML incluye KaTeX y las tipografías IBM Plex Sans, Fraunces y DM Mono,
con sus licencias. El repositorio conserva los archivos fuente y los tres PDF.
