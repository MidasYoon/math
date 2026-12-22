"""220 가우스 적분 — 그림 1~4"""
import math
import numpy as np
from mstyle import *


def fill_under(ax, f, a, b, color, opacity, n=300):
    xs = np.linspace(a, b, n)
    pts = [ax.c2p(a, 0)] + [ax.c2p(x, f(x)) for x in xs] + [ax.c2p(b, 0)]
    return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)


class Fig001(Scene):
    """e^{-x^2} 아래 넓이"""

    def construct(self):
        ax, g = make_axes([-3.5, 3.5, 0.5], [0, 1.1, 0.2], x_decimals=1, y_decimals=1)
        self.add(g, title("종 모양 곡선 $e^{-x^{2}}$ 와 그 아래 넓이"))
        f = lambda x: math.exp(-x * x)
        self.add(fill_under(ax, f, -3.5, 3.5, C_BLUE, 0.18))
        self.add(ax.plot(f, x_range=[-3.5, 3.5, 0.01], color=C_BLACK, stroke_width=6))
        self.add(T("칠한 넓이 전체 \\\\ $=\\sqrt{\\pi} \\approx 1.7725$", size=34, color=C_BLUE).move_to(ax.c2p(0, 0.33)))
        p = ax.c2p(0, 1)
        self.add(dot(p, C_BLACK, 0.09), T("$x = 0$ 에서 높이 $1$", size=28).next_to(p, UR, buff=0.12).shift(RIGHT * 0.55))
        q = ax.c2p(2.2, f(2.2))
        lab = T("양쪽 끝으로 갈수록 \\\\ 빠르게 $0$ 에 붙음", size=28).move_to(ax.c2p(2.65, 0.42))
        self.add(lab, Arrow(lab.get_bottom() + LEFT * 0.3, q, buff=0.08, color=C_GRAY, stroke_width=3,
                            max_tip_length_to_length_ratio=0.15))
        lg = legend([(C_BLACK, M("y = e^{-x^{2}}", size=36), 6)])
        lg.next_to(ax.c2p(-3.5, 1.1), DR, buff=0.25)
        self.add(lg)


def _blues(t):
    t = min(max(t, 0), 1)
    return interpolate_color(ManimColor("#d6e6f4"), ManimColor("#08519c"), t)


