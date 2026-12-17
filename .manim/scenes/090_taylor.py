"""090 테일러 급수 — 그림 1~6"""
import math
import numpy as np
from mstyle import *

C_TEAL = "#0e9aa7"
C_CRIMSON = "#d0306a"
FW = config.frame_width


# ── 이 글 전용 도우미 ──────────────────────────────────────────
def _segments(f, xr, yr, n=3000):
    """y 범위 안에 있는 부분만 잘라 (x, y) 조각 목록으로. 경계에서는 보간해서 정확히 자름."""
    xs = np.linspace(xr[0], xr[1], n)
    with np.errstate(all="ignore"):
        ys = np.array([f(x) for x in xs], dtype=float)
    lo, hi = yr
    segs, cur = [], []
    for i in range(n):
        x, y = xs[i], ys[i]
        ok = np.isfinite(y) and lo <= y <= hi
        if ok:
            if not cur and i > 0 and np.isfinite(ys[i - 1]) and abs(ys[i - 1] - y) < (hi - lo) * 5:
                yb = hi if ys[i - 1] > hi else lo
                xb = xs[i - 1] + (yb - ys[i - 1]) / (y - ys[i - 1]) * (x - xs[i - 1])
                cur.append((xb, yb))
            cur.append((x, y))
        else:
            if cur:
                if np.isfinite(y) and abs(y - ys[i - 1]) < (hi - lo) * 5:
                    yb = hi if y > hi else lo
                    xp, yp = xs[i - 1], ys[i - 1]
                    xb = xp + (yb - yp) / (y - yp) * (x - xp)
                    cur.append((xb, yb))
                segs.append(cur)
                cur = []
    if cur:
        segs.append(cur)
    return [s for s in segs if len(s) > 1]


def curve(ax, f, xr, yr, color, width=4, dashed=False, dash=0.09):
    g = VGroup()
    for s in _segments(f, xr, yr):
        pts = [ax.c2p(x, y) for x, y in s]
        vm = VMobject(color=color, stroke_width=width).set_points_as_corners(pts)
        if dashed:
            length = sum(np.linalg.norm(pts[i + 1] - pts[i]) for i in range(len(pts) - 1))
            vm = DashedVMobject(vm, num_dashes=max(2, int(length / (2 * dash))), dashed_ratio=0.6)
        g.add(vm)
    return g


def band(ax, x0, x1, yr, color, opacity=0.12):
    return Polygon(ax.c2p(x0, yr[0]), ax.c2p(x1, yr[0]), ax.c2p(x1, yr[1]), ax.c2p(x0, yr[1]),
                   stroke_width=0, fill_color=color, fill_opacity=opacity)


def zero_axes(ax, xr, yr):
    """x = 0, y = 0 의 회색 선 (기존 그림처럼)."""
    g = VGroup()
    if xr[0] < 0 < xr[1]:
        g.add(Line(ax.c2p(0, yr[0]), ax.c2p(0, yr[1]), color=C_GRAY, stroke_width=2.5))
    if yr[0] < 0 < yr[1]:
        g.add(Line(ax.c2p(xr[0], 0), ax.c2p(xr[1], 0), color=C_GRAY, stroke_width=2.5))
    return g


def frame_axes(xr, yr, **kw):
    """오른쪽에 범례 자리를 남긴 축."""
    ax, g = make_axes(xr, yr, x_length=FW - 5.7, **kw)
    g.shift(LEFT * 1.95)
    return ax, g


def put_legend(scene, ax, xr, yr, items, size=26):
    lg = legend(items, size=size)
    lg.next_to(ax.c2p(xr[1], yr[1]), RIGHT, buff=0.4, aligned_edge=UP)
    scene.add(lg)


def taylor_poly(coefs, a=0.0):
    return lambda x: sum(c * (x - a) ** k for k, c in enumerate(coefs))


