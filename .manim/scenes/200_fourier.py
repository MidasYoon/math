"""200 푸리에 급수 — 그림 1~4"""
import math
import numpy as np
from mstyle import *

PI = math.pi


def square_sum(x, N):
    s = np.zeros_like(x)
    for k in range(1, N + 1):
        n = 2 * k - 1
        s += 4 / PI * np.sin(n * x) / n
    return s


def polyline(ax, xs, ys, color, width):
    return VMobject(color=color, stroke_width=width, joint_type=LineJointType.ROUND).set_points_as_corners(
        [ax.c2p(x, y) for x, y in zip(xs, ys)])


def dashed(mob, dash=0.16):
    return DashedVMobject(mob, num_dashes=max(2, int(mob.get_arc_length() / dash)), dashed_ratio=0.6)


PI_NAMES = {-3: "-3\\pi", -2: "-2\\pi", -1: "-\\pi", 0: "0", 1: "\\pi", 2: "2\\pi", 3: "3\\pi"}


def pi_labels(ax, ks, y0, size=28):
    # 기준선 맞춤: 모든 라벨의 아래끝을 숫자 높이 기준 한 줄에
    base = ax.c2p(0, y0)[1] - 0.15 - T("$2\\pi$", size=size).height
    labs = [T(f"${PI_NAMES[k]}$", size=size).move_to(ax.c2p(k * PI, y0)) for k in ks]
    return VGroup(*[l.shift(UP * (base - l.get_bottom()[1])) for l in labs])


class Fig001(Scene):
    """사각파와 sin 부분합 (깁스 현상)"""

    def construct(self):
        lo, hi = -2.0, 2.0
        ax, g = make_axes([-PI, PI, PI / 2], [lo, hi, 0.5], x_numbers=False, y_decimals=1)
        self.add(g, title("$\\sin$ 파동을 더할수록 사각파에 다가가는 부분합"))
        for k, nm in [(-1, "-\\pi"), (-0.5, "-\\tfrac{\\pi}{2}"), (0, "0"), (0.5, "\\tfrac{\\pi}{2}"), (1, "\\pi")]:
            self.add(T(f"${nm}$", size=28).next_to(ax.c2p(k * PI, lo), DOWN, buff=0.15))
        self.add(Line(ax.c2p(-PI, 0), ax.c2p(PI, 0), color=C_GRAY, stroke_width=2))
        xs = np.linspace(-PI, PI, 6001)
        items = []
        for N, c, w in [(1, C_ORANGE, 4), (3, C_GREEN, 4), (10, C_BLUE, 4), (50, C_PURPLE, 3)]:
            self.add(polyline(ax, xs, square_sum(xs, N), c, w))
            lab = "항 $1$개 $(\\sin x)$" if N == 1 else f"항 ${N}$개 $(\\sin {2 * N - 1}x$ 까지$)$"
            items.append((c, T(lab, size=28), w))
        self.add(Line(ax.c2p(-PI, -1), ax.c2p(0, -1), color=C_BLACK, stroke_width=7))
        self.add(Line(ax.c2p(0, 1), ax.c2p(PI, 1), color=C_BLACK, stroke_width=7))
        self.add(DashedLine(ax.c2p(0, -1), ax.c2p(0, 1), color=C_BLACK, stroke_width=2, dash_length=0.05))
        items.append((C_BLACK, T("사각파", size=28), 7))
        # 깁스 현상 표시
        xp = PI / 100
        yp = square_sum(np.array([xp]), 50)[0]
        p = ax.c2p(xp, yp)
        note = T("약 $1.18$ (약 $9\\%$ 튀어나옴)", size=30, color=C_PURPLE)
        note.move_to(p + RIGHT * 2.6 + UP * 0.75)
        self.add(Arrow(note.get_left() + LEFT * 0.08, p + RIGHT * 0.04 + UP * 0.03, color=C_PURPLE,
                       stroke_width=3, buff=0.05, max_tip_length_to_length_ratio=0.12, tip_length=0.18), note)
        lg = legend(items)
        lg.next_to(ax.c2p(PI, lo), UL, buff=0.3)
        self.add(lg)


