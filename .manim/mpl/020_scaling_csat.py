"""020 확대·축소로 푸는 수능 문제 — 그림 1~9 (matplotlib, mplstyle)
사용: python 020_scaling_csat.py <출력 폴더>
"""
import sys, os, math
from mplstyle import *
import numpy as np

outdir = sys.argv[1]
FIGSIZE = (9.3, 5.4)
L = math.log


def out(n):
    return os.path.join(outdir, f"fig-{n:03d}.png")


def clean(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def arrow(ax, p, q, color=C_GRAY, lw=1.6, ls="-"):
    ax.annotate("", xy=q, xytext=p,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, ls=ls, mutation_scale=16,
                                shrinkA=4, shrinkB=4), zorder=5)


def ticks(ax, xs=None, ys=None):
    if xs is not None:
        ax.set_xticks(xs, [rf"${v:g}$" for v in xs])
    if ys is not None:
        ax.set_yticks(ys, [rf"${v:g}$" for v in ys])


def axes0(ax):
    ax.axhline(0, color=C_BLACK, lw=0.8)
    ax.axvline(0, color=C_BLACK, lw=0.8)
    ax.grid(True, color=C_GRID, lw=0.8)
    clean(ax)


def bisect(f, a, b):
    fa = f(a)
    for _ in range(200):
        m = (a + b) / 2
        fm = f(m)
        if fa * fm <= 0:
            b = m
        else:
            a, fa = m, fm
    return (a + b) / 2


def pt(ax, x, y, color, ms=8, z=7):
    ax.plot(x, y, "o", color=color, ms=ms, zorder=z)


# 그림 1: 2008 가·나 16 — log_3 x 는 log_2 x 를 세로로 log_3 2 배
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$\log_3 x$ 는 $\log_2 x$ 를 세로로 $\log_3 2$ 배")
x = np.linspace(0.12, 3.2, 600)
ax.plot(x, np.log2(x), color=C_BLUE, lw=2.5, label=r"$y = \log_2 x$")
ax.plot(x, np.log(x) / L(3), color=C_ORANGE, lw=2.5, label=r"$y = \log_3 x$")
ax.plot(x, 2 - x, color=C_GREEN, lw=2.2, label=r"$y = 2 - x$")
for u in (0.25, 0.5, 2.6, 3.1):
    arrow(ax, (u, math.log2(u)), (u, L(u) / L(3)))
x1 = bisect(lambda t: math.log2(t) - (2 - t), 1, 2)
x2 = bisect(lambda t: L(t) / L(3) - (2 - t), 1, 2)
pt(ax, x1, 2 - x1, C_BLUE)
pt(ax, x2, 2 - x2, C_ORANGE)
ax.annotate(r"$(x_1,\ y_1)$", xy=(x1, 2 - x1), xytext=(1.05, 1.2), color=C_BLUE, fontsize=13,
            arrowprops=dict(arrowstyle="-", color=C_BLUE, lw=0.8, shrinkB=5))
ax.annotate(r"$(x_2,\ y_2)$", xy=(x2, 2 - x2), xytext=(1.72, -0.25), color=C_ORANGE, fontsize=13, va="top",
            arrowprops=dict(arrowstyle="-", color=C_ORANGE, lw=0.8, shrinkB=5))
pt(ax, 1, 0, C_BLACK, ms=6)
ax.set_xlim(0, 3.2)
ax.set_ylim(-3.2, 2.3)
ticks(ax, [0, 1, 2, 3], [-3, -2, -1, 0, 1, 2])
axes0(ax)
ax.legend(loc="lower right", fontsize=12, frameon=False)
save(fig, out(1))

# 그림 2: 2009 나 11 — a = 1/4 일 때 log_{1/2} x 는 log_{1/4} x 의 세로 2배
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$a = \tfrac14$ 일 때 $\log_{2a} x$ 는 $\log_a x$ 의 세로 $2$배")
a = 0.25
x = np.linspace(0.03, 1.6, 600)
ax.plot(x, np.log(x) / L(a), color=C_BLUE, lw=2.5, label=r"$y = \log_{\frac14} x$")
ax.plot(x, np.log(x) / L(2 * a), color=C_ORANGE, lw=2.5, label=r"$y = \log_{\frac12} x$")
ax.plot(x, x, color=C_GREEN, lw=2.2, label=r"$y = x$")
for u in (0.1, 0.25, 0.4):
    arrow(ax, (u, L(u) / L(a)), (u, L(u) / L(2 * a)))