# ── 그림 ──────────────────────────────────────────────────────
class Fig001(Scene):
    """e^x 를 0차 ~ 3차 다항식으로"""

    def construct(self):
        xr, yr = [-3, 3, 1], [-3, 8, 2]
        ax, g = frame_axes(xr, [-2, 8, 2])
        yr = [-2, 8]
        self.add(g, zero_axes(ax, xr, yr), title("$e^{x}$ 를 $0$차 $\\sim$ $3$차 다항식으로 흉내 내기"))
        cols = [C_ORANGE, C_GREEN, C_BLUE, C_PURPLE]
        labels = ["$0$차 : $1$", "$1$차 : $1 + x$", "$2$차 : $1 + x + \\frac{x^{2}}{2!}$",
                  "$3$차 : $1 + x + \\frac{x^{2}}{2!} + \\frac{x^{3}}{3!}$"]
        items = []
        for k in range(4):
            p = taylor_poly([1 / math.factorial(j) for j in range(k + 1)])
            self.add(curve(ax, p, xr, yr, cols[k], 4, dashed=True))
            items.append((cols[k], T(labels[k], size=28), 4, True))
        self.add(curve(ax, np.exp, xr, yr, C_BLACK, 7))
        items.append((C_BLACK, T("$e^{x}$ (원래 함수)", size=28), 7))
        put_legend(self, ax, xr, yr, items)


