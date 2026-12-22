"""230 디리클레 적분 — 그림 1~6 (matplotlib, mplstyle)
사용: python 230_dirichlet.py <출력 폴더>
"""
import sys, os, math
from mplstyle import *
import numpy as np
from mpmath import si as mp_si

outdir = sys.argv[1]
FIGSIZE = (9.3, 5.4)
PI = math.pi


def out(n):
    return os.path.join(outdir, f"fig-{n:03d}.png")


def clean(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def sinc(x):
    """sin x / x, x = 0 에서는 1."""
    x = np.asarray(x, dtype=float)
    return np.sinc(x / PI)


def Si(L):
    return np.array([float(mp_si(v)) for v in np.atleast_1d(L)])


# 그림 1: sin x / x 와 양·음 봉우리
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$y = \frac{\sin x}{x}$ 의 봉우리")
x = np.linspace(-6 * PI, 6 * PI, 4000)
y = sinc(x)
ax.fill_between(x, 0, y, where=y >= 0, color=C_BLUE, alpha=0.3, lw=0, interpolate=True, label=r"$x$ 축 위 (더함)")
ax.fill_between(x, 0, y, where=y <= 0, color=C_ORANGE, alpha=0.35, lw=0, interpolate=True, label=r"$x$ 축 아래 (뺌)")
ax.plot(x, y, color=C_BLACK, lw=2)
ax.axhline(0, color=C_BLACK, lw=0.8)
ks = [k for k in range(-6, 7) if k != 0]
ax.plot([k * PI for k in ks], [0] * len(ks), "o", color=C_RED, ms=5, zorder=3)
ax.set_xlim(-6 * PI, 6 * PI)
ax.set_ylim(-0.35, 1.25)
xt = [-6, -4, -2, -1, 0, 1, 2, 4, 6]
lab = {0: r"$0$", 1: r"$\pi$", -1: r"$-\pi$"}
ax.set_xticks([k * PI for k in xt], [lab.get(k, rf"${k}\pi$") for k in xt])
ax.set_yticks([-0.2, 0, 0.5, 1], [r"$-0.2$", r"$0$", r"$0.5$", r"$1$"])
ax.grid(True, color=C_GRID, lw=0.8)
ax.set_axisbelow(True)
ax.legend(loc="upper right", fontsize=12, frameon=False)
clean(ax)
save(fig, out(1))

# 그림 2: 부분 적분값 Si(L) 이 π/2 주변에서 진동하며 다가감
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$\int_0^L \frac{\sin x}{x}\,dx$ 의 값")
L = np.linspace(0, 12 * PI, 1500)
S = Si(L)
ax.axhline(PI / 2, color=C_RED, lw=1.5, ls="--", label=r"$\frac{\pi}{2} \approx 1.5708$")
ax.plot(L, S, color=C_BLUE, lw=2.5, label=r"$\int_0^L \frac{\sin x}{x}\,dx$")
for k in range(1, 13):
    v = float(mp_si(k * PI))
    ax.plot(k * PI, v, "o", color=C_GREEN, ms=6, zorder=3)
ax.annotate(r"$L = \pi$ 에서 최대 $1.8519$", xy=(PI, float(mp_si(PI))), xytext=(PI + 2.2, 1.98),
            fontsize=12, color=C_GREEN, arrowprops=dict(arrowstyle="->", color=C_GREEN, lw=1))
ax.set_xlim(0, 12 * PI)
ax.set_ylim(0, 2.15)
xt = [0, 1, 2, 4, 6, 8, 10, 12]
lab = {0: r"$0$", 1: r"$\pi$"}
ax.set_xticks([k * PI for k in xt], [lab.get(k, rf"${k}\pi$") for k in xt])
ax.set_yticks([0, 0.5, 1, 1.5, 2], [r"$0$", r"$0.5$", r"$1$", r"$1.5$", r"$2$"])
ax.set_xlabel(r"$L$", fontsize=13)
ax.grid(True, color=C_GRID, lw=0.8)
ax.set_axisbelow(True)
ax.legend(loc="lower right", fontsize=12, frameon=False)
clean(ax)
save(fig, out(2))

# 그림 3: 봉우리 넓이(왼쪽)와 절댓값 넓이의 발산(오른쪽)
fig, (a1, a2) = plt.subplots(1, 2, figsize=FIGSIZE, gridspec_kw=dict(width_ratios=[1, 1.25]))
title(a1, r"봉우리 하나의 넓이")
K = np.arange(1, 13)
edges = Si(K * PI)
area = np.abs(np.diff(np.concatenate([[0.0], edges])))
cols = [C_BLUE if k % 2 == 1 else C_ORANGE for k in K]
a1.bar(K, area, color=cols, width=0.7)
kk = np.linspace(1, 12.4, 200)
a1.plot(kk, 2 / (kk * PI), color=C_GRAY, lw=1.8, ls="--", label=r"$\frac{2}{k\pi}$")
a1.set_xticks([1, 2, 3, 4, 6, 8, 10, 12], [rf"${v}$" for v in [1, 2, 3, 4, 6, 8, 10, 12]])
a1.set_yticks([0, 0.5, 1, 1.5], [r"$0$", r"$0.5$", r"$1$", r"$1.5$"])
a1.set_ylim(0, 2.0)
a1.set_xlabel(r"$k$ 번째 봉우리", fontsize=13)
a1.grid(True, axis="y", color=C_GRID, lw=0.8)
a1.set_axisbelow(True)
a1.legend(loc="upper right", fontsize=13, frameon=False)
clean(a1)

title(a2, r"부호대로 더하기와 절댓값으로 더하기")
Lmax = 100 * PI
xs = np.linspace(1e-9, Lmax, 200001)
f = sinc(xs)
dx = xs[1] - xs[0]
absc = np.concatenate([[0.0], np.cumsum((np.abs(f[1:]) + np.abs(f[:-1])) / 2 * dx)])
sgn = np.concatenate([[0.0], np.cumsum((f[1:] + f[:-1]) / 2 * dx)])
a2.plot(xs, absc, color=C_GREEN, lw=2.5, label=r"$\int_0^L \left|\frac{\sin x}{x}\right| dx$")
a2.plot(xs, sgn, color=C_BLUE, lw=2.0, label=r"$\int_0^L \frac{\sin x}{x}\,dx$")
a2.axhline(PI / 2, color=C_RED, lw=1.3, ls="--", label=r"$\frac{\pi}{2}$")
a2.set_xlim(0, Lmax)
a2.set_ylim(0, 5.6)
xt = [0, 25, 50, 75, 100]
a2.set_xticks([k * PI for k in xt], [r"$0$"] + [rf"${k}\pi$" for k in xt[1:]])
a2.set_yticks([0, 1, 2, 3, 4, 5], [rf"${v}$" for v in range(6)])
a2.set_xlabel(r"$L$", fontsize=13)
a2.grid(True, color=C_GRID, lw=0.8)
a2.set_axisbelow(True)
a2.legend(loc="lower right", fontsize=12, frameon=False, ncol=3, columnspacing=1.0)
clean(a2)
fig.tight_layout()
save(fig, out(3))

# 그림 4: 파인만 트릭 — 감쇠한 곡선(왼쪽)과 I(t)(오른쪽)
fig, (a1, a2) = plt.subplots(1, 2, figsize=FIGSIZE)
title(a1, r"$e^{-tx}$ 를 곱해 누르기")
x = np.linspace(0, 6 * PI, 1500)
a1.plot(x, sinc(x), color=C_GRAY, lw=1.8, label=r"$t = 0$")
a1.plot(x, np.exp(-0.3 * x) * sinc(x), color=C_BLUE, lw=2.2, label=r"$t = 0.3$")
a1.plot(x, np.exp(-1.0 * x) * sinc(x), color=C_ORANGE, lw=2.2, label=r"$t = 1$")
a1.axhline(0, color=C_BLACK, lw=0.8)
a1.set_xlim(0, 6 * PI)
a1.set_ylim(-0.3, 1.1)
xt = [0, 1, 2, 3, 4, 5, 6]
lab = {0: r"$0$", 1: r"$\pi$"}
a1.set_xticks([k * PI for k in xt], [lab.get(k, rf"${k}\pi$") for k in xt])
a1.set_yticks([0, 0.5, 1], [r"$0$", r"$0.5$", r"$1$"])
a1.set_xlabel(r"$x$", fontsize=13)
a1.grid(True, color=C_GRID, lw=0.8)
a1.set_axisbelow(True)
a1.legend(loc="upper right", fontsize=12, frameon=False)
clean(a1)

title(a2, r"$I(t) = \frac{\pi}{2} - \arctan t$")
t = np.linspace(0, 6, 600)
a2.plot(t, PI / 2 - np.arctan(t), color=C_PURPLE, lw=2.6)
a2.axhline(PI / 2, color=C_RED, lw=1.2, ls="--")
a2.plot(0, PI / 2, "o", color=C_RED, ms=9, zorder=4, clip_on=False)
a2.text(0.25, PI / 2 + 0.07, r"$I(0) = \frac{\pi}{2}$", color=C_RED, fontsize=14, va="bottom")
for tv, col in [(0.3, C_BLUE), (1.0, C_ORANGE)]:
    v = PI / 2 - math.atan(tv)
    a2.plot(tv, v, "o", color=col, ms=8, zorder=4)
a2.text(1.15, PI / 4 + 0.05, r"$I(1) = \frac{\pi}{4}$", color=C_ORANGE, fontsize=13, va="bottom")
a2.set_xlim(0, 6)
a2.set_ylim(0, 1.9)
a2.set_xticks(range(0, 7), [rf"${v}$" for v in range(7)])
a2.set_yticks([0, PI / 4, PI / 2], [r"$0$", r"$\frac{\pi}{4}$", r"$\frac{\pi}{2}$"])
a2.set_xlabel(r"$t$", fontsize=13)
a2.grid(True, color=C_GRID, lw=0.8)
a2.set_axisbelow(True)
clean(a2)
fig.tight_layout()
save(fig, out(4))

# 그림 5: 이중적분 — y 를 고정하고 x 로 먼저 적분
fig, (a1, a2) = plt.subplots(1, 2, figsize=FIGSIZE)
title(a1, r"$y$ 를 고정한 곡선 $e^{-xy}\sin x$")
x = np.linspace(0, 3 * PI, 1200)
YS = [(0.3, C_BLUE), (1.0, C_ORANGE), (2.0, C_GREEN)]
for yv, col in YS:
    a1.plot(x, np.exp(-yv * x) * np.sin(x), color=col, lw=2.2,
            label=rf"$y = {yv:g}$ : 넓이 ${1 / (1 + yv * yv):.3g}$")
a1.axhline(0, color=C_BLACK, lw=0.8)
a1.set_xlim(0, 3 * PI)
a1.set_ylim(-0.45, 1.05)
xt = [0, 1, 2, 3]
lab = {0: r"$0$", 1: r"$\pi$"}
a1.set_xticks([k * PI for k in xt], [lab.get(k, rf"${k}\pi$") for k in xt])
a1.set_yticks([0, 0.5, 1], [r"$0$", r"$0.5$", r"$1$"])
a1.set_xlabel(r"$x$", fontsize=13)
a1.grid(True, color=C_GRID, lw=0.8)
a1.set_axisbelow(True)
a1.legend(loc="upper right", fontsize=11, frameon=False)
clean(a1)

title(a2, r"넓이를 $y$ 로 다시 모으면")
yy = np.linspace(0, 6, 600)
a2.fill_between(yy, 0, 1 / (1 + yy ** 2), color=C_PURPLE, alpha=0.18, lw=0)
a2.plot(yy, 1 / (1 + yy ** 2), color=C_PURPLE, lw=2.5, label=r"$\frac{1}{1+y^2}$")
for yv, col in YS:
    a2.plot(yv, 1 / (1 + yv * yv), "o", color=col, ms=9, zorder=4)
a2.text(2.6, 0.42, r"보라 넓이 $= \frac{\pi}{2}$", color=C_PURPLE, fontsize=14)
a2.set_xlim(0, 6)
a2.set_ylim(0, 1.1)
a2.set_xticks(range(0, 7), [rf"${v}$" for v in range(7)])
a2.set_yticks([0, 0.5, 1], [r"$0$", r"$0.5$", r"$1$"])
a2.set_xlabel(r"$y$", fontsize=13)
a2.grid(True, color=C_GRID, lw=0.8)
a2.set_axisbelow(True)
a2.legend(loc="upper right", fontsize=14, frameon=False)
clean(a2)
fig.tight_layout()
save(fig, out(5))

# 그림 6: 디리클레 핵과 sin((n+1/2)x)/x 비교 (n = 10)
N = 10
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"디리클레 핵 ($n = 10$)")
x = np.linspace(1e-6, PI, 3000)
D = np.sin((N + 0.5) * x) / (2 * np.sin(x / 2))
E = np.sin((N + 0.5) * x) / x
ax.fill_between(x, 0, D, color=C_BLUE, alpha=0.15, lw=0)
ax.plot(x, D, color=C_BLUE, lw=2.4, label=r"$\frac{1}{2} + \cos x + \cdots + \cos 10x = \frac{\sin\frac{21}{2}x}{2\sin\frac{x}{2}}$")
ax.plot(x, E, color=C_ORANGE, lw=1.8, ls="--", label=r"$\frac{\sin\frac{21}{2}x}{x}$")
ax.axhline(0, color=C_BLACK, lw=0.8)
ax.set_xlim(0, PI)
ax.set_ylim(-3.2, 13.5)
ax.set_xticks([0, PI / 4, PI / 2, 3 * PI / 4, PI], [r"$0$", r"$\frac{\pi}{4}$", r"$\frac{\pi}{2}$", r"$\frac{3\pi}{4}$", r"$\pi$"])
ax.set_yticks([0, 5, 10], [r"$0$", r"$5$", r"$10$"])
ax.set_xlabel(r"$x$", fontsize=13)
ax.grid(True, color=C_GRID, lw=0.8)
ax.set_axisbelow(True)
ax.legend(loc="upper right", fontsize=13, frameon=False)
clean(ax)
save(fig, out(6))
