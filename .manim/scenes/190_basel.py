"""190 바젤 문제 — 그림 1~3"""
import math
import numpy as np
from mstyle import *

PI = math.pi
TARGET = PI ** 2 / 6


def polyline(ax, xs, ys, color, width):
    return VMobject(color=color, stroke_width=width, joint_type=LineJointType.ROUND).set_points_as_corners(
        [ax.c2p(x, y) for x, y in zip(xs, ys)])


def clipped_segments(ax, xs, ys, lo, hi):
    """y 범위 [lo, hi] 안에 있는 구간만 이어진 조각 목록으로."""
    segs, cur = [], []
    for x, y in zip(xs, ys):
        if lo <= y <= hi:
            cur.append(ax.c2p(x, y))
        else:
            if len(cur) > 1:
                segs.append(cur)
            cur = []
    if len(cur) > 1:
        segs.append(cur)
    return segs


def log_label_row(ax, labels, y0):
    return VGroup(*[T(lab, size=28).next_to(ax.c2p(i, y0), DOWN, buff=0.15) for i, lab in enumerate(labels)])


class Fig001(Scene):
    """제곱의 역수 부분합이 π²/6 으로 다가감 (가로축 로그 눈금)"""

    def construct(self):
        ax, g = make_axes([0, 5, 1], [0.9, 1.7, 0.1], x_numbers=False, y_decimals=1,
                          x_label="더한 항의 개수 $N$", y_label="부분합")
        self.add(g, title("제곱의 역수를 더해 갈수록 $\\pi^2/6$ 에 다가가는 부분합"))
        self.add(log_label_row(ax, ["$1$", "$10$", "$100$", "$1$천", "$1$만", "$10$만"], 0.9))
        N = 100000
        ps = np.cumsum(1.0 / np.arange(1, N + 1) ** 2)
        ns = np.unique(np.logspace(0, 5, 600).astype(int))
        self.add(DashedLine(ax.c2p(0, TARGET), ax.c2p(5, TARGET), color=C_RED, stroke_width=3, dash_length=0.12))
        self.add(polyline(ax, np.log10(ns), ps[ns - 1], C_BLUE, 5))
        for n in [1, 10, 100, 1000, 10000]:
            v = ps[n - 1]
            p = ax.c2p(math.log10(n), v)
            self.add(dot(p, C_BLUE, 0.08))
            lab = T(f"${v:.4f}$", size=28)
            if n == 1:
                lab.next_to(p, RIGHT, buff=0.2)
            elif n == 10:
                lab.next_to(p, DR, buff=0.12)
            else:
                lab.next_to(p, DOWN, buff=0.2)
            self.add(lab)
        lg = legend([(C_BLUE, T("부분합 $1 + \\tfrac{1}{4} + \\tfrac{1}{9} + \\cdots + \\tfrac{1}{N^2}$", size=30)),
                     (C_RED, M(r"\pi^2/6 = 1.64493\cdots", size=34), 3, True)])
        lg.next_to(ax.c2p(5, 0.9), UL, buff=0.35)
        self.add(lg)


class Fig002(Scene):
    """sin x / x 와 무한곱 근사"""

    def construct(self):
        lo, hi = -0.5, 1.25
        ax, g = make_axes([-4 * PI, 4 * PI, PI], [lo, hi, 0.25], x_numbers=False, y_decimals=2,
                          y_length=config.frame_height - 2.9)
        g.shift(UP * 0.35)
        self.add(g, title("$\\sin x / x$ 와 무한곱을 몇 개까지 곱한 근사"))
        names = ["-4\\pi", "-3\\pi", "-2\\pi", "-\\pi", "0", "\\pi", "2\\pi", "3\\pi", "4\\pi"]
        for k, nm in zip(range(-4, 5), names):
            lab = T(f"${nm}$", size=28).move_to(ax.c2p(k * PI, lo))
            base = ax.c2p(0, lo)[1] - 0.15 - T("$2\\pi$", size=28).height
            self.add(lab.shift(UP * (base - lab.get_bottom()[1])))
        self.add(Line(ax.c2p(-4 * PI, 0), ax.c2p(4 * PI, 0), color=C_GRAY, stroke_width=2))
        self.add(Line(ax.c2p(0, lo), ax.c2p(0, hi), color=C_GRAY, stroke_width=2))
        xs = np.linspace(-4 * PI, 4 * PI, 4001)
        items = []
        for K, c in [(1, C_ORANGE), (2, C_GREEN), (5, C_BLUE), (20, C_PURPLE)]:
            p = np.ones_like(xs)
            for k in range(1, K + 1):
                p *= 1 - xs ** 2 / (k * k * PI ** 2)
            for seg in clipped_segments(ax, xs, p, lo, hi):
                m = VMobject(stroke_width=3.5, color=c).set_points_as_corners(seg)
                self.add(DashedVMobject(m, num_dashes=max(2, int(m.get_arc_length() / 0.16)), dashed_ratio=0.6))
            items.append((c, T(f"괄호 ${K}$개", size=28), 3.5, True))
        self.add(polyline(ax, xs, np.sinc(xs / PI), C_BLACK, 7))
        for k in (-4, -3, -2, -1, 1, 2, 3, 4):
            self.add(dot(ax.c2p(k * PI, 0), C_RED, 0.09))
        items.append((C_BLACK, M(r"\sin x\,/\,x", size=32), 7))
        lg = legend(items)
        lg.arrange(RIGHT, buff=0.55)
        lg.to_edge(DOWN, buff=0.3)
        self.add(lg)


class Fig003(Scene):
    """월리스 곱이 π/2 로 다가감"""

    def construct(self):
        ax, g = make_axes([0, 4, 1], [1.30, 1.60, 0.05], x_numbers=False, y_decimals=2,
                          x_label="곱한 묶음의 개수 $k$")
        self.add(g, title("월리스 곱이 $\\pi/2$ 에 다가가는 모습"))
        self.add(log_label_row(ax, ["$1$", "$10$", "$100$", "$1$천", "$1$만"], 1.30))
        K = 10000
        k = np.arange(1, K + 1)
        w = np.cumprod((2 * k) ** 2 / ((2 * k - 1.0) * (2 * k + 1.0)))
        ks = np.unique(np.logspace(0, 4, 500).astype(int))
        self.add(DashedLine(ax.c2p(0, PI / 2), ax.c2p(4, PI / 2), color=C_RED, stroke_width=3, dash_length=0.12))
        self.add(polyline(ax, np.log10(ks), w[ks - 1], C_GREEN, 5))
        for n in [1, 10, 100, 1000]:
            v = w[n - 1]
            p = ax.c2p(math.log10(n), v)
            self.add(dot(p, C_GREEN, 0.08))
            lab = T(f"${v:.4f}$", size=28)
            if n == 1:
                lab.next_to(p, RIGHT, buff=0.2)
            elif n == 10:
                lab.next_to(p, DR, buff=0.12)
            else:
                lab.next_to(p, DOWN, buff=0.2)
            self.add(lab)
        lg = legend([(C_GREEN, T("월리스 곱을 $k$ 번째 묶음까지 곱한 값", size=30)),
                     (C_RED, M(r"\pi/2 = 1.5708\cdots", size=34), 3, True)])
        lg.next_to(ax.c2p(4, 1.30), UL, buff=0.35)
        self.add(lg)