class Fig002(Scene):
    """언덕 z = e^{-(x^2+y^2)} — 비스듬히 본 모습과 등고선"""

    def construct(self):
        fw = config.frame_width
        # ── 왼쪽: 직교 투영으로 그린 언덕 ──
        el, az = math.radians(28), math.radians(-55)
        d = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
        ex = np.array([-math.sin(az), math.cos(az), 0])
        ey = np.cross(d, ex)
        S, ZS = 0.92, 2.4
        origin = np.array([-fw / 4 - 0.05, -1.15, 0])

        def P(x, y, z):
            v = np.array([x, y, z * ZS / S])
            return origin + S * (np.dot(v, ex) * RIGHT + np.dot(v, ey) * UP)

        def depth(x, y, z):
            return np.dot(np.array([x, y, z * ZS / S]), d)

        L = 2.2
        # 바닥 테두리와 축 (언덕 뒤)
        floor = Polygon(P(-L, -L, 0), P(L, -L, 0), P(L, L, 0), P(-L, L, 0), stroke_width=1.5,
                        stroke_color=C_GRID, fill_color="#f4f4f4", fill_opacity=1)
        back = VGroup(floor)
        for t in [-2, -1, 0, 1, 2]:
            back.add(Line(P(t, -L, 0), P(t, L, 0), color=C_GRID, stroke_width=1.2))
            back.add(Line(P(-L, t, 0), P(L, t, 0), color=C_GRID, stroke_width=1.2))
        # z 축 (뒤쪽 모서리)
        zc = (L, L) if np.dot(np.array([L, L, 0]), d) < np.dot(np.array([-L, L, 0]), d) else (-L, L)
        zc = (L, L)
        back.add(Line(P(zc[0], zc[1], 0), P(zc[0], zc[1], 1.0), color=C_AXIS, stroke_width=2))
        for zt in [0, 0.5, 1.0]:
            back.add(Line(P(zc[0], zc[1], zt), P(zc[0], zc[1], zt) + RIGHT * 0.08, color=C_AXIS, stroke_width=2))
            back.add(T(f"${zt:.1f}$", size=26).next_to(P(zc[0], zc[1], zt), RIGHT, buff=0.15))
        self.add(back)
        n = 44
        g = np.linspace(-L, L, n + 1)
        quads = []
        for i in range(n):
            for j in range(n):
                xs = [g[i], g[i + 1], g[i + 1], g[i]]
                ys = [g[j], g[j], g[j + 1], g[j + 1]]
                zs = [math.exp(-(x * x + y * y)) for x, y in zip(xs, ys)]
                zm = sum(zs) / 4
                cx, cy = (g[i] + g[i + 1]) / 2, (g[j] + g[j + 1]) / 2
                quads.append((depth(cx, cy, zm), [P(x, y, z) for x, y, z in zip(xs, ys, zs)], zm))
        quads.sort(key=lambda q: q[0])
        surf = VGroup()
        for _, pts, zm in quads:
            c = _blues(zm)
            surf.add(Polygon(*pts, stroke_width=0.6, stroke_color=c, fill_color=c, fill_opacity=1))
        self.add(surf)
        # 앞쪽 x, y 축 눈금
        front = VGroup()
        front.add(Line(P(-L, -L, 0), P(L, -L, 0), color=C_AXIS, stroke_width=2))
        front.add(Line(P(L, -L, 0), P(L, L, 0), color=C_AXIS, stroke_width=2))
        for t in [-2, 0, 2]:
            front.add(T(f"${t}$", size=26).next_to(P(t, -L, 0), DOWN + LEFT * 0.4, buff=0.12))
            front.add(T(f"${t}$", size=26).next_to(P(L, t, 0), DOWN + RIGHT * 0.6, buff=0.12))
        front.add(M("x", size=32).next_to(P(0, -L, 0), DOWN + LEFT * 0.4, buff=0.55))
        front.add(M("y", size=32).next_to(P(L, 0, 0), DOWN + RIGHT * 0.6, buff=0.6))
        self.add(front)
        t1 = T("언덕 --- 높이 $z = e^{-(x^{2}+y^{2})}$", size=36, bold=True).to_corner(UL, buff=0.35)
        self.add(t1)

        # ── 오른쪽: 등고선 ──
        R = 2.2
        side = 5.6
        ctr = np.array([fw / 4 + 0.6, -0.35, 0])
        ax = Axes(x_range=[-R, R, 0.5], y_range=[-R, R, 0.5], x_length=side, y_length=side, tips=False,
                  axis_config={"color": C_AXIS, "stroke_width": 0, "include_ticks": False}).move_to(ctr)
        grid = VGroup()
        for v in np.arange(-2, 2.01, 1.0):
            grid.add(Line(ax.c2p(v, -R), ax.c2p(v, R), color=C_GRID, stroke_width=1.5))
            grid.add(Line(ax.c2p(-R, v), ax.c2p(R, v), color=C_GRID, stroke_width=1.5))
        grid.add(Rectangle(width=side, height=side, stroke_color=C_GRID, stroke_width=1.5).move_to(ctr))
        grid.add(Line(ax.c2p(-R, 0), ax.c2p(R, 0), color=C_GRAY, stroke_width=2))
        grid.add(Line(ax.c2p(0, -R), ax.c2p(0, R), color=C_GRAY, stroke_width=2))
        self.add(grid)
        for v in [-2, -1, 0, 1, 2]:
            self.add(T(f"${v}$", size=26).next_to(ax.c2p(v, -R), DOWN, buff=0.12))
            self.add(T(f"${v}$", size=26).next_to(ax.c2p(-R, v), LEFT, buff=0.12))
        self.add(M("x", size=30).next_to(ax.c2p(0, -R), DOWN, buff=0.5))
        self.add(M("y", size=30).next_to(ax.c2p(-R, 0), LEFT, buff=0.5))
        unit = side / (2 * R)
        angs = {0.1: 20, 0.3: 150, 0.5: -60, 0.7: 185, 0.9: 40}
        for lv in [0.1, 0.3, 0.5, 0.7, 0.9]:
            r = math.sqrt(-math.log(lv))
            self.add(Circle(radius=r * unit, color=C_BLUE, stroke_width=4).move_to(ax.c2p(0, 0)))
            a = math.radians(angs[lv])
            pos = ax.c2p(r * math.cos(a), r * math.sin(a))
            lab = T(f"높이 ${lv:.1f}$", size=20, color=C_BLUE)
            bg = BackgroundRectangle(lab, color=WHITE, fill_opacity=1, buff=0.03)
            rot = a - PI / 2
            if math.cos(rot) < 0:
                rot += PI
            self.add(VGroup(bg, lab).rotate(rot).move_to(pos))
        t2 = T("위에서 본 등고선 --- 모두 원", size=36, bold=True)
        t2.move_to([ctr[0] - side / 2, t1.get_center()[1], 0], aligned_edge=LEFT)
        self.add(t2)