class Fig002(Scene):
    """sin x: 차수를 올릴수록 겹치는 구간이 넓어진다"""

    def construct(self):
        xr, yr = [-2 * PI, 2 * PI, PI], [-2, 2, 1]
        ax, g = frame_axes(xr, yr, x_numbers=False)
        yr2 = [-2, 2]
        self.add(g, zero_axes(ax, xr, yr2), title("$\\sin x$ : 차수를 올릴수록 겹치는 구간이 넓어진다"))
        for v, lab in zip([-2 * PI, -PI, 0, PI, 2 * PI], ["$-2\\pi$", "$-\\pi$", "$0$", "$\\pi$", "$2\\pi$"]):
            self.add(T(lab, size=28).next_to(ax.c2p(v, -2), DOWN, buff=0.15))
        cols = [C_ORANGE, C_GREEN, C_BLUE, C_PURPLE, C_CRIMSON, C_TEAL]
        items = []
        for i, n in enumerate([1, 3, 5, 7, 9, 11]):
            coefs = [0.0] * (n + 1)
            for k in range(1, n + 1, 2):
                coefs[k] = (-1) ** ((k - 1) // 2) / math.factorial(k)
            self.add(curve(ax, taylor_poly(coefs), xr, yr2, cols[i], 4, dashed=True))
            items.append((cols[i], T(f"${n}$차까지", size=28), 4, True))
        self.add(curve(ax, np.sin, xr, yr2, C_BLACK, 7))
        items.append((C_BLACK, T("$\\sin x$ (원래 함수)", size=28), 7))
        put_legend(self, ax, xr, yr2, items)


def _band_label(ax, text, x, y_top, color):
    t = T(text, size=28, color=color).next_to(ax.c2p(x, y_top), DR, buff=0.18)
    bg = BackgroundRectangle(t, color=WHITE, fill_opacity=0.85, buff=0.07)
    return VGroup(bg, t)


class Fig003(Scene):
    """1/(1-x): 구간 밖에서는 차수를 올릴수록 더 멀어진다"""

    def construct(self):
        xr = [-2, 2, 1]
        ax, g = frame_axes(xr, [-2, 6, 2])
        yr = [-3, 6]
        self.add(band(ax, -1, 1, [-2, 6], C_GREEN), g)
        self.add(zero_axes(ax, xr, [-2, 6]), title("$\\frac{1}{1-x}$ : 구간 밖에서는 차수를 올릴수록 더 멀어진다"))
        yr = [-2, 6]
        self.add(_band_label(ax, "수렴 구간 $-1 < x < 1$", -1, 6, C_GREEN))
        cols = [C_ORANGE, C_GREEN, C_BLUE, C_PURPLE]
        items = []
        for c, n in zip(cols, [2, 5, 10, 20]):
            self.add(curve(ax, taylor_poly([1.0] * (n + 1)), xr, yr, c, 4, dashed=True))
            items.append((c, T(f"${n}$차까지", size=28), 4, True))
        self.add(curve(ax, lambda x: 1 / (1 - x) if abs(1 - x) > 1e-9 else np.nan, xr, yr, C_BLACK, 7))
        items.append((C_BLACK, T("$\\frac{1}{1-x}$ (원래 함수)", size=28), 7))
        put_legend(self, ax, xr, yr, items)


class Fig004(Scene):
    """1/(1+x^2): 함수는 매끄러운데도 구간 밖에서 어긋난다"""

    def construct(self):
        xr, yr = [-2, 2, 1], [-1, 2, 1]
        ax, g = frame_axes(xr, yr)
        yr2 = [-1, 2]
        self.add(band(ax, -1, 1, yr2, C_GREEN), g)
        self.add(zero_axes(ax, xr, yr2), title("$\\frac{1}{1+x^{2}}$ : 함수는 매끄러운데도 구간 밖에서 어긋난다"))
        self.add(_band_label(ax, "수렴 구간 $-1 < x < 1$", -1, 2, C_GREEN))
        cols = [C_ORANGE, C_GREEN, C_BLUE, C_PURPLE]
        items = []
        for c, n in zip(cols, [2, 6, 10, 20]):
            coefs = [0.0] * (n + 1)
            for k in range(0, n + 1, 2):
                coefs[k] = (-1) ** (k // 2)
            self.add(curve(ax, taylor_poly(coefs), xr, yr2, c, 4, dashed=True))
            items.append((c, T(f"${n}$차까지", size=28), 4, True))
        self.add(curve(ax, lambda x: 1 / (1 + x * x), xr, yr2, C_BLACK, 7))
        items.append((C_BLACK, T("$\\frac{1}{1+x^{2}}$ (원래 함수)", size=28), 7))
        put_legend(self, ax, xr, yr2, items)


class Fig005(Scene):
    """복소평면: 1/(1+x^2) 의 급수가 성립하는 원"""

    def construct(self):
        u = 1.3  # 한 칸 길이
        r = 2.5
        origin = RIGHT * 2.0 + DOWN * 0.45

        def P(a, b):
            return origin + RIGHT * a * u + UP * b * u

        grid = VGroup()
        for k in range(-2, 3):
            grid.add(Line(P(k, -r), P(k, r), color=C_GRID, stroke_width=1.5))
            grid.add(Line(P(-r, k), P(r, k), color=C_GRID, stroke_width=1.5))
        self.add(grid)
        self.add(Arrow(P(-r, 0), P(r + 0.25, 0), buff=0, color=C_GRAY, stroke_width=2.5,
                       tip_length=0.2, max_tip_length_to_length_ratio=1))
        self.add(Arrow(P(0, -r), P(0, r + 0.25), buff=0, color=C_GRAY, stroke_width=2.5,
                       tip_length=0.2, max_tip_length_to_length_ratio=1))
        self.add(T("실수축", size=30).next_to(P(r + 0.25, 0), DOWN, buff=0.25).shift(LEFT * 0.35))
        self.add(T("허수축", size=30).next_to(P(0, r + 0.25), RIGHT, buff=0.2).shift(DOWN * 0.15))

        disk = Circle(radius=u, color=C_GREEN, stroke_width=0, fill_color=C_GREEN, fill_opacity=0.12).move_to(origin)
        ring = DashedVMobject(Circle(radius=u, color=C_GREEN, stroke_width=4).move_to(origin), num_dashes=40)
        self.add(disk, ring)
        self.add(Line(P(-1, 0), P(1, 0), color=C_GREEN, stroke_width=10))
        for a in (-1, 1):
            self.add(Circle(radius=0.09, color=C_GREEN, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(P(a, 0)))
        self.add(T("$-1$", size=28).next_to(P(-1, 0), DL, buff=0.12))
        self.add(T("$1$", size=28).next_to(P(1, 0), DR, buff=0.12))
        self.add(T("$0$", size=28).next_to(P(0, 0), DL, buff=0.12))
        self.add(dot(P(0, 0), C_BLACK, 0.06))

        self.add(DashedLine(P(0.06, 0), P(0.06, 1), color=C_RED, stroke_width=2.5, dash_length=0.06))
        self.add(T("거리 $1$", size=26, color=C_RED).next_to(P(0, 0.45), LEFT, buff=0.12))
        for b, txt in [(1, "$i \\;\\to\\;$ 분모 $1 + i^{2} = 0$"), (-1, "$-i \\;\\to\\;$ 분모 $1 + (-i)^{2} = 0$")]:
            self.add(dot(P(0, b), C_RED, 0.12))
            lab = T(txt, size=28, color=C_RED, bold=True)
            lab.next_to(P(0, b), RIGHT, buff=0.25).shift((UP if b > 0 else DOWN) * 0.3)
            self.add(lab)

        t = T("복소평면 : $\\frac{1}{1+x^{2}}$ 의 급수가 성립하는 원", size=40, bold=True)
        t.to_corner(UL, buff=0.35)
        rows = [("초록 원 : 급수가 성립하는 범위", "(반지름 $1$)", C_GREEN),
                ("굵은 초록 선 : 실수에서 성립하는", "범위 $-1 < x < 1$", C_GREEN),
                ("빨간 점 : 분모가 $0$ 이 되는 점", "(문제가 생기는 점)", C_RED)]
        notes = VGroup()
        for l1, l2, c in rows:
            a1 = T(l1, size=28, color=c)
            a2 = T(l2, size=28, color=c).next_to(a1, DOWN, aligned_edge=LEFT, buff=0.14).shift(RIGHT * 0.4)
            notes.add(VGroup(a1, a2))
        notes.arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        notes.next_to(t, DOWN, aligned_edge=LEFT, buff=0.7)
        self.add(t, notes)


class Fig006(Scene):
    """1/(1-x): 중심을 옮기면 성립하는 범위도 옮겨 간다"""

    def construct(self):
        xr, yr = [-4, 4, 1], [-4, 4, 2]
        ax, g = frame_axes(xr, yr)
        yr2 = [-4, 4]
        self.add(band(ax, -3, 1, yr2, C_BLUE), band(ax, 1, 3, yr2, C_PURPLE), g)
        self.add(zero_axes(ax, xr, yr2), title("$\\frac{1}{1-x}$ : 중심을 옮기면 성립하는 범위도 옮겨 간다"))
        self.add(_band_label(ax, "중심 $-1$ : $-3 < x < 1$", -3, 4, C_BLUE))
        self.add(_band_label(ax, "중심 $2$ : $1 < x < 3$", 1, 4, C_PURPLE))
        # 1/(1-x) = sum (x-a)^k / (1-a)^(k+1)
        items = []
        for a, c in [(-1, C_BLUE), (2, C_PURPLE)]:
            coefs = [1 / (1 - a) ** (k + 1) for k in range(13)]
            self.add(curve(ax, taylor_poly(coefs, a), xr, yr2, c, 4, dashed=True))
            items.append((c, T(f"중심 ${a}$ (${12}$차까지)", size=28), 4, True))
        self.add(curve(ax, lambda x: 1 / (1 - x) if abs(1 - x) > 1e-9 else np.nan, xr, yr2, C_BLACK, 7))
        items.append((C_BLACK, T("$\\frac{1}{1-x}$ (원래 함수)", size=28), 7))
        put_legend(self, ax, xr, yr2, items)
