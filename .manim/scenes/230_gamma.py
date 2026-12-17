"""230 감마 함수 — 그림 1~3"""
import math
import numpy as np
from mstyle import *


class Fig001(Scene):
    """점 (n, n!) 과 그 사이를 지나는 곡선들"""

    def construct(self):
        ax, g = make_axes([-0.5, 4.5, 0.5], [-2, 28, 2], x_numbers=False, x_label="$x$")
        self.add(g, title("점 $(n,\\, n!)$ 들을 매끄럽게 잇는 곡선 찾기"))
        for x in range(0, 5):
            self.add(T(f"${x}$", size=28).next_to(ax.c2p(x, -2), DOWN, buff=0.15))
        self.add(Line(ax.c2p(-0.5, 0), ax.c2p(4.5, 0), color=C_GRAY, stroke_width=2))
        f = lambda x: math.gamma(x + 1)
        wig = lambda x: f(x) + 1.2 * math.sin(math.pi * x) ** 2 * math.sin(2 * math.pi * x) * 1.6
        top = 28
        self.add(ax.plot(f, x_range=[-0.3, 4.08, 0.005], color=C_BLACK, stroke_width=6))
        self.add(DashedVMobject(ax.plot(wig, x_range=[-0.3, 4.08, 0.005], color=C_ORANGE, stroke_width=4),
                                num_dashes=90))
        for n in range(5):
            v = math.factorial(n)
            p = ax.c2p(n, v)
            self.add(dot(p, C_BLUE, 0.11))
            lab = T(f"${n}! = {v}$", size=28, color=C_BLUE)
            if n == 0:
                lab.next_to(p, UL, buff=0.1)
            else:
                lab.next_to(p, UL, buff=0.1)
            self.add(lab)
        h = math.sqrt(math.pi) / 2
        p = ax.c2p(0.5, h)
        self.add(dot(p, C_RED, 0.1), M(r"\left(\tfrac{1}{2}\right)! \approx 0.886", size=30, color=C_RED)
                 .next_to(p, UP, buff=0.45))
        lg = legend([(C_BLACK, T("감마 함수로 이은 곡선 \\ $x! = \\Gamma(x+1)$", size=28), 6),
                     (C_ORANGE, T("같은 점을 지나는 다른 곡선 (규칙 ①② 를 어김)", size=28), 4, True)])
        lg.next_to(ax.c2p(0.1, top), DR, buff=0.25)
        self.add(lg)


class Fig002(Scene):
    """감마 함수 전체 모양"""

    def construct(self):
        ax, g = make_axes([-4.5, 5, 1], [-6, 8, 2], x_numbers=False, x_label="$x$")
        self.add(g, title("감마 함수의 그래프 --- $0, -1, -2, \\ldots$ 에서 무한대로 튄다"))
        for x in range(-4, 6):
            self.add(T(f"${x}$", size=28).next_to(ax.c2p(x, -6), DOWN, buff=0.15))
        self.add(Line(ax.c2p(-4.5, 0), ax.c2p(5, 0), color=C_GRAY, stroke_width=2))
        for k in range(0, 5):
            self.add(DashedLine(ax.c2p(-k, -6), ax.c2p(-k, 8), color=C_GRAY, stroke_width=3, dash_length=0.06,
                                dashed_ratio=0.4))
        clip = lambda v: max(-6.3, min(8.3, v))

        def seg(a, b, color):
            xs = np.linspace(a, b, 2500)
            pts = [ax.c2p(x, math.gamma(x)) for x in xs if -6 <= math.gamma(x) <= 8]
            return VMobject(color=color, stroke_width=5).set_points_smoothly(pts) if len(pts) > 2 else VGroup()

        eps = 1e-4
        for a, b in [(-4.5, -4), (-4, -3), (-3, -2), (-2, -1), (-1, 0)]:
            self.add(seg(a + eps, b - eps, C_BLUE))
        self.add(seg(eps, 5, C_BLACK))
        offs = {1: (DL, 0), 2: (DR, 0), 3: (DR, 0), 4: (LEFT, 0)}
        for n in range(1, 5):
            v = math.gamma(n)
            p = ax.c2p(n, v)
            self.add(dot(p, C_ORANGE, 0.1))
            lab = T(f"$\\Gamma({n}) = {n - 1}! = {v:.0f}$", size=26, color=C_ORANGE)
            if n == 1:
                lab.move_to(ax.c2p(1.1, -0.8), aligned_edge=RIGHT)
            elif n == 2:
                lab.move_to(ax.c2p(1.9, -0.8), aligned_edge=LEFT)
            else:
                lab.next_to(p, offs[n][0], buff=0.15)
            self.add(BackgroundRectangle(lab, color=WHITE, fill_opacity=1, buff=0.04), lab)
        p = ax.c2p(0.5, math.sqrt(math.pi))
        self.add(dot(p, C_RED, 0.09), M(r"\Gamma\!\left(\tfrac{1}{2}\right)=\sqrt{\pi}", size=30, color=C_RED)
                 .next_to(p, UR, buff=0.1))
        lg = legend([(C_BLACK, T("$\\Gamma(x)$ \\ $(x > 0)$", size=28), 5),
                     (C_BLUE, T("$\\Gamma(x)$ \\ $(x < 0)$", size=28), 5)])
        lg.next_to(ax.c2p(5, -6), UL, buff=0.25)
        bg = BackgroundRectangle(lg, color=WHITE, fill_opacity=1, buff=0.1)
        self.add(bg, lg)


class Fig003(Scene):
    """t^n e^{-t} 와 종 모양 근사 (n = 10)"""

    def construct(self):
        n = 10
        peak = n ** n * math.exp(-n) / 1e5
        ax, g = make_axes([0, 30, 5], [0, 5, 1], x_label="$t$", y_label="높이 (단위: $10$만)")
        self.add(g, title("$10!$ 을 넓이로 가진 산 --- 종 모양으로 근사하면 스털링 공식"))
        f = lambda t: t ** n * math.exp(-t) / 1e5
        bell = lambda t: peak * math.exp(-(t - n) ** 2 / (2 * n))
        ts = np.linspace(0, 30, 600)
        self.add(Polygon(ax.c2p(0, 0), *[ax.c2p(t, f(t)) for t in ts], ax.c2p(30, 0),
                         stroke_width=0, fill_color=C_BLACK, fill_opacity=0.08))
        self.add(DashedLine(ax.c2p(n, 0), ax.c2p(n, 5), color=C_RED, stroke_width=3, dash_length=0.1))
        self.add(ax.plot(f, x_range=[0, 30, 0.02], color=C_BLACK, stroke_width=6))
        self.add(DashedVMobject(ax.plot(bell, x_range=[0, 30, 0.02], color=C_BLUE, stroke_width=4), num_dashes=70))
        self.add(T("꼭대기 $t = n = 10$", size=28, color=C_RED).next_to(ax.c2p(n, peak * 1.03), RIGHT, buff=0.15)
                 .shift(UP * 0.12))
        lg = legend([(C_BLACK, T("$t^{10}e^{-t}$ \\ (넓이 $= 10! = 3{,}628{,}800$)", size=28), 6),
                     (C_BLUE, T("종 모양 근사 \\ (넓이 $\\approx 3{,}598{,}696$)", size=28), 4, True)])
        lg.next_to(ax.c2p(30, 5), DL, buff=0.3)
        self.add(lg)