class Fig003(Scene):
    """언덕을 위에서 보고 얇은 고리로 자르기"""

    def construct(self):
        self.add(title("언덕을 위에서 보고 얇은 고리로 자르기"))
        u = 1.6
        O = np.array([-2.6, -0.35, 0])
        r0, dr = 1.25, 0.25
        self.add(AnnularSector(inner_radius=r0 * u, outer_radius=(r0 + dr) * u, angle=TAU,
                               fill_color=C_ORANGE, fill_opacity=0.55, stroke_width=0).move_to(O))
        for r in np.arange(0.25, 2.01, 0.25):
            self.add(Circle(radius=r * u, color="#bbbbbb", stroke_width=2).move_to(O))
        a = math.radians(130)
        tip = O + r0 * u * np.array([math.cos(a), math.sin(a), 0])
        self.add(Line(O, tip, color=C_BLUE, stroke_width=5))
        self.add(M("r", size=40, color=C_BLUE).move_to(O + (tip - O) * 0.5 + np.array([0.12, 0.28, 0])))
        self.add(dot(O, C_BLACK, 0.07))
        p1, p2 = O + RIGHT * (r0 * u - 0.03), O + RIGHT * ((r0 + dr) * u + 0.03)
        self.add(DoubleArrow(p1, p2, buff=0, color=C_BLACK, stroke_width=3, tip_length=0.12,
                             max_tip_length_to_length_ratio=0.5))
        self.add(M("dr", size=32, color=C_BLACK).next_to((p1 + p2) / 2, UP, buff=0.12))
        tx = O[0] + 2.25 * u + 0.4
        l1 = T("두께 $dr$", size=34, color=C_BLACK).move_to([tx, O[1] + 1.1 * u, 0], aligned_edge=LEFT)
        self.add(l1, Line(p2 + UP * 0.03, l1.get_left() + LEFT * 0.08, color=C_GRAY, stroke_width=1.5))
        b = math.radians(-60)
        q = O + (r0 + dr / 2) * u * np.array([math.cos(b), math.sin(b), 0])
        l2 = T("둘레 $2\\pi r$", size=34, color=C_ORANGE).move_to([tx, O[1] - 1.2 * u, 0], aligned_edge=LEFT)
        self.add(l2, Line(q, l2.get_left() + LEFT * 0.08, color=C_GRAY, stroke_width=1.5))
        l3 = T("고리 바닥 넓이 \\\\ $\\approx 2\\pi r \\times dr$", size=34)
        l3.move_to([tx, O[1] - 0.1, 0], aligned_edge=LEFT)
        self.add(l3)


class Fig004(Scene):
    """e^{-x^2} 와 e^{-t^2/2}"""

    def construct(self):
        ax, g = make_axes([-4.5, 4.5, 0.5], [0, 1.1, 0.2], x_numbers=False, y_decimals=1)
        for x in range(-4, 5):
            g.add(T(f"${x}$", size=28).next_to(ax.c2p(x, 0), DOWN, buff=0.15))
        self.add(g, title("가로로 $\\sqrt{2}$ 배 늘이면 넓이도 $\\sqrt{2}$ 배"))
        f1 = lambda x: math.exp(-x * x)
        f2 = lambda x: math.exp(-x * x / 2)
        self.add(fill_under(ax, f2, -4.5, 4.5, C_GREEN, 0.15), fill_under(ax, f1, -4.5, 4.5, C_BLUE, 0.22))
        self.add(ax.plot(f1, x_range=[-4.5, 4.5, 0.01], color=C_BLUE, stroke_width=5))
        self.add(ax.plot(f2, x_range=[-4.5, 4.5, 0.01], color=C_GREEN, stroke_width=5))
        for xv in (0.5, 1.0):
            y0 = f1(xv)
            self.add(Arrow(ax.c2p(xv, y0), ax.c2p(xv * math.sqrt(2), y0), buff=0, color=C_GRAY, stroke_width=4,
                           max_tip_length_to_length_ratio=0.35, tip_length=0.16))
        self.add(T("가로로 $\\sqrt{2}$ 배 늘이기", size=30).move_to(ax.c2p(1.75, 0.66), aligned_edge=LEFT))
        lg = legend([(C_BLUE, T("$e^{-x^{2}}$ \\ 넓이 $\\sqrt{\\pi} \\approx 1.7725$", size=30)),
                     (C_GREEN, T("$e^{-t^{2}/2}$ \\ 넓이 $\\sqrt{2\\pi} \\approx 2.5066$", size=30))])
        lg.next_to(ax.c2p(-4.5, 1.1), DR, buff=0.25)
        self.add(lg)