p = 0.5
q = bisect(lambda t: (2 * a) ** t - t, 1e-6, 1)
pt(ax, p, p, C_BLUE)
pt(ax, q, q, C_ORANGE)
ax.text(p + 0.03, p - 0.12, r"$(p,\ p)$", color=C_BLUE, fontsize=13, va="top")
ax.annotate(r"$(q,\ q)$", xy=(q, q), xytext=(0.72, 1.0), color=C_ORANGE, fontsize=13,
            arrowprops=dict(arrowstyle="-", color=C_ORANGE, lw=0.8, shrinkB=5))
ax.set_xlim(0, 1.6)
ax.set_ylim(-0.7, 3.4)
ticks(ax, [0, 0.5, 1, 1.5], [0, 1, 2, 3])
axes0(ax)
ax.legend(loc="upper right", fontsize=12, frameon=False)
save(fig, out(2))

# 그림 3: 2021 가13 — 직선 y = 1 위에서 점 (0, 1) 중심 가로 4배
fig, ax = plt.subplots(figsize=FIGSIZE)
a = 0.4
title(ax, r"$a = 0.4$ 일 때 네 점 $\mathrm{A}$, $\mathrm{B}$, $\mathrm{C}$, $\mathrm{D}$")
x = np.linspace(0.06, 3.3, 800)
ax.plot(x, np.log(x) / L(a), color=C_BLUE, lw=2.5, label=r"$y = \log_a x$")
ax.plot(x, np.log(x) / L(4 * a), color=C_ORANGE, lw=2.5, label=r"$y = \log_{4a} x$")
ax.axhline(1, color=C_GRAY, lw=1, ls="--")
ax.axhline(-1, color=C_GRAY, lw=1, ls="--")
A, B, C, D = (a, 1), (4 * a, 1), (1 / a, -1), (1 / (4 * a), -1)
arrow(ax, (0, 1), B, color=C_GREEN, lw=2)
arrow(ax, (0, -1), C, color=C_PURPLE, lw=2)
pt(ax, 0, 1, C_GREEN)
pt(ax, 0, -1, C_PURPLE)
for P, name, c, dx, dy, ha in [(A, r"$\mathrm{A}(a,\ 1)$", C_BLUE, 0.06, 0.25, "left"),
                               (B, r"$\mathrm{B}(4a,\ 1)$", C_ORANGE, 0.08, -0.25, "left"),
                               (C, r"$\mathrm{C}\left(\tfrac{1}{a},\ -1\right)$", C_BLUE, 0.0, -0.3, "center"),
                               (D, r"$\mathrm{D}\left(\tfrac{1}{4a},\ -1\right)$", C_ORANGE, 0.1, -0.3, "left")]:
    pt(ax, *P, c)
    ax.text(P[0] + dx, P[1] + dy, name, color=c, fontsize=12, ha=ha, va="center")
ax.text(0.55, 1.75, r"중심 $(0,\ 1)$, 가로 $4$배", color=C_GREEN, fontsize=12)
ax.text(0.55, -2.2, r"중심 $(0,\ -1)$, 가로 $\tfrac14$배", color=C_PURPLE, fontsize=12)
ax.set_xlim(-0.1, 3.3)
ax.set_ylim(-2.6, 2.6)
ticks(ax, [0, 1, 2, 3], [-2, -1, 0, 1, 2])
axes0(ax)
ax.legend(loc="center right", fontsize=12, frameon=False)
save(fig, out(3))

# 그림 4: 2022 공통 13 — log_4 x 는 log_2 x 의 세로 1/2배, 두 직선의 y 절편
s_ = bisect(lambda s: (s / (s - 1)) * L(s) * s ** (1 / (s - 1)) - L(20), 1.01, 50)
a = s_ ** (1 / (s_ - 1))
b = s_ ** (s_ / (s_ - 1))
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$\log_4 x = \tfrac12 \log_2 x$ : 세로로 $\tfrac12$배")
x = np.linspace(0.2, 9, 600)
ax.plot(x, np.log2(x), color=C_BLUE, lw=2.5, label=r"$y = \log_2 x$")
ax.plot(x, np.log2(x) / 2, color=C_ORANGE, lw=2.5, label=r"$y = \log_4 x$")
xl = np.array([0, 9])
ax.plot(xl, xl * math.log2(a) / a, color=C_BLUE, lw=1.4, ls="--")
ax.plot(xl, xl * math.log2(a) / a / 2, color=C_ORANGE, lw=1.4, ls="--")
for u in (a, b):
    arrow(ax, (u, math.log2(u)), (u, math.log2(u) / 2))
    pt(ax, u, math.log2(u), C_BLUE)
    pt(ax, u, math.log2(u) / 2, C_ORANGE)