def area_pieces(ax, xs, ys):
    """곡선과 가로축 사이를 부호가 같은 구간끼리 다각형으로."""
    pieces = []
    start = 0
    sign = ys[0] >= 0
    for i in range(1, len(xs) + 1):
        if i == len(xs) or (ys[i] >= 0) != sign:
            seg = slice(start, i + 1 if i < len(xs) else i)
            sx, sy = xs[seg], ys[seg]
            pts = [ax.c2p(sx[0], 0)] + [ax.c2p(a, b) for a, b in zip(sx, sy)] + [ax.c2p(sx[-1], 0)]
            pieces.append((sign, pts))
            if i < len(xs):
                start, sign = i, ys[i] >= 0
    return pieces


class Fig002(Scene):
    """직교성: sin x · sin 2x 와 sin 2x · sin 2x 의 넓이"""

    def construct(self):
        fw = config.frame_width
        lo, hi = -1.0, 1.25
        panels = []
        for m, n, ttl in [(1, 2, "$\\sin x \\cdot \\sin 2x$ — 넓이 합 $0$"),
                          (2, 2, "$\\sin 2x \\cdot \\sin 2x$ — 넓이 합 $\\pi$")]:
            ax, g = make_axes([-PI, PI, PI / 2], [lo, hi, 0.25], x_numbers=False, y_decimals=2,
                              x_length=fw / 2 - 1.9, y_length=5.6, y_numbers=(m == 1))
            grp = VGroup(g)
            grp.add(pi_labels(ax, [-1, 0, 1], lo))
            xs = np.linspace(-PI, PI, 2001)
            ys = np.sin(m * xs) * np.sin(n * xs)
            for pos, pts in area_pieces(ax, xs, ys):
                if len(pts) < 4:
                    continue
                grp.add(Polygon(*pts, stroke_width=0, fill_color=C_BLUE if pos else C_ORANGE,
                                fill_opacity=0.30 if pos else 0.35))
            grp.add(Line(ax.c2p(-PI, 0), ax.c2p(PI, 0), color=C_GRAY, stroke_width=2))
            grp.add(polyline(ax, xs, ys, C_BLACK, 5))
            t = T(ttl, size=34, bold=True).next_to(ax.c2p(-PI, hi), UP, buff=0.3, aligned_edge=LEFT)
            grp.add(t)
            panels.append((ax, grp))
        (ax1, g1), (ax2, g2) = panels
        g1.move_to(LEFT * fw / 4 + RIGHT * 0.25 + UP * 0.35)
        g2.move_to(RIGHT * fw / 4 + DOWN * 0.05)
        g2.align_to(g1, DOWN)
        self.add(g1, g2)
        sq = lambda c, op: Square(0.32, stroke_width=0, fill_color=c, fill_opacity=op)
        lg = VGroup(VGroup(sq(C_BLUE, 0.30), T("위쪽 넓이 $(+)$", size=28)).arrange(RIGHT, buff=0.18),
                    VGroup(sq(C_ORANGE, 0.35), T("아래쪽 넓이 $(-)$", size=28)).arrange(RIGHT, buff=0.18))
        lg.arrange(RIGHT, buff=0.8)
        lg.to_edge(DOWN, buff=0.3)
        self.add(lg)


