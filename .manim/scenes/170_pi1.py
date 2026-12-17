"""170 π — 다각형과 뉴턴 — 그림 1~3"""
import math
import numpy as np
from mstyle import *


class Fig001(Scene):
    """안쪽·바깥 정6각형, 정12각형"""

    def construct(self):
        self.add(title("원 안팎의 정다각형으로 $\\pi$ 를 위아래에서 끼우기"))
        U = 2.15
        for cx, n, inner, outer in [(-3.4, 6, 3.0000000, 3.4641016), (3.4, 12, 3.1058285, 3.2153903)]:
            O = np.array([cx, 0.55, 0])
            ang = np.pi / 2 + 2 * np.pi * np.arange(n) / n
            R = 1 / math.cos(math.pi / n)
            out_pts = [O + U * R * np.array([math.cos(a + np.pi / n), math.sin(a + np.pi / n), 0]) for a in ang]
            in_pts = [O + U * np.array([math.cos(a), math.sin(a), 0]) for a in ang]
            self.add(DashedLine(O + U * LEFT, O + U * RIGHT, color=C_GRAY, stroke_width=2, dash_length=0.05))
            self.add(Polygon(*out_pts, color=C_BLUE, stroke_width=5))
            self.add(Polygon(*in_pts, color=C_GREEN, stroke_width=5))
            self.add(Circle(radius=U, color=C_BLACK, stroke_width=4.5).move_to(O))
            labs = VGroup(
                T(f"정${n}$각형", size=34, bold=True),
                T(f"안쪽 둘레$/$지름 $= {inner:.4f}$", size=30, color=C_GREEN),
                T(f"바깥 둘레$/$지름 $= {outer:.4f}$", size=30, color=C_BLUE),
            ).arrange(DOWN, buff=0.16)
            labs.next_to(O + U * 1.06 * DOWN, DOWN, buff=0.3)
            self.add(labs)
            if n == 6:
                self.add(T("지름", size=26, color=C_GRAY).next_to(O + 0.05 * U * RIGHT, UP, buff=0.08))


class Fig002(Scene):
    """변의 수를 두 배로 — 피타고라스"""

    def construct(self):
        self.add(title("변 $AB$ 를 둘로 쪼개 변 $AC$ 로 — 피타고라스 정리 두 번"))
        U = 5.5
        Og = np.array([0, -3.35, 0])

        def P(x, y):
            return Og + np.array([x * U, y * U, 0])

        half = math.radians(40)
        A, B = (-math.sin(half), math.cos(half)), (math.sin(half), math.cos(half))
        C, H, O = (0, 1.0), (0, math.cos(half)), (0, 0)
        self.add(Arc(radius=U, start_angle=PI / 2 - 1.0, angle=2.0, arc_center=Og, color=C_BLACK, stroke_width=5))
        self.add(Line(P(*O), P(*A), color=C_GRAY, stroke_width=3), Line(P(*O), P(*B), color=C_GRAY, stroke_width=3))
        self.add(DashedLine(P(*O), P(*C), color=C_GRAY, stroke_width=3, dash_length=0.1))
        self.add(Line(P(*A), P(*B), color=C_GREEN, stroke_width=6.5))
        self.add(Line(P(*C), P(*B), color=C_ORANGE, stroke_width=6.5, stroke_opacity=0.35))
        self.add(Line(P(*A), P(*C), color=C_ORANGE, stroke_width=6.5))
        # 직각 표시
        h = P(*H)
        q = 0.18
        self.add(VMobject(color=C_BLACK, stroke_width=2.5).set_points_as_corners(
            [h + UP * q, h + UP * q + RIGHT * q, h + RIGHT * q]))
        for pt, name, d in [(O, "O", DOWN), (A, "A", LEFT), (B, "B", RIGHT), (C, "C", UP), (H, "H", DR)]:
            self.add(dot(P(*pt), C_BLACK, 0.075))
            self.add(M(name, size=38, color=C_BLACK).next_to(P(*pt), d, buff=0.14))
        self.add(T("$\\overline{AB} = s$ \\ (원래 변)", size=30, color=C_GREEN)
                 .next_to(P(-0.07, H[1] - 0.05), DL, buff=0))
        self.add(T("$\\overline{AC} = s'$ \\ (새 변)", size=32, color=C_ORANGE)
                 .next_to(P(-0.43, 0.96), LEFT, buff=0))
        r1 = T("반지름 $1$", size=28, color=C_GRAY)
        r1.rotate(math.atan2(A[1], A[0]) - PI).move_to(P(A[0] / 2, A[1] / 2)).shift(np.array([-0.3, -0.25, 0]))
        self.add(r1)
        oh = M("\\overline{OH} = \\sqrt{1 - (s/2)^2}", size=34).next_to(P(0.03, 0.38), RIGHT, buff=0)
        oh.add_background_rectangle(color=WHITE, opacity=1, buff=0.06)
        self.add(oh)
        self.add(M("\\overline{HC} = 1 - \\overline{OH}", size=28).next_to(P(0.035, 0.85), RIGHT, buff=0))


