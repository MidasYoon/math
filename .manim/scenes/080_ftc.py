"""080 미적분학의 기본정리 — 그림 1~3"""
import math
import numpy as np
from mstyle import *


def f(t):
    return 1.5 + 0.9 * math.sin(0.9 * t - 0.6) + 0.25 * t


def rect(ax, x0, x1, h, color, fill=0.0, width=3, dashed=False):
    pts = [ax.c2p(x0, 0), ax.c2p(x1, 0), ax.c2p(x1, h), ax.c2p(x0, h)]
    r = Polygon(*pts, color=color, stroke_width=width, fill_color=color, fill_opacity=fill)
    if dashed:
        r = DashedVMobject(Polygon(*pts, color=color, stroke_width=width), num_dashes=40)
    return r


def x_marks(ax, marks, y0=0):
    """눈금 숫자 대신 a, x 같은 글자 눈금."""
    g = VGroup()
    for x, lab, c in marks:
        g.add(Line(ax.c2p(x, y0) + DOWN * 0.06, ax.c2p(x, y0) + UP * 0.06, color=C_AXIS, stroke_width=2))
        g.add(M(lab, size=36, color=c).next_to(ax.c2p(x, y0), DOWN, buff=0.18))
    return g


class Fig001(Scene):
    """y = x^2 의 구분구적법 (10등분, 왼쪽·오른쪽 끝 직사각형)"""

    def construct(self):
        ax, g = make_axes([0, 1, 0.1], [0, 1, 0.2], x_decimals=1, y_decimals=1)
        self.add(g, title("$y = x^2$ 아래 넓이를 직사각형 $10$개로 끼우기"))
        n = 10
        for k in range(n):
            x0, x1 = k / n, (k + 1) / n
            self.add(rect(ax, x0, x1, x1 ** 2, C_ORANGE, fill=0.22, width=2.5))
        for k in range(n):
            x0, x1 = k / n, (k + 1) / n
            self.add(rect(ax, x0, x1, x0 ** 2, C_GREEN, fill=0.35, width=2.5))
        self.add(ax.plot(lambda x: x * x, x_range=[0, 1], color=C_BLACK, stroke_width=6))
        lg = legend([
            (C_ORANGE, T("오른쪽 끝 높이 \\ 합 $0.385$", size=30), 10),
            (C_GREEN, T("왼쪽 끝 높이 \\ 합 $0.285$", size=30), 10),
            (C_BLACK, T("$y = x^2$ \\ 참값 $\\tfrac{1}{3} = 0.333\\cdots$", size=30), 6),
        ])
        lg.next_to(ax.c2p(0, 1), DR, buff=0.3)
        self.add(BackgroundRectangle(lg, color=WHITE, fill_opacity=0.9, buff=0.12), lg)


class Fig002(Scene):
    """넓이 함수 S(x)"""

    def construct(self):
        ax, g = make_axes([0, 5, 1], [0, 3.5, 0.5], x_numbers=False, y_numbers=False)
        self.add(g, title("넓이 함수 $S(x) = \\displaystyle\\int_a^x f(t)\\,dt$"))
        a, x = 0.6, 3.6
        curve = ax.plot(f, x_range=[0, 5], color=C_BLACK, stroke_width=6)
        area = ax.get_area(curve, x_range=[a, x], color=C_BLUE, opacity=0.28)
        self.add(area, curve)
        self.add(DashedLine(ax.c2p(a, 0), ax.c2p(a, f(a)), color=C_GRAY, stroke_width=3, dash_length=0.08))
        self.add(Line(ax.c2p(x, 0), ax.c2p(x, f(x)), color=C_BLUE, stroke_width=5))
        self.add(x_marks(ax, [(a, "a", C_TEXT), (x, "x", C_BLUE)]))
        self.add(M("S(x)", size=48, color=C_BLUE).move_to(ax.c2p((a + x) / 2, 1.15)))
        self.add(M("y = f(t)", size=38).next_to(ax.c2p(4.3, f(4.3)), UR, buff=0.1))
        # 오른쪽 끝을 움직이는 화살표
        p = ax.c2p(x, 0.7)
        self.add(Arrow(p + LEFT * 0.05, p + RIGHT * 0.9, color=C_BLUE, buff=0, stroke_width=5,
                       max_tip_length_to_length_ratio=0.3))
        self.add(VGroup(T("$x$ 를 옮기면", size=28, color=C_BLUE), T("넓이가 바뀜", size=28, color=C_BLUE))
                 .arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(p + RIGHT * 0.95, RIGHT, buff=0.15))
        self.add(T("$x = a$ 이면 $S(a) = 0$", size=28).move_to(ax.c2p(0.75, 2.75)))


