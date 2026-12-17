"""050 자연상수 e — 그림 1~3"""
import math
import numpy as np
from mstyle import *

E = math.e


class Fig001(Scene):
    """(1 + 1/n)^n 이 e 로 다가감 (가로축 로그 눈금)"""

    def construct(self):
        ax, g = make_axes([0, 7.6, 1], [1.8, 2.9, 0.2], x_numbers=False, y_decimals=1,
                          x_label="$1$년에 이자를 붙이는 횟수 $n$ \\ (눈금마다 $10$배)",
                          y_label="$1$년 뒤 잔고 (원)")
        self.add(g, title("이자를 자주 붙일수록 $e$ 에 다가가는 잔고"))
        for i, lab in enumerate(["$1$", "$10$", "$100$", "$1$천", "$1$만", "$10$만", "$100$만", "$1000$만"]):
            self.add(T(lab, size=28).next_to(ax.c2p(i, 1.8), DOWN, buff=0.15))
        curve = ax.plot(lambda u: (1 + 10 ** -u) ** (10 ** u), x_range=[0, 7.6, 0.01], color=C_BLUE, stroke_width=5)
        eline = DashedLine(ax.c2p(0, E), ax.c2p(7.6, E), color=C_RED, stroke_width=3, dash_length=0.12)
        self.add(eline, curve)
        marks = [(1, "1년에 한 번", UR), (2, "반년마다", UR), (4, "분기마다", UR),
                 (12, "매달", DR), (365, "매일", DOWN), (8760, "매시간", DOWN)]
        for n, name, d in marks:
            v = (1 + 1 / n) ** n
            p = ax.c2p(math.log10(n), v)
            self.add(dot(p, C_BLUE, 0.08))
            name_tex = name.replace("1년", "$1$년")
            lab = T(f"{name_tex} \\ ${v:.4f}$", size=28)
            if n == 1:
                lab.next_to(p, RIGHT, buff=0.25)
            elif d is DOWN:
                lab.next_to(p, DOWN, buff=0.2)
            else:
                lab.next_to(p, RIGHT, buff=0.15).shift((UP if d is UR else DOWN) * 0.18)
            self.add(lab)
        lg = legend([(C_BLUE, M(r"\left(1+\tfrac{1}{n}\right)^{n}", size=36)),
                     (C_RED, M(r"e = 2.71828\cdots", size=34), 3, True)])
        lg.next_to(ax.c2p(7.6, 1.8), UL, buff=0.35)
        self.add(lg)


class Fig002(Scene):
    """1년 동안의 잔고 계단"""

    def construct(self):
        ax, g = make_axes([0, 1, 0.25], [1, 3.0, 0.25], x_numbers=False, y_decimals=2, y_label="잔고 (원)")
        self.add(g, title("원금 $1$원, 연 이율 $100\\%$ — $1$년 동안의 잔고"))
        for x, lab in zip([0, 0.25, 0.5, 0.75, 1], ["$1$월 $1$일", "$3$개월", "$6$개월", "$9$개월", "$1$년"]):
            self.add(T(lab, size=28).next_to(ax.c2p(x, 1), DOWN, buff=0.15))
        eline = DashedLine(ax.c2p(0, E), ax.c2p(1, E), color=C_RED, stroke_width=3, dash_length=0.12)
        self.add(eline, M("e", color=C_RED, size=40).next_to(ax.c2p(0.55, E), UP, buff=0.08))
        items = []
        for n, c, name in [(1, C_ORANGE, "$1$년에 한 번"), (12, C_GREEN, "매달"), (52, C_BLUE, "매주")]:
            pts = [ax.c2p(0, 1)]
            for k in range(n):
                v = (1 + 1 / n) ** k
                pts += [ax.c2p((k + 1) / n, v), ax.c2p((k + 1) / n, (1 + 1 / n) ** (k + 1))]
            self.add(VMobject(color=c, stroke_width=4).set_points_as_corners(pts))
            items.append((c, T(f"{name} $(n = {n}) \\to {(1 + 1 / n) ** n:.4f}$", size=30), 5))
        self.add(ax.plot(np.exp, x_range=[0, 1], color=C_BLACK, stroke_width=7))
        items.append((C_BLACK, T("연속 복리 $e^{t} \\to 2.7183$", size=30), 7))
        lg = legend(items)
        lg.next_to(ax.c2p(0, 2.55), DR, buff=0.2)
        self.add(lg)


class Fig003(Scene):
    """2^x, e^x, 3^x 와 x = 0 에서의 접선"""

    def construct(self):
        ax, g = make_axes([-1.5, 1.5, 0.5], [-0.5, 3.5, 0.5], y_decimals=1, x_decimals=1)
        self.add(g, title("$x = 0$ 에서의 접선 기울기 (점선) — 딱 $1$이 되는 밑이 $e$"))
        items = []
        for a, c, name in [(2, C_GREEN, "2^{x}"), (E, C_BLACK, "e^{x}"), (3, C_PURPLE, "3^{x}")]:
            k = math.log(a)
            w = 7 if a == E else 5
            self.add(ax.plot(lambda x, a=a: a ** x, x_range=[-1.5, min(1.5, math.log(3.5) / k)], color=c, stroke_width=w))
            x1 = max(-1.2, -1 / k)
            self.add(DashedLine(ax.c2p(x1, 1 + x1 * k), ax.c2p(1.2, 1 + 1.2 * k), color=c,
                                stroke_width=3, dash_length=0.1))
            slope = "1" if a == E else f"{k:.3f}"
            items.append((c, T(f"${name}$ \\ (기울기 ${slope}$)", size=32), w))
        p = ax.c2p(0, 1)
        self.add(dot(p, C_BLACK, 0.09), M("(0,\\,1)", size=32).next_to(p, UL, buff=0.12))
        lg = legend(items)
        lg.next_to(ax.c2p(-1.5, 3.5), DR, buff=0.3)
        self.add(lg)