class Fig003(Scene):
    """도는 원 세 개 → 끝점의 높이가 부분합"""

    def construct(self):
        self.add(title("도는 원 세 개를 이어 붙이면 — 끝점의 높이가 부분합"))
        s = 1.12
        origin = np.array([-0.6, -0.55, 0])

        def P(x, y):
            return origin + s * np.array([x - 1.6, y, 0])

        off = 0.6
        x0 = 0.9
        # 보조선: 높이 -1, 0, 1
        for yv in (-1, 1):
            self.add(Line(P(-3.8, yv), P(off + 2 * PI + 0.2, yv), color=C_GRID, stroke_width=1.5))
        self.add(Line(P(-3.8, 0), P(off + 2 * PI + 0.2, 0), color=C_GRAY, stroke_width=2))
        for yv in (-1, 0, 1):
            self.add(T(f"${yv}$", size=28).next_to(P(off + 2 * PI + 0.2, yv), RIGHT, buff=0.15))
        cx, cy = -2.2, 0.0
        cols = [C_BLUE, C_GREEN, C_ORANGE]
        for i, n in enumerate([1, 3, 5]):
            r = 4 / (PI * n)
            self.add(Circle(radius=r * s, color=cols[i], stroke_width=3, stroke_opacity=0.85).move_to(P(cx, cy)))
            nx, ny = cx + r * math.cos(n * x0), cy + r * math.sin(n * x0)
            self.add(Line(P(cx, cy), P(nx, ny), color=cols[i], stroke_width=5))
            self.add(dot(P(cx, cy), cols[i], 0.06))
            cx, cy = nx, ny
        xs = np.linspace(0, 2 * PI, 2000)
        ys = square_sum(xs, 3)
        self.add(VMobject(color=C_PURPLE, stroke_width=5).set_points_as_corners([P(off + a, b) for a, b in zip(xs, ys)]))
        self.add(Line(P(off, 1), P(off + PI, 1), color=C_BLACK, stroke_width=6))
        self.add(Line(P(off + PI, -1), P(off + 2 * PI, -1), color=C_BLACK, stroke_width=6))
        self.add(DashedLine(P(cx, cy), P(off + x0, cy), color=C_RED, stroke_width=3, dash_length=0.1))
        self.add(dot(P(cx, cy), C_RED, 0.1), dot(P(off + x0, cy), C_RED, 0.1))
        cap1 = VGroup(T("원 $3$개: 빠르기 $1,\\ 3,\\ 5$배", size=28),
                      T("반지름 $\\tfrac{4}{\\pi},\\ \\tfrac{4}{3\\pi},\\ \\tfrac{4}{5\\pi}$", size=28)).arrange(DOWN, buff=0.15)
        cap1.next_to(P(-2.2, -4 / PI), DOWN, buff=0.3)
        cap2 = T("가로축: 각도 $x$ $(0 \\to 2\\pi)$", size=28).next_to(P(off + PI, -1.3), DOWN, buff=0.2)
        cap2.align_to(cap1[0], UP)
        self.add(cap1, cap2)
        lg = legend([(C_PURPLE, T("부분합 $\\tfrac{4}{\\pi}\\left(\\sin x + \\tfrac{\\sin 3x}{3} + \\tfrac{\\sin 5x}{5}\\right)$", size=28), 5),
                     (C_BLACK, T("사각파", size=28), 6)])
        lg.next_to(P(off + 2 * PI + 0.2, 1.3), UL, buff=0.1)
        lg.shift(UP * 0.35)
        self.add(lg)


class Fig004(Scene):
    """x² 를 반복한 함수와 푸리에 부분합"""

    def construct(self):
        lo, hi = -2, 12
        ax, g = make_axes([-3 * PI, 3 * PI, PI], [lo, hi, 2], x_numbers=False, y_length=config.frame_height - 3.2)
        g.shift(DOWN * 0.3)
        self.add(g, title("$x^2$ 을 반복한 함수와 푸리에 부분합"))
        self.add(pi_labels(ax, range(-3, 4), lo))
        self.add(Line(ax.c2p(-3 * PI, 0), ax.c2p(3 * PI, 0), color=C_GRAY, stroke_width=2))
        self.add(DashedLine(ax.c2p(-3 * PI, PI ** 2), ax.c2p(3 * PI, PI ** 2), color=C_RED, stroke_width=3, dash_length=0.06))
        xs = np.linspace(-3 * PI, 3 * PI, 6001)
        per = (xs + PI) % (2 * PI) - PI
        items = []
        curves = []
        for N, c, ds in [(1, C_ORANGE, True), (3, C_GREEN, True), (10, C_BLUE, False)]:
            sN = PI ** 2 / 3 + sum(4 * (-1) ** n * np.cos(n * xs) / n ** 2 for n in range(1, N + 1))
            m = polyline(ax, xs, sN, c, 4)
            curves.append(dashed(m) if ds else m)
            items.append((c, T(f"$\\cos$ 항 ${N}$개", size=28), 4, ds))
        self.add(polyline(ax, xs, per ** 2, C_BLACK, 7), *curves)
        lab = M(r"\pi^2 \approx 9.87", size=32, color=C_RED)
        lab.next_to(ax.c2p(-2 * PI, PI ** 2), UP, buff=0.12)
        self.add(lab)
        lg = legend([(C_BLACK, T("$x^2$ $(-\\pi \\sim \\pi$ 를 반복$)$", size=28), 7)] + items)
        lg.arrange(RIGHT, buff=0.5)
        lg.next_to(ax.c2p(0, hi), UP, buff=0.3)
        self.add(lg)
