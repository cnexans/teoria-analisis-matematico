# Teoría — Análisis Matemático

Recopilación de los **teoremas importantes para el final de Análisis Matemático**
en la **Universidad CAECE**, con sus demostraciones redactadas de forma completa,
rigurosa y autocontenida.

El material sigue el método de desarrollo deductivo del libro
**_Cálculo diferencial e integral_, de Ricardo J. Noriega (1991)**, y está pensado
para **estudiar y practicar memoria espaciada** (transcribir y reproducir las
demostraciones).

## Contenido

El documento (`tex/main.pdf`) reúne **23 teoremas** agrupados por tema. Cada teorema
indica la **ubicación exacta en el libro** (capítulo y página) donde se desarrolla,
y se distingue visualmente —enunciado y demostración con fondo— de las proposiciones
y lemas auxiliares.

**1. Completitud y el número _e_**
- T1. Existencia del ínfimo
- T2. Definiciones equivalentes de supremo
- T3. La sucesión (1 + 1/n)ⁿ y el número _e_
- T4. La función eˣ es biyectiva

**2. Sucesiones**
- T5. Teorema de encaje de intervalos
- T6. Teorema de Bolzano–Weierstrass
- T7. Convergencia y condición de Cauchy

**3. Continuidad**
- T8. Toda función continua en un cerrado es acotada
- T9. Existencia de máximo y mínimo
- T10. Teorema de Bolzano
- T11. Teorema del valor intermedio
- T23. Continuidad uniforme: teorema de Heine–Cantor

**4. Derivación**
- T13. Derivabilidad implica continuidad
- T14. Reglas de derivación
- T15. Regla de la cadena
- T16. Teorema de Fermat (extremos interiores)
- T17. Teorema de Rolle
- T18. Teorema de Lagrange (del valor medio)
- T19. Teorema de Cauchy (del valor medio generalizado)

**5. Integración**
- T20. Condición necesaria y suficiente de integrabilidad
- T21. Si _f_ es integrable, |_f_| es integrable
- T22. Toda función continua es integrable
- T24. Teorema Fundamental del Cálculo y regla de Barrow

> La numeración _T#_ se conserva de la lista original de estudio
> (ver [`teoremas.md`](teoremas.md)). El teorema de Heine–Borel **no** forma parte de
> esta materia, por lo que no se incluye.

## Estructura del repositorio

```
.
├── cartas/                     # Mazo de estudio, guía y generador del visor
│   └── pdf/                    # Cartas para recortar y guía de demostraciones
├── teoremas.md                 # Lista original de teoremas a estudiar
└── tex/
    ├── main.tex                # Documento maestro (modular)
    ├── preamble.tex            # Preámbulo compartido (estilos, entornos, macros)
    ├── sec1.tex … sec5.tex     # Una sección por bloque temático
    ├── main.pdf                # PDF compilado (modular)
    ├── finales.tex             # 5 modelos de final + clave de respuestas
    ├── finales.pdf             # PDF de los modelos de final
    ├── Demostraciones_Analisis_completo.tex   # Versión en un solo archivo
    └── Demostraciones_Analisis_completo.pdf   # PDF de la versión monoarchivo
```

## Cartas de demostración

El mazo reúne los 23 teoremas y 21 cartas de apoyo.
La [guía de demostraciones](cartas/pdf/Guia-de-demostraciones.pdf)
indica qué carta usar en cada paso y enlaza con la prueba completa en LaTeX.

- **Imprenta** · [PDF de 88 páginas con sangrado](cartas/pdf/Analisis-real-imprenta-3mm-total.pdf)
  y [ficha técnica con el mensaje para pedir presupuesto](cartas/IMPRENTA.md).
- **Impresión en casa** · [PDF de 11 hojas A4](cartas/pdf/Cartas-de-analisis-real.pdf)
  para imprimir a doble cara al 100 %, con giro por el borde largo.
- **Visor sin conexión** · [Instrucciones para editar las cartas y generar el visor](cartas/).

## Modelos de final

`tex/finales.pdf` contiene **5 modelos de examen final**, cada uno con **4 consignas de
demostración** (se aprueba realizando 2 correctamente). Algunas consignas enuncian el
teorema y piden demostrarlo; otras dan el nombre y piden enunciarlo y demostrarlo. Al final
hay una **clave de respuestas** que, por cada modelo y pregunta, resume la idea de la prueba
e indica la página de la demostración completa tanto en el libro de Noriega como en
`main.pdf`.

## Cómo compilar

Requiere una distribución de LaTeX (TeX Live / MacTeX) con `pdflatex`.

```bash
cd tex
pdflatex main.tex        # primera pasada
pdflatex main.tex        # segunda pasada (índice)
```

O bien la versión de un solo archivo:

```bash
cd tex
pdflatex Demostraciones_Analisis_completo.tex
pdflatex Demostraciones_Analisis_completo.tex
```

## Notas

- El libro de Noriega **no** se incluye en el repositorio por tratarse de material
  con derechos de autor; el documento sólo cita capítulos y páginas.
- Las figuras de los apuntes se generan con **TikZ** y las del mazo en **SVG**.
- Material de estudio sin fines de lucro.