pt(ax, 0, 0, C_GREEN, ms=9)
ax.text(1.4, -0.45, r"두 점선이 모두 원점을 지남", color=C_GREEN, fontsize=12, va="top")
ax.set_xlim(-0.3, 9)
ax.set_ylim(-1.6, 3.6)
ax.set_xticks([0, a, 2, 4, b], [r"$0$", r"$a$", r"$2$", r"$4$", r"$b$"])
ticks(ax, None, [-1, 0, 1, 2, 3])
axes0(ax)
ax.legend(loc="upper left", fontsize=12, frameon=False)
save(fig, out(4))

# 그림 5: 2007 가·나 25 — k 3^x = 3^(x - c) 는 3^x 를 오른쪽으로 c 만큼
k = 4 / 7
c = -L(k) / L(3)
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$k \cdot 3^x$ 는 $3^x$ 를 오른쪽으로 $c$ 만큼 ($k = 3^{-c}$)")
x = np.linspace(-1.6, 1.6, 600)
ax.plot(x, 3.0 ** x, color=C_GRAY, lw=1.6, ls="--", label=r"$y = 3^x$")
ax.plot(x, 3.0 ** (-x), color=C_BLUE, lw=2.5, label=r"$y = 3^{-x}$")
ax.plot(x, k * 3.0 ** x, color=C_ORANGE, lw=2.5, label=r"$y = k \cdot 3^x$")
ax.plot(x, -4 * 3.0 ** x + 8, color=C_GREEN, lw=2.5, label=r"$y = -4 \cdot 3^x + 8$")
arrow(ax, (-1.0, 3 ** -1.0), (-1.0 + c, 3 ** -1.0))
arrow(ax, (0, 1), (c, 1))
xp, xq = c / 2, c
pt(ax, xp, 3 ** (-xp), C_PURPLE)
pt(ax, xq, 1, C_RED)
ax.plot([xp, xp], [0, 3 ** (-xp)], color=C_PURPLE, lw=1, ls=":")
ax.plot([xq, xq], [0, 1], color=C_RED, lw=1, ls=":")
ax.text(xp + 0.03, 0.3, r"$\mathrm{P}$", color=C_PURPLE, fontsize=14)
ax.text(xq + 0.07, 1.25, r"$\mathrm{Q}$", color=C_RED, fontsize=14)
ax.set_xlim(-1.6, 1.6)
ax.set_ylim(-0.3, 6.5)
ax.set_xticks([-1, 0, xp, xq, 1], [r"$-1$", r"$0$", r"$\frac{c}{2}$", r"$c$", r"$1$"])
ticks(ax, None, [0, 1, 2, 4, 6])
axes0(ax)
ax.legend(loc="upper left", bbox_to_anchor=(0.09, 1.0), fontsize=12, frameon=False)
save(fig, out(5))

# 그림 6: 2012 가·나 30 — a = 3 일 때 3^(x+1) = 3 * 3^x 와 b^x
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$3^{x+1}$ 과 $b^x$ : $x = 1$ 에서 $9$ 와 $b$ 의 비교")
x = np.linspace(0, 3, 600)
ax.plot(x, 3.0 ** x, color=C_GRAY, lw=1.6, ls="--", label=r"$y = 3^x$")
ax.plot(x, 3.0 ** (x + 1), color=C_BLUE, lw=2.5, label=r"$y = 3^{x+1} = 3 \times 3^x$")
ax.plot(x, 5.0 ** x, color=C_ORANGE, lw=2.5, label=r"$y = 5^x$")
ax.plot(x, 10.0 ** x, color=C_GREEN, lw=2.5, label=r"$y = 10^x$")
for u in (1.5, 2.9):
    arrow(ax, (u, 3 ** u), (u, 3 ** (u + 1)))
