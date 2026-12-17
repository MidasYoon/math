"""130 오일러 공식 — 그림 1"""
import math
import numpy as np
from mstyle import *


class Fig001(Scene):
    """복소평면 단위원 위를 도는 e^{iθ}"""

    def construct(self):
        U = 2.45
        O = np.array([0.0, -0.45, 0])

        def P(x, y):
            return O + np.array([x * U, y * U, 0])

        self.add(title("복소평면의 단위원 위를 도는 $e^{i\\theta}$"))
        # 축
        ax_style = dict(color=C_GRAY, stroke_width=2.5, buff=0, tip_length=0.2, max_tip_length_to_length_ratio=1)
        self.add(Arrow(P(-1.55, 0), P(1.55, 0), **ax_style), Arrow(P(0, -1.32), P(0, 1.45), **ax_style))
        self.add(T("실수축", size=28, color=C_GRAY).next_to(P(1.55, 0), RIGHT, buff=0.12))
        self.add(T("허수축", size=28, color=C_GRAY).next_to(P(0, 1.45), RIGHT, buff=0.12))

        # 단위원
        self.add(Circle(radius=U, color=C_BLACK, stroke_width=5).move_to(O))

        # 반 바퀴 (0 → π) 주황 점선
        R2 = 1.13 * U
        half = Arc(radius=R2, start_angle=0.02, angle=PI - 0.06, arc_center=O)
        self.add(DashedVMobject(half.set_stroke(C_ORANGE, 3.5), num_dashes=40))
        tip_end = P(1.13 * math.cos(PI - 0.01), 1.13 * math.sin(PI - 0.01))
        tip_start = P(1.13 * math.cos(PI - 0.2), 1.13 * math.sin(PI - 0.2))
        self.add(Arrow(tip_start, tip_end, color=C_ORANGE, buff=0, stroke_width=0, tip_length=0.25,
                       max_tip_length_to_length_ratio=1))
        self.add(T("반 바퀴 $(\\theta = \\pi)$", size=30, color=C_ORANGE)
                 .next_to(P(-0.78, 1.0), UL, buff=0.05))

        # 일반 각 θ
        th = PI / 3
        px, py = math.cos(th), math.sin(th)
        pp = P(px, py)
        self.add(Line(O, pp, color=C_BLUE, stroke_width=4.5))
        self.add(DashedLine(P(px, 0), pp, color=C_BLUE, stroke_width=2.5, dash_length=0.06))
        self.add(DashedLine(P(0, py), pp, color=C_BLUE, stroke_width=2.5, dash_length=0.06))
        self.add(Arc(radius=0.25 * U, start_angle=0, angle=th, arc_center=O, color=C_BLUE, stroke_width=3.5))
        self.add(M("\\theta", size=40, color=C_BLUE).move_to(P(0.34, 0.15)))
        self.add(M("1", size=34, color=C_BLUE).move_to(P(0.17, 0.5)))
        self.add(M("e^{i\\theta} = (\\cos\\theta,\\ \\sin\\theta)", size=34, color=C_BLUE)
                 .next_to(P(0.76, 0.93), RIGHT, buff=0))
        self.add(M("\\cos\\theta", size=32, color=C_BLUE).next_to(P(px, 0), DOWN, buff=0.15))
        self.add(M("\\sin\\theta", size=32, color=C_BLUE).next_to(P(px, py / 2), RIGHT, buff=0.12))

        # 시계 반대 방향 화살표
        a1, a2 = math.radians(-60), math.radians(-14)
        self.add(Arc(radius=0.82 * U, start_angle=a1, angle=a2 - a1, arc_center=O,
                     color=C_GRAY, stroke_width=3).add_tip(tip_length=0.18))
        self.add(VGroup(T("$\\theta$ 가 커지면", size=26, color=C_GRAY),
                        T("시계 반대 방향", size=26, color=C_GRAY)).arrange(DOWN, buff=0.1)
                 .next_to(P(-0.06, -0.3), DL, buff=0))

        # 네 기준점
        self.add(dot(pp, C_BLUE, 0.1))
        pts = [
            (1, 0, ["\\theta = 0", "e^{i0} = 1"], C_BLACK, DR, LEFT),
            (0, 1, ["\\theta = \\tfrac{\\pi}{2}", "e^{i\\pi/2} = i"], C_GREEN, DL, RIGHT),
            (-1, 0, ["\\theta = \\pi", "e^{i\\pi} = -1"], C_ORANGE, DL, RIGHT),
        ]
        for x, y, lines, c, d, align in pts:
            p = P(x, y)
            self.add(dot(p, c, 0.1))
            lab = VGroup(*[M(s, size=34, color=c) for s in lines]).arrange(DOWN, aligned_edge=align, buff=0.12)
            lab.next_to(p, d, buff=0.12)
            if c == C_GREEN:
                lab.next_to(P(-0.04, 0.8), DL, buff=0)
            self.add(lab)
        p = P(0, -1)
        self.add(dot(p, C_PURPLE, 0.1))
        self.add(M("\\theta = \\tfrac{3\\pi}{2}:\\ \\ e^{i3\\pi/2} = -i", size=34, color=C_PURPLE)
                 .next_to(p, DR, buff=0.1))
