"""180 π — arctan 과 현대 — 그림 1"""
import math
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
import numpy as np
from mstyle import *


def _errors():
    getcontext().prec = 60
    PI = D("3.14159265358979323846264338327950288419716939937510582097494459")
    s3 = D(3).sqrt()

    def binom_half(k):
        c = F(1)
        for j in range(k):
            c *= (F(1, 2) - j)
        for j in range(1, k + 1):
            c /= j
        return c

    def todec(f):
        return D(f.numerator) / D(f.denominator)

    def atan_part(x, n):
        return sum(((-1) ** k * x ** (2 * k + 1) / (2 * k + 1) for k in range(n)), F(0))

    leib, newt, mach = [], [], []
    Sl, Sn = F(0), F(0)
    for n in range(1, 31):
        k = n - 1
        Sl += F((-1) ** k, 2 * k + 1)
        Sn += binom_half(k) * (-1) ** k * F(1, 2 ** (2 * k + 1) * (2 * k + 1))
        leib.append(abs(4 * todec(Sl) - PI).log10())
        newt.append(abs(12 * (todec(Sn) - s3 / 8) - PI).log10())
        mach.append(abs(4 * todec(4 * atan_part(F(1, 5), n) - atan_part(F(1, 239), n)) - PI).log10())
    return [float(v) for v in leib], [float(v) for v in newt], [float(v) for v in mach]


class Fig001(Scene):
    """같은 항 수로 세 급수 비교 (세로축 로그)"""

    def construct(self):
        ax, g = make_axes([0, 30, 5], [-45, 0, 5], y_numbers=False, x_length=config.frame_width - 2.6,
                          x_label="사용한 항의 수 (마친은 두 $\\arctan$ 급수에 각각 이만큼)",
                          y_label="$\\pi$ 와의 오차")
        ax.x_axis.set_opacity(0)
        g.add(Line(ax.c2p(0, -45), ax.c2p(30, -45), color=C_AXIS, stroke_width=2))
        g.shift(RIGHT * 0.3)
        self.add(g, title("같은 항 수로 얼마나 정확해질까 — 세 급수 비교"))
        ticks = VGroup()
        for e in range(0, 46, 5):
            lab = M("1" if e == 0 else f"10^{{-{e}}}", size=30)
            ticks.add(lab.next_to(ax.c2p(0, -e), LEFT, buff=0.15))
        self.add(ticks)
        g[-2].next_to(ticks, LEFT, buff=0.2)  # 세로축 이름을 눈금 숫자 밖으로
        leib, newt, mach = _errors()
        N = list(range(1, 31))
        for ys, c in [(leib, C_ORANGE), (newt, C_GREEN), (mach, C_BLUE)]:
            pts = [ax.c2p(n, y) for n, y in zip(N, ys)]
            self.add(VMobject(color=c, stroke_width=4).set_points_as_corners(pts))
            for p in pts:
                self.add(dot(p, c, 0.05))
        lg = legend([
            (C_ORANGE, T("라이프니츠 \\ $\\pi = 4\\left(1 - \\tfrac{1}{3} + \\tfrac{1}{5} - \\cdots\\right)$", size=30), 4),
            (C_GREEN, T("뉴턴 \\ (반원 넓이의 이항 급수)", size=30), 4),
            (C_BLUE, T("마친 \\ $\\pi = 16\\arctan\\tfrac{1}{5} - 4\\arctan\\tfrac{1}{239}$", size=30), 4),
        ])
        lg.next_to(ax.c2p(0, -45), UR, buff=0.25)
        self.add(lg)
