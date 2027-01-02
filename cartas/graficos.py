"""Figuras SVG originales del mazo en un sistema de 300 × 205 unidades."""

from html import escape
from math import atan2, cos, exp, pi, sin

A = "var(--ac)"
B = "#cf532b"
K = "#182e3b"
G = "#788b96"
W = "#fffefa"
F = "var(--wash)"


def figure(key, desc):
    out = []
    add = out.append

    def line(x, y, u, v, c=K, w=1.45, d=""):
        add(
            f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{d or "none"}"/>'
        )

    def arrow(x, y, u, v, c=K, w=1.7):
        t = atan2(v - y, u - x)
        line(x, y, u, v, c, w)
        for a in [-0.48, 0.48]:
            line(u, v, u - 7 * cos(t + a), v - 7 * sin(t + a), c, w)

    def dash(x, y, u, v, c=G):
        line(x, y, u, v, c, 1.4, "4 4")

    def rect(x, y, w, h, c=A, o=0.12, r=0, s="none"):
        add(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" fill-opacity="{o}" stroke="{s}" stroke-width="1.5"/>'
        )

    def label(x, y, t, n=14, c=K, an="middle", style=""):
        add(
            f'<text x="{x}" y="{y}" text-anchor="{an}" font-size="{n}" fill="{c}" style="{style}">{escape(t)}</text>'
        )

    def m(x, y, t, n=17, c=K, an="middle"):
        label(x, y, t, n, c, an, "font-family:serif;font-style:italic")

    def dot(x, y, c=A, r=4.3, h=False):
        add(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{W if h else c}" stroke="{c}" stroke-width="2"/>'
        )

    def path(ps, c=A, w=3, fill="none", o=1, d=""):
        add(
            '<path d="M'
            + " L".join(f"{x:.2f},{y:.2f}" for x, y in ps)
            + f'" fill="{fill}" fill-opacity="{o}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{d or "none"}"/>'
        )

    def curve(fn, x=30, u=275, c=A, w=3, d=""):
        path([(i, fn(i)) for i in [x + (u - x) * j / 120 for j in range(121)]], c, w, d=d)

    def area(fn, x, u, y=174, c=A, o=0.16):
        path(
            [(x, y)] + [(i, fn(i)) for i in [x + (u - x) * j / 90 for j in range(91)]] + [(u, y)],
            "none",
            0,
            c,
            o,
        )

    def axes(y=170, x=25):
        arrow(12, y, 292, y, G, 1.15)
        arrow(x, 184, x, 12, G, 1.15)

    def span(x, u, y, t="", c=A):
        line(x, y, u, y, c, 1.5)
        line(x, y - 4, x, y + 4, c)
        line(u, y - 4, u, y + 4, c)
        if t:
            m((x + u) / 2, y - 8, t, 15, c)

    def block(x, y, s, w=58, h=38, c=A, sz=19):
        rect(x - w / 2, y - h / 2, w, h, c, 0.09, 7, c)
        m(x, y + 6, s, sz, c)

    def cross(x, y, r=6, c=B):
        line(x - r, y - r, x + r, y + r, c, 2.6)
        line(x - r, y + r, x + r, y - r, c, 2.6)

    def check(x, y, c=A):
        path([(x - 6, y), (x - 1, y + 5), (x + 8, y - 6)], c, 2.5)

    def gridpts(x, y, n=5):
        for i in range(n):
            dot(x + 43 * i, y, G, 4)

    def axislabels(x, u, y=190):
        m(x, y, "a")
        m(u, y, "b")

    if key == "L1":
        for i, t in enumerate("PRQ"):
            x = 42 + 108 * i
            y = 148 - 47 * i
            block(x, y, t, 55, 43, A if i < 2 else B, 22)
            if i < 2:
                arrow(x + 31, y - 5, x + 77, y - 39)
        label(42, 189, "hipótesis", 13)
        label(258, 20, "tesis", 13)
        label(150, 145, "paso válido", 13)
    elif key == "L2":
        block(50, 101, "H ∧ ¬Q", 86)
        for i, t in enumerate(["R", "¬R"]):
            y = 48 + 106 * i
            arrow(96, 101, 132, y)
            block(162, y, t, 51)
            arrow(191, y, 232, 101)
        block(263, 101, "⊥", 50, 48, B, 26)
        label(153, 197, "dos consecuencias incompatibles", 13)
    elif key in ("L3", "L4", "L5", "L6"):
        arr = {
            "L3": ("x arbitrario", "el mismo argumento para cada x"),
            "L4": ("testigo w", "basta verificar P(w)"),
            "L5": ("posible excepción", "descarta que falle este caso"),
            "L6": ("ningún testigo", "descarta el fallo de todos"),
        }[key]
        rect(13, 57, 274, 87, A, 0.06, 42, A)
        m(27, 49, "A", 15)
        label(153, 20, arr[0], 15, A)
        if key != "L6":
            arrow(150, 28, 150, 76, B)
        else:
            span(41, 259, 37, "", B)
        for i in range(5):
            x = 52 + i * 49
            sel = key == "L6" or i == 2
            col = (B if key.startswith("L") and key in ["L5", "L6"] else A) if sel else G
            dot(x, 101, col, 15, True)
            if (key == "L5" and sel) or key == "L6":
                cross(x, 101)
            elif key == "L3" and sel:
                m(x, 106, "x", 17, A)
            elif key == "L4" and sel:
                check(x, 101)
            else:
                dot(x, 101, G, 2)
        label(150, 179, arr[1], 14, K)
    elif key in ("L7", "L9"):
        for i in [0, 1]:
            y = 54 + i * 98
            col = A if not i else B
            s = ("P", "Q") if not i or key == "L7" else ("¬P", "¬Q")
            block(46, y, s[0], 60, 42, col)
            block(254, y, s[1], 60, 42, col)
            if not i:
                arrow(85, y, 215, y, A, 2)
            else:
                arrow(215, y, 85, y, B, 2)
            label(
                150,
                y - 12,
                ("ida" if key == "L7" else "implicación")
                if not i
                else ("vuelta" if key == "L7" else "contrapositiva"),
                13,
                col,
            )
        if key == "L9":
            for x in [46, 254]:
                dash(x, 83, x, 124)
        else:
            label(150, 106, "se requieren ambas", 13)
    elif key == "L8":
        block(40, 103, "A ∨ B", 72)
        for i, t in enumerate(["A", "B"]):
            y = 46 + 114 * i
            arrow(81, 103, 120, y)
            block(150, y, t, 50)
            arrow(180, y, 225, 103)
        block(260, 103, "Q", 55, 45, B, 22)
    elif key == "L10":
        for i in range(4):
            x = 12 + 73 * i
            y = 154 - 32 * i
            rect(x, y, 56, 180 - y, A, 0.10 + i * 0.05, 2)
            line(x, y, x + 56, y, A, 2)
            m(x + 28, y - 11, ["P(1)", "P(2)", "P(k)", "P(k+1)"][i], 16)
        label(40, 197, "base", 12)
        arrow(25, 109, 93, 79)
        arrow(184, 47, 240, 22, B)
        label(144, 98, "…", 20)
        label(253, 168, "paso", 13)
    elif key in ["D1", "T1", "T2"]:
        arrow(10, 112, 291, 112, G)
        if key == "D1":
            line(71, 112, 228, 112, A, 5)
            dot(71, 112, A, 5, True)
            dot(228, 112, A, 5, True)
            m(149, 93, "A = (1, 4)", 20, A)
            for x, s in [(71, "ínfimo"), (228, "supremo")]:
                label(x, 155, s, 14)
                arrow(x, 139, x, 121, B)
            m(71, 65, "1", 19)
            m(228, 65, "4", 19)
            label(150, 188, "ningún borde pertenece a A", 12)
        elif key == "T1":
            line(15, 112, 131, 112, B, 4)
            arrow(47, 112, 12, 112, B, 3)
            dot(131, 112, B, 5)
            line(134, 112, 262, 112, A, 4)
            dot(262, 112, A, 5)
            dot(131, 112, A, 6, True)
            dot(131, 112, B, 2)
            m(63, 81, "B", 21, B)
            m(200, 81, "A", 21, A)
            dash(131, 34, 131, 153)
            m(131, 180, "sup B = inf A", 20)
            label(69, 58, "cotas inferiores", 12, B)
            m(204, 144, "(d, u]", 15, A)
            m(131, 94, "d", 17)
            m(263, 94, "u", 17)
        else:
            rect(145, 59, 90, 103, B, 0.09)
            dash(145, 56, 145, 160, B)
            line(235, 47, 235, 163, K, 1.7)
            span(145, 235, 46, "ε", B)
            for x in [28, 54, 92, 125, 193, 213, 225]:
                dot(x, 112, A, 3.2)
            m(145, 184, "c − ε")
            m(235, 184, "c")
            m(193, 84, "a", 18, A)
            arrow(193, 89, 193, 104, A)
            m(45, 80, "A", 20)
    elif key in ["D2", "D3", "T7", "P1", "T3", "T6"]:
        axes()
        n = 17
        if key == "T3":

            def val(i):
                return 152 - 116 * ((1 + 1 / i) ** i - 2)

            dash(25, 36, 280, 36, B)
            m(15, 41, "3", 15, B)
            dash(25, 152, 276, 152)
            m(15, 157, "2", 15)
            y = 152 - 116 * (exp(1) - 2)
            dash(25, y, 276, y, A)
            m(286, y + 5, "e", 19, A)
            for i in range(1, 18):
                dot(24 + 15 * i, val(i), A, 2.7)
            m(281, 191, "n")
            m(126, 22, "(1 + 1/n)ⁿ", 17)
        elif key == "T6":
            dash(25, 31, 284, 31)
            dash(25, 151, 284, 151)
            m(41, 21, "M", 14)
            m(46, 165, "−M", 14)
            dash(25, 65, 276, 65, B)
            m(294, 69, "L", 16, B)
            for j in range(n):
                y = (
                    65 + (-1) ** (j // 2) * 36 / (1 + j // 2)
                    if j % 2 == 0
                    else 122 + 14 * sin(j * 4)
                )
                dot(39 + 15 * j, y, B if j % 2 == 0 else A, 3.5, j % 2 != 0)
            m(283, 189, "n")
            label(134, 190, "índices elegidos", 12, B)
        elif key == "P1":
            rect(25, 39, 250, 40, A, 0.11)
            dash(25, 39, 280, 39, A)
            dash(25, 79, 280, 79)
            m(286, 42, "L", 16, A)
            m(53, 70, "L − ε", 14)
            for j in range(n):
                dot(39 + 15 * j, 39 + 117 / (1 + j * 0.4), A, 3)
            dash(129, 79, 129, 170)
            m(129, 191, "N")
        else:
            Y = [145, 42, 129, 56, 110, 72, 106, 84, 103, 87, 100, 90, 98, 92, 97, 93, 95]
            if key == "D2":
                rect(25, 76, 254, 38, A, 0.12)
                dash(25, 95, 281, 95, A)
                m(294, 100, "L", 16, A)
                dash(129, 76, 129, 170)
                m(129, 191, "N")
                span(188, 272, 49, "cola", A)
                for i, y in enumerate([76, 114]):
                    dash(25, y, 281, y)
                    m(263, y - 7 + 26 * i, ["L + ε", "L − ε"][i], 14)
            elif key == "D3":
                rect(123, 74, 158, 37, A, 0.13)
                dash(129, 110, 129, 170)
                m(129, 191, "N")
                span(129, 279, 49, "n, m ≥ N")
                m(159, 133, "aₙ", 17, B)
                m(204, 75, "aₘ", 17, B)
                label(205, 155, "distancia < ε", 13)
            else:
                rect(122, 75, 161, 40, A, 0.09)
                dash(25, 95, 281, 95, A)
                m(294, 100, "L", 16, A)
                label(199, 50, "subsucesión", 14, B)
                arrow(199, 57, 189, 92, B)
                label(182, 148, "cola completa", 14, A)
                arrow(170, 133, 163, 111, A)
            for i, y in enumerate(Y):
                dot(
                    39 + 15 * i,
                    y,
                    (B if (key == "T7" and i % 3 == 1) or (key == "D3" and i in (8, 11)) else A),
                    3.4,
                    i < 6 and key != "T7",
                )
            m(278, 191, "n")
    elif key == "T4":
        axes(171, 127)
        f = lambda x: 171 - 33 * exp((x - 127) / 93)
        curve(f, 12, 265)
        x = 209
        y = f(x)
        dash(10, y, 277, y, B)
        dash(x, y, x, 171, B)
        dot(x, y, B)
        m(19, y - 9, "y", 18, B)
        m(x, 191, "s", 18, B)
        m(89, 133, "(0,1)", 15)
        dot(127, 138)
        m(213, 32, "eˣ", 19, A)
    elif key == "T5":
        for j, (x, u) in enumerate([(26, 278), (64, 242), (99, 204), (132, 183), (151, 174)]):
            y = 30 + j * 34
            line(x, y, u, y, A, 3)
            line(x, y - 6, x, y + 6, A, 2)
            line(u, y - 6, u, y + 6, A, 2)
            if j in [0, 1, 2]:
                m(x - 14, y + 5, ["I₁", "I₂", "I₃"][j], 14)
        dash(164, 14, 164, 178, B)
        dot(164, 158, B)
        m(164, 196, "x", 19, B)
    elif key == "H1":
        for x, s in [(33, "x"), (151, "y"), (276, "z")]:
            m(x, 123, s, 19)
            dot(x, 97, A if x != 151 else B, 4)
        line(39, 97, 144, 97, A, 2)
        line(158, 97, 269, 97, A, 2)
        span(33, 151, 63, "< ε/2", A)
        span(151, 276, 63, "< ε/2", A)
        span(33, 276, 169, "< ε", B)
        label(151, 21, "dos estimaciones", 14)
    elif key == "T14":
        for x, y, w, h, c, o in [
            (44, 79, 147, 90, A, 0.13),
            (191, 79, 63, 90, B, 0.22),
            (44, 33, 147, 46, B, 0.22),
            (191, 33, 63, 46, B, 0.38),
        ]:
            rect(x, y, w, h, c, o, 0, c)
        m(117, 128, "fg", 23, A)
        m(117, 62, "f Δg", 16, B)
        m(222, 128, "g Δf", 16, B)
        m(222, 61, "Δf Δg", 15, B)
        m(117, 189, "f")
        m(222, 189, "Δf")
        m(23, 128, "g")
        m(23, 61, "Δg", 15)
        label(148, 20, "incremento del producto", 13)
    elif key == "T15":
        for j, t in enumerate(["x", "g(x)", "f(g(x))"]):
            y = 40 + 63 * j
            block(56, y, t, 87, 35, A, 15)
            block(236, y, ["x+h", "g(x)+k", "f(g(x)+k)"][j], 107, 35, A, 15)
            arrow(107, y, 175, y, B)
            m(141, y - 11, ["h", "k", "Δf"][j], 16, B)
            if j < 2:
                for x in (56, 236):
                    arrow(x, y + 20, x, y + 42, G)
    elif key in ["D5", "T13", "T16", "T17", "T18", "T19"]:
        axes()
        if key in ["D5", "T13"]:
            f = lambda x: 147 - 0.00194 * (x - 29) ** 2
            x = 90
            u = 222
            curve(f)
            dash(x, f(x), x, 170)
            dash(u, f(u), u, 170)
            line(x, f(x), u, f(x), B, 1.8)
            line(u, f(x), u, f(u), B, 1.8)
            if key == "D5":
                for v in [222, 170, 133]:
                    k = (f(v) - f(x)) / (v - x)
                    line(39, f(x) - 51 * k, 268, f(x) + 178 * k, B if v == 222 else G, 1.8)
                    dot(v, f(v), B if v == 222 else A, 3.2)
                label(144, 26, "secantes", 14, B)
                arrow(160, 32, 214, 70, B)
            else:
                line(x, f(x), u, f(u), B, 2)
                label(128, 34, "Δf = h · Q(h)", 17, B)
                arrow(214, 155, 105, 155, A)
            m(x, 191, "x")
            m(u, 191, "x + h")
            m(157, 154, "h", 15, B) if key == "D5" else m(95, 153, "h", 15, B)
            m(u + 13, 121, "Δf", 15, B, "start")
            dot(x, f(x))
            dot(u, f(u), B)
        elif key == "T16":
            f = lambda x: 138 - 0.007 * (x - 152) ** 2
            curve(f)
            line(75, 138, 229, 138, B, 2.6)
            dash(152, 138, 152, 170)
            m(152, 191, "c")
            dot(152, 138, B)
            for x in (66, 238):
                dash(x, f(x), 152, 138)
                dot(x, f(x), A)
            m(93, 70, "Q ≤ 0", 16)
            m(216, 70, "Q ≥ 0", 16)
            label(152, 28, "mínimo interior", 14)
        elif key == "T17":
            f = lambda x: 135 - 95 * sin(pi * (x - 41) / 230)
            curve(f, 41, 271)
            dash(41, 135, 271, 135)
            line(85, 40, 227, 40, B, 2.4)
            dot(156, 40, B)
            m(156, 26, "f′(c) = 0", 16, B)
            for x in (41, 271, 156):
                dash(x, f(x) + 6, x, 128 if x == 156 else 170)
            for x in (41, 271):
                dot(x, 135)
            axislabels(41, 271)
            m(156, 190, "c")
            m(156, 154, "f(a) = f(b)", 15)
        elif key == "T18":
            f = lambda x: 149 - 106 * ((x - 40) / 230) ** 2
            curve(f, 40, 270)
            line(40, f(40), 270, f(270), G, 2.3)
            dash(155, f(155), 155, 170)
            line(70, f(155) + 85 * 106 / 230, 249, f(155) - 94 * 106 / 230, B, 2.6)
            for x in (40, 270):
                dot(x, f(x))
                dash(x, f(x) + 5, x, 170)
            dot(155, f(155), B)
            axislabels(40, 270)
            m(155, 190, "c")
            label(101, 42, "secante", 14)
            arrow(103, 50, 134, 97)
            label(243, 134, "tangente", 13, B)
            arrow(241, 119, 220, 98, B)
        else:
            f = lambda x: 153 - 126 * ((x - 42) / 220) ** 1.5
            curve(f, 42, 262)
            line(42, 153, 262, 27, G, 2)
            x = 42 + 220 * 4 / 9
            line(x - 73, f(x) + 73 * 126 / 220, x + 98, f(x) - 98 * 126 / 220, B, 2.5)
            dot(x, f(x), B)
            dot(42, 153)
            dot(262, 27)
            m(152, 139, "(g(c), f(c))", 16, B)
            m(278, 191, "g(t)")
            m(54, 22, "f(t)")
            label(109, 52, "misma pendiente", 13)
    elif key in ["T8", "T9"]:
        axes(101)
        f = lambda x: 101 - 51 * sin((x - 45) * 2 * pi / 224)
        if key == "T8":
            rect(45, 32, 224, 138, A, 0.1)
            dash(25, 32, 282, 32, B)
            dash(25, 170, 282, 170, B)
            m(39, 22, "K", 16, B)
            m(40, 190, "−K", 16, B)
        else:
            for x, s in [(101, "máximo"), (213, "mínimo")]:
                dash(25, f(x), 275, f(x))
                dash(x, f(x), x, 101)
                dot(x, f(x), B, 5)
                label(x, f(x) + (-16 if x == 101 else 25), s, 14, B)
        curve(f, 45, 269)
        dot(45, f(45))
        dot(269, f(269))
        m(47, 89, "a")
        m(270, 125, "b")
    elif key in ["T10", "T11", "H2"]:
        if key == "T10":
            f = lambda x: 101 - (x - 156) * 0.41 - 22 * sin((x - 156) * pi / 114)
            axes(101)
            area(f, 42, 156, 101)
            curve(f, 42, 270)
            dot(156, 101, B, 5)
            m(157, 88, "c", 18, B)
            m(92, 167, "f < 0", 16, A)
            m(216, 34, "f > 0", 16, A)
            for x in [42, 270]:
                dash(x, f(x), x, 101)
                dot(x, f(x))
            m(42, 89, "a")
            m(270, 122, "b")
        elif key == "T11":
            axes()
            f = lambda x: 148 - (x - 45) * 0.5 - 25 * sin((x - 45) * pi / 110)
            curve(f, 45, 265)
            dash(25, 93, 281, 93, B)
            m(13, 98, "d", 16, B)
            dot(155, 93, B)
            dash(155, 99, 155, 170)
            m(155, 190, "c")
            for x in [45, 265]:
                dot(x, f(x))
                dash(x, f(x) + 5, x, 170)
            axislabels(45, 265)
        else:
            axes(143)
            f = lambda x: 65 - 31 * sin((x - 156) * pi / 198)
            curve(f, 43, 270)
            curve(lambda x: f(x) + 78, 43, 270, B)
            dash(25, 65, 283, 65, A)
            m(13, 70, "d", 16, A)
            m(157, 54, "f", 18, A)
            for x in [65, 155, 242]:
                arrow(x, f(x) + 7, x, f(x) + 70, G)
            dot(156, 143, B)
            m(156, 165, "c", 16)
            m(213, 92, "f − d", 17, B)
    elif key in ["D4", "P2", "T23"]:
        axes()
        if key == "D4":
            f = lambda x: 153 - 0.00221 * (x - 32) ** 2
            x = 176
            y = f(x)
            rect(25, y - 32, 253, 64, A, 0.12)
            rect(x - 42, 25, 84, 145, B, 0.12)
            for i in (-1, 1):
                dash(x + i * 42, 25, x + i * 42, 170, B)
                dash(25, y + 32 * i, 278, y + 32 * i, A)
            curve(f)
            dot(x, y, B)
            span(x, x + 42, 46, "δ", B)
            line(63, y - 32, 63, y, A)
            m(54, y - 12, "ε", 15, A)
            m(x, 189, "x")
            dash(x, y + 4, x, 170)
        elif key == "P2":
            f = lambda x: 149 - 119 * (x - 35) / 240 + 12 * sin((x - 35) / 38)
            curve(f, 35, 275)
            x = 196
            dash(x, f(x), x, 170, B)
            dash(25, f(x), x, f(x), B)
            for t in [54, 95, 133, 160, 177, 187]:
                line(t, 166, t, f(t), G, 0.9, "2 3")
                line(t, f(t), 25, f(t), G, 0.9, "2 3")
                dot(t, f(t), A, 2.8)
            dot(x, f(x), B)
            m(x, 191, "c", 17, B)
            m(50, f(x) - 8, "f(c)", 16, B)
            m(105, 190, "xₙ →", 17)
        else:
            f = lambda x: 151 - 0.00216 * (x - 35) ** 2
            curve(f, 35, 275)
            for x in [76, 165, 248]:
                rect(x - 20, f(x) - 25, 40, 50, A, 0.09, 0, A)
                for u in [x - 13, x + 13]:
                    dot(u, f(u), B, 2.9)
                dash(x - 20, f(x) + 26, x - 20, 170)
                dash(x + 20, f(x) + 26, x + 20, 170)
                span(x - 20, x + 20, 187, "", A)
            label(109, 37, "un mismo ancho", 14, A)
            label(108, 57, "para todo el intervalo", 12)
    elif key in ["D6", "P3", "T20", "T22"]:

        def boxes(start, end, y, ht, n, typ="both", fun=lambda t: 0.18 + 0.74 * t * t):
            w = (end - start) / n
            line(start - 7, y, end + 7, y, G)
            line(start, y, start, y - ht - 5, G)
            for j in range(n):
                a = ht * fun(j / n)
                b = ht * fun((j + 1) / n)
                x = start + w * j
                rect(x, y - a, w, a, A, 0.13, 0, A)
                if typ != "lower":
                    rect(x, y - b, w, b - a, B, 0.24, 0, B)
            curve(lambda x: y - ht * fun((x - start) / (end - start)), start, end, K, 2.2)

        if key == "D6":
            boxes(32, 270, 165, 145, 5)
            m(37, 187, "a")
            m(267, 187, "b")
            m(110, 59, "Mᵢ", 17, B)
            arrow(111, 65, 147, 98, B)
            m(154, 151, "mᵢ", 16, A)
            span(127, 175, 193, "", A)
        elif key == "P3":
            boxes(15, 129, 151, 119, 3)
            boxes(173, 287, 151, 119, 6)
            arrow(136, 94, 164, 94, B)
            label(72, 178, "partición", 13)
            label(229, 178, "refinamiento", 13)
        elif key == "T20":
            for i in range(5):
                x = 44 + 52 * i
                y = 99
                h = 65 / (1 + i * 0.85)
                line(x, y - h, x, y + h, K, 1.7)
                dot(x, y - h, B, 4)
                dot(x, y + h, A, 4)
            dash(17, 99, 286, 99, K)
            m(22, 92, "I")
            m(44, 21, "Sπ", 16, B)
            m(44, 187, "sπ", 16, A)
            label(174, 52, "sumas superiores", 13, B)
            label(172, 154, "sumas inferiores", 13, A)
        else:
            boxes(30, 274, 162, 133, 11, fun=lambda t: 0.18 + 0.78 * (1 - (1 - t) ** 2))
            span(30, 274, 194, "b − a", K)
            label(92, 25, "paso < δ", 14, A)
            arrow(90, 33, 61, 107, A)
    elif key == "T21":
        axes(107)
        f = lambda x: 107 - 0.55 * (x - 152)
        curve(f, 39, 265, G, 2.4, "5 4")
        curve(lambda x: 107 - abs(f(x) - 107), 39, 265, A)
        arrow(66, 146, 66, 70, B)
        m(95, 168, "f", 17)
        m(88, 47, "|f|", 20, A)
        dot(152, 107, B)
        line(265, 46, 265, 169, G, 1.4, "4 4")
        m(227, 111, "f = |f|", 16)
    elif key == "T24":
        axes()
        f = lambda x: 116 - 33 * sin((x - 51) / 37) - 0.24 * (x - 44)
        area(f, 40, 157, 170)
        area(f, 157, 203, 170, B, 0.42)
        curve(f, 40, 276)
        for x, s in [(40, "a"), (157, "c"), (203, "c+h")]:
            line(x, 170, x, f(x), K, 1)
            m(x, 190, s, 16)
        m(99, 135, "F(c)", 18, A)
        m(199, 53, "ΔF", 17, B)
        arrow(193, 60, 181, 124, B)
        m(254, 22, "f", 18, A)
    else:
        raise ValueError(key)
    return (
        '<svg role="img" aria-label="'
        + escape(desc, quote=True)
        + '" viewBox="0 0 300 205" xmlns="http://www.w3.org/2000/svg" stroke-linecap="round" stroke-linejoin="round">'
        + "".join(out)
        + "</svg>"
    )