class Fig003(Scene):
    """뉴턴의 넓이: 부채꼴 + 삼각형"""

    def construct(self):
        k = 5.6
        ax, g = make_axes([-1, 1, 0.5], [0, 1, 0.5], x_length=2 * k, y_length=k,
                          x_numbers=False, y_decimals=1)
        g.shift(DOWN * 0.15)
        ax.y_axis.ticks.set_opacity(0)
        self.add(g, title("$0$ 부터 $\\tfrac{1}{2}$ 까지 반원 아래 넓이 $=$ 부채꼴 $+$ 삼각형"))
        for x, lab in zip([-1, -0.5, 0, 0.5, 1], ["-1", "-\\tfrac{1}{2}", "0", "\\tfrac{1}{2}", "1"]):
            self.add(M(lab, size=34).next_to(ax.c2p(x, 0), DOWN, buff=0.15))
        O = ax.c2p(0, 0)
        Pt = ax.c2p(0.5, math.sqrt(3) / 2)
        r = ax.c2p(1, 0)[0] - O[0]
        self.add(Sector(radius=r, start_angle=PI / 3, angle=PI / 6, arc_center=O,
                        fill_color=C_ORANGE, fill_opacity=0.35, stroke_width=0))
        self.add(Polygon(O, ax.c2p(0.5, 0), Pt, fill_color=C_BLUE, fill_opacity=0.35, stroke_width=0))
        self.add(Line(ax.c2p(-1, 0), ax.c2p(1, 0), color=C_GRAY, stroke_width=2.5),
                 Line(ax.c2p(0, 0), ax.c2p(0, 1), color=C_GRAY, stroke_width=2.5))
        self.add(Line(O, Pt, color=C_GRAY, stroke_width=3))
        self.add(DashedLine(ax.c2p(0.5, 0), Pt, color=C_GRAY, stroke_width=3, dash_length=0.1))
        self.add(ax.plot(lambda x: math.sqrt(max(0.0, 1 - x * x)), x_range=[-1, 1, 0.002],
                         color=C_BLACK, stroke_width=6))
        self.add(dot(Pt, C_BLACK, 0.08))
        self.add(M("\\left(\\tfrac{1}{2},\\ \\tfrac{\\sqrt{3}}{2}\\right)", size=36).next_to(Pt, UR, buff=0.1))
        self.add(Arc(radius=0.18 * r, start_angle=PI / 3, angle=PI / 6, arc_center=O, color=C_ORANGE, stroke_width=3.5))
        self.add(M("30^\\circ", size=30, color=C_ORANGE).move_to(ax.c2p(0.06, 0.25)))
        self.add(VGroup(T("부채꼴", size=34, color=C_ORANGE, bold=True),
                        M("\\frac{\\pi}{12}", size=38, color=C_ORANGE)).arrange(DOWN, buff=0.1)
                 .move_to(ax.c2p(0.13, 0.71)))
        self.add(VGroup(T("삼각형", size=34, color=C_BLUE, bold=True),
                        M("\\frac{\\sqrt{3}}{8}", size=38, color=C_BLUE)).arrange(DOWN, buff=0.1)
                 .move_to(ax.c2p(0.34, 0.19)))
        lg = legend([(C_BLACK, T("$y = \\sqrt{1 - x^2}$ \\ (반지름 $1$ 인 반원)", size=30), 6)])
        lg.next_to(ax.c2p(-1, 1), UR, buff=0.12)
        self.add(lg)