class Fig003(Scene):
    """늘어난 띠 S(x+h) - S(x) 를 두 직사각형으로 끼우기"""

    def construct(self):
        ax, g = make_axes([0, 3.2, 0.4], [0, 3.5, 0.5], x_numbers=False, y_numbers=False)
        self.add(g, title("늘어난 넓이 $S(x+h) - S(x)$ 를 두 직사각형 사이에 끼우기"))
        a, x, h = 0.3, 1.4, 0.8
        ts = np.linspace(x, x + h, 400)
        m = min(f(t) for t in ts)
        Mx = max(f(t) for t in ts)
        curve = ax.plot(f, x_range=[0, 3.2], color=C_BLACK, stroke_width=6)
        self.add(ax.get_area(curve, x_range=[a, x], color=C_BLUE, opacity=0.25))
        self.add(ax.get_area(curve, x_range=[x, x + h], color=C_ORANGE, opacity=0.45))
        self.add(rect(ax, x, x + h, m, C_GREEN, width=5))
        self.add(rect(ax, x, x + h, Mx, C_PURPLE, width=4, dashed=True))
        self.add(curve)
        self.add(Line(ax.c2p(x, 0), ax.c2p(x, f(x)), color=C_BLUE, stroke_width=4))
        self.add(x_marks(ax, [(a, "a", C_TEXT), (x, "x", C_BLUE), (x + h, "x+h", C_ORANGE)]))
        self.add(M("S(x)", size=44, color=C_BLUE).move_to(ax.c2p((a + x) / 2, 1.0)))
        # 폭 h
        yb = 0.35
        self.add(DoubleArrow(ax.c2p(x, yb), ax.c2p(x + h, yb), color=C_TEXT, buff=0, stroke_width=3,
                             tip_length=0.15, max_tip_length_to_length_ratio=0.3))
        self.add(M("h", size=36).next_to(ax.c2p(x + h / 2, yb), UP, buff=0.08))
        # 높이 m, M
        self.add(DashedLine(ax.c2p(x + h, m), ax.c2p(x + h + 0.25, m), color=C_GREEN, stroke_width=2.5))
        self.add(M("m", size=38, color=C_GREEN).next_to(ax.c2p(x + h + 0.25, m), RIGHT, buff=0.1))
        self.add(DashedLine(ax.c2p(x + h, Mx), ax.c2p(x + h + 0.25, Mx), color=C_PURPLE, stroke_width=2.5))
        self.add(M("M", size=38, color=C_PURPLE).next_to(ax.c2p(x + h + 0.25, Mx), RIGHT, buff=0.1))
        self.add(M("y = f(t)", size=36).next_to(ax.c2p(2.7, f(2.7)), UP, buff=0.2))
        lg = legend([
            (C_ORANGE, T("늘어난 넓이", size=28), 10),
            (C_GREEN, M("m \\times h", size=34), 5),
            (C_PURPLE, M("M \\times h", size=34), 4, True),
        ])
        lg.next_to(ax.c2p(3.2, 0), UL, buff=0.3)
        self.add(BackgroundRectangle(lg, color=WHITE, fill_opacity=0.9, buff=0.12), lg)