tc = L(3) / (L(5) - L(3))
pt(ax, tc, 5 ** tc, C_RED)
ax.text(tc + 0.06, 5 ** tc - 3, r"만나는 점 ($t \approx 2.15$)", color=C_RED, fontsize=12, va="top")
ax.axvline(1, color=C_GRAY, lw=1, ls=":")
for yv, cc in ((9, C_BLUE), (5, C_ORANGE), (10, C_GREEN)):
    pt(ax, 1, yv, cc, ms=7)
ax.set_xlim(0, 3)
ax.set_ylim(0, 90)
ticks(ax, [0, 1, 2, 3], [0, 10, 20, 40, 60, 80])
axes0(ax)
ax.legend(loc="upper left", fontsize=12, frameon=False)
save(fig, out(6))

# 그림 7: 2025 공통 20 — x < k 쪽은 역함수 그래프를 세로로 3배
kk = bisect(lambda t: 0.2 ** (t - 3) - t, 1, 3)
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$x < k$ 쪽은 역함수를 세로로 $3$배")
xr = np.linspace(kk, 7, 300)
ax.plot(xr, 0.2 ** (xr - 3), color=C_BLUE, lw=2.5, label=r"$y = \left(\tfrac15\right)^{x-3}$ ($x > k$)")
xi = np.linspace(0.02, 7, 600)
ax.plot(xi, 3 - np.log(xi) / L(5), color=C_GRAY, lw=1.6, ls="--", label=r"역함수 $y = 3 - \log_5 x$")
xl = np.linspace(0.02, kk, 300)
ax.plot(xl, 3 * (3 - np.log(xl) / L(5)), color=C_ORANGE, lw=2.5, label=r"$y = 3(3 - \log_5 x)$ ($0 < x < k$)")
ax.plot([0, 7], [0, 7], color=C_GREEN, lw=1.6, label=r"$y = x$")
for u in (0.3, 1.0, 1.8):
    arrow(ax, (u, 3 - L(u) / L(5)), (u, 3 * (3 - L(u) / L(5))))
xs_ = 4.0
ys_ = 0.2 ** (xs_ - 3)
pt(ax, xs_, ys_, C_BLUE)
pt(ax, ys_, 3 * xs_, C_ORANGE)
ax.text(xs_ + 0.1, ys_ + 0.4, r"$\left(4,\ \tfrac15\right)$", color=C_BLUE, fontsize=12)
ax.text(ys_ + 0.12, 3 * xs_ + 0.1, r"$\left(\tfrac15,\ 12\right)$", color=C_ORANGE, fontsize=12)
pt(ax, kk, kk, C_BLACK, ms=7)
ax.text(kk + 0.15, kk + 0.5, r"$(k,\ k)$", color=C_BLACK, fontsize=12)
ax.set_xlim(0, 7)
ax.set_ylim(0, 15)
ticks(ax, [0, 1, 2, 3, 4, 5, 6, 7], [0, 3, 6, 9, 12, 15])
axes0(ax)
ax.legend(loc="upper right", fontsize=11.5, frameon=False)
save(fig, out(7))

# 그림 8: 2026 공통 22 — A 의 곡선은 B 의 곡선을 y = x 에 대칭한 뒤 원점 중심 1/2배
fig, ax = plt.subplots(figsize=(9.3, 6.2))
title(ax, r"대칭한 뒤 원점을 중심으로 $\tfrac12$배")
x = np.linspace(-0.6, 4.6, 600)
ax.plot(x, 4.0 ** (x - 1) - 0.5, color=C_BLUE, lw=2.5, label=r"$y = 4^{x-1} - \tfrac12$ (점 $\mathrm{B}$)")
ax.plot(4.0 ** (x - 1) - 0.5, x, color=C_GRAY, lw=1.6, ls="--", label=r"$y = x$ 에 대칭한 곡선")
ax.plot((4.0 ** (x - 1) - 0.5) / 2, x / 2, color=C_ORANGE, lw=2.5, label=r"$y = \log_{16}(8x + 2)$ (점 $\mathrm{A}$)")
ax.plot([0, 36], [0, 36], color=C_GREEN, lw=1.4, label=r"$y = x$")
Bp = (3.5, 31.5)
Ap = (1.75, 15.75)
A = (15.75, 1.75)
ax.plot([0, 4.6], [0, 4.6 * 9], color=C_PURPLE, lw=1.3, ls="-.")
arrow(ax, Bp, Ap, color=C_PURPLE, lw=1.8)
arrow(ax, A, Ap, color=C_GRAY, lw=1.2, ls=":")
pt(ax, *Bp, C_BLUE)
pt(ax, *Ap, C_PURPLE)
pt(ax, *A, C_ORANGE)
M = (77 / 8, 133 / 8)
pt(ax, *M, C_RED, ms=6)
ax.plot([A[0], Bp[0]], [A[1], Bp[1]], color=C_RED, lw=1, ls=":")
ax.text(Bp[0] + 0.5, Bp[1], r"$\mathrm{B}(2b,\ 2a)$", color=C_BLUE, fontsize=12, va="center")
ax.text(Ap[0] - 0.4, Ap[1] + 0.6, r"$\mathrm{A'}(b,\ a)$", color=C_PURPLE, fontsize=12, ha="right")
ax.text(A[0], A[1] + 2.6, r"$\mathrm{A}(a,\ b)$", color=C_ORANGE, fontsize=12, ha="center")
ax.text(M[0] + 0.5, M[1] + 0.2, r"중점 $\left(\tfrac{77}{8},\ \tfrac{133}{8}\right)$", color=C_RED, fontsize=12)
ax.text(0.4, 34.5, r"직선 $\mathrm{OB}$", color=C_PURPLE, fontsize=12)
ax.set_xlim(-0.5, 20)
ax.set_ylim(-0.5, 36)
ticks(ax, [0, 5, 10, 15, 20], [0, 5, 10, 15, 20, 25, 30, 35])
axes0(ax)
ax.legend(loc="upper right", fontsize=11.5, frameon=False)
save(fig, out(8))

# 그림 9: 2022 미적분 30 — (x, y) -> (2y, 2x) 를 되풀이
# 예: [1, 2] 에서 f = 1 + AL u + BE u^2 + GA u^3 (u = x - 1).
# f(2) = 2, 넓이 5/4, f'(2) = 1/f'(1) 이 되게 골라서 x = 2, 4 의 이음매에서도 미분가능하고 증가함
AL = (-3 + math.sqrt(13)) / 2
BE, GA = -3 * AL, 1 + 2 * AL


def f9(x):
    u = x - 1
    return 1 + AL * u + BE * u ** 2 + GA * u ** 3


fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$(x,\ y) \to (2y,\ 2x)$ 를 되풀이하면")
x0 = np.linspace(1, 2, 300)
y0 = f9(x0)
x1_, y1_ = 2 * y0, 2 * x0
x2_, y2_ = 2 * y1_, 2 * x1_
ax.fill_between(x0, 0, y0, color=C_BLUE, alpha=0.15, lw=0)
ax.fill_between(x1_, 0, y1_, color=C_ORANGE, alpha=0.15, lw=0)
ax.fill_between(x2_, 0, y2_, color=C_GREEN, alpha=0.15, lw=0)
ax.plot(x0, y0, color=C_BLUE, lw=2.8, label=r"$1 \le x \le 2$ (넓이 $\tfrac54$)")
ax.plot(x1_, y1_, color=C_ORANGE, lw=2.8, label=r"$2 \le x \le 4$ (넓이 $7$)")
ax.plot(x2_, y2_, color=C_GREEN, lw=2.8, label=r"$4 \le x \le 8$ (넓이 $20$)")
ax.plot([0, 8.5], [0, 8.5], color=C_GRAY, lw=1.2, ls="--")
ax.text(5.0, 5.6, r"$y = x$", color=C_GRAY, fontsize=12, ha="right")
for u in (1.6,):
    P0 = (u, f9(u))
    P1 = (2 * P0[1], 2 * P0[0])
    P2 = (2 * P1[1], 2 * P1[0])
    arrow(ax, P0, P1, color=C_PURPLE)
    arrow(ax, P1, P2, color=C_PURPLE)
    pt(ax, *P0, C_BLUE, ms=7)
    pt(ax, *P1, C_ORANGE, ms=7)
    pt(ax, *P2, C_GREEN, ms=7)
for v in (1, 2, 4, 8):
    pt(ax, v, v, C_BLACK, ms=5)
ax.set_xlim(0, 8.5)
ax.set_ylim(0, 8.5)
ax.set_aspect("equal")
ticks(ax, [0, 1, 2, 4, 8], [0, 1, 2, 4, 8])
axes0(ax)
ax.legend(loc="upper left", fontsize=11.5, frameon=False)
save(fig, out(9))
