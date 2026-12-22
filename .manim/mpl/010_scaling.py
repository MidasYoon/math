"""010 함수의 확대·축소 — 원리 — 그림 1~6 (matplotlib, mplstyle)
사용: python 010_scaling.py <출력 폴더>
"""
import sys, os, math
from mplstyle import *
import numpy as np

outdir = sys.argv[1]
FIGSIZE = (9.3, 5.4)


def out(n):
    return os.path.join(outdir, f"fig-{n:03d}.png")


def clean(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def arrow(ax, p, q, color=C_GRAY, lw=1.6):
    ax.annotate("", xy=q, xytext=p,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=16,
                                shrinkA=4, shrinkB=4), zorder=5)


def ticks(ax, xs=None, ys=None):
    if xs is not None:
        ax.set_xticks(xs, [rf"${v:g}$" for v in xs])
    if ys is not None:
        ax.set_yticks(ys, [rf"${v:g}$" for v in ys])


# 그림 1: 평행이동 y = x^2 -> y = (x-2)^2
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$x$ 대신 $x - 2$ 를 넣으면")
x = np.linspace(-3, 5, 600)
ax.plot(x, x ** 2, color=C_BLUE, lw=2.5, label=r"$y = x^2$")
ax.plot(x, (x - 2) ** 2, color=C_ORANGE, lw=2.5, label=r"$y = (x - 2)^2$")
for u in (-1, 0, 1.5):
    arrow(ax, (u, u ** 2), (u + 2, u ** 2))
    ax.plot(u, u ** 2, "o", color=C_BLUE, ms=7, zorder=6)
    ax.plot(u + 2, u ** 2, "o", color=C_ORANGE, ms=7, zorder=6)
ax.text(3.68, 2.25, r"$(X,\ Y)$", color=C_ORANGE, fontsize=13, va="center")
ax.text(1.62, 1.95, r"$(X - 2,\ Y)$", color=C_BLUE, fontsize=13, va="top", ha="left")
ax.axhline(0, color=C_BLACK, lw=0.8)
ax.axvline(0, color=C_BLACK, lw=0.8)
ax.set_xlim(-3, 5)
ax.set_ylim(-0.4, 5.2)
ticks(ax, range(-3, 6), [0, 1, 2, 3, 4, 5])
ax.grid(True, color=C_GRID, lw=0.8)
ax.legend(loc="upper center", ncol=2, fontsize=13, frameon=False)
clean(ax)
save(fig, out(1))


# 그림 2: 가로 확대·축소(왼쪽)와 세로 확대·축소(오른쪽), f(x) = 4 - x^2
def f(x):
    return 4 - x ** 2


fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 5.4))
x = np.linspace(-4.5, 4.5, 800)
title(a1, r"$x$ 대신 $2x$, $\frac{x}{2}$")
a1.plot(x, f(x), color=C_BLUE, lw=2.5, label=r"$y = f(x)$")
a1.plot(x, f(2 * x), color=C_ORANGE, lw=2.5, label=r"$y = f(2x)$")
a1.plot(x, f(x / 2), color=C_GREEN, lw=2.5, label=r"$y = f\!\left(\frac{x}{2}\right)$")
arrow(a1, (1, 3), (0.5, 3))
arrow(a1, (1, 3), (2, 3))
for px, c in ((1, C_BLUE), (0.5, C_ORANGE), (2, C_GREEN)):
    a1.plot(px, 3, "o", color=c, ms=7, zorder=6)
a1.axhline(0, color=C_BLACK, lw=0.8)
a1.axvline(0, color=C_BLACK, lw=0.8)
a1.set_xlim(-4.5, 4.5)
a1.set_ylim(-1, 5.6)
ticks(a1, [-4, -2, -1, 0, 1, 2, 4], [0, 3, 4])
a1.grid(True, color=C_GRID, lw=0.8)
a1.legend(loc="upper center", ncol=3, fontsize=11, frameon=False, columnspacing=1.0, handlelength=1.5)
clean(a1)

title(a2, r"$y$ 대신 $2y$, $\frac{y}{2}$")
x = np.linspace(-2.6, 2.6, 600)
a2.plot(x, f(x), color=C_BLUE, lw=2.5, label=r"$y = f(x)$")
a2.plot(x, f(x) / 2, color=C_ORANGE, lw=2.5, label=r"$2y = f(x)$")
a2.plot(x, 2 * f(x), color=C_GREEN, lw=2.5, label=r"$\frac{y}{2} = f(x)$")
arrow(a2, (1, 3), (1, 1.5))
arrow(a2, (1, 3), (1, 6))
for py, c in ((3, C_BLUE), (1.5, C_ORANGE), (6, C_GREEN)):
    a2.plot(1, py, "o", color=c, ms=7, zorder=6)
a2.axhline(0, color=C_BLACK, lw=0.8)
a2.axvline(0, color=C_BLACK, lw=0.8)
a2.set_xlim(-2.6, 2.6)
a2.set_ylim(-1, 10.5)
ticks(a2, [-2, -1, 0, 1, 2], [0, 1.5, 3, 6, 8])
a2.grid(True, color=C_GRID, lw=0.8)
a2.legend(loc="upper center", ncol=3, fontsize=11, frameon=False, columnspacing=1.0, handlelength=1.5)
clean(a2)
fig.tight_layout(w_pad=2.5)
save(fig, out(2))

# 그림 3: 원 -> 타원 (a = 2, b = 1.5), 격자 한 칸이 가로 a배·세로 b배
A, B = 2.0, 1.5
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 4.9), gridspec_kw=dict(width_ratios=[1, 1.6]))
th = np.linspace(0, 2 * np.pi, 400)
for ax, sx, sy, color, name in [(a1, 1, 1, C_BLUE, r"원 $x^2 + y^2 = 1$"),
                                 (a2, A, B, C_ORANGE, r"타원 $\frac{x^2}{4} + \frac{y^2}{2.25} = 1$")]:
    title(ax, name)
    g = 0.25
    for k in np.arange(-1, 1 + 1e-9, g):
        ax.plot([k * sx, k * sx], [-sy, sy], color=C_GRID, lw=0.9, zorder=0)
        ax.plot([-sx, sx], [k * sy, k * sy], color=C_GRID, lw=0.9, zorder=0)
    ax.fill_between(sx * np.cos(th), 0, sy * np.sin(th), color=color, alpha=0.10, lw=0)
    ax.plot(sx * np.cos(th), sy * np.sin(th), color=color, lw=2.5)
    cx, cy = 0.25, 0.25
    ax.add_patch(plt.Rectangle((cx * sx, cy * sy), g * sx, g * sy, color=C_GREEN, alpha=0.75, lw=0, zorder=3))
    ax.plot([-sx - 0.25, sx + 0.25], [0, 0], color=C_BLACK, lw=0.8)
    ax.plot([0, 0], [-sy - 0.1, sy + 0.2], color=C_BLACK, lw=0.8)
    ax.set_aspect("equal")
    ax.set_xlim(-sx - 0.35, sx + 0.35)
    ax.set_ylim(-sy - 0.3, sy + 0.3)
    for s in ax.spines.values():
        s.set_visible(False)
ticks(a1, [-1, 0, 1], [-1, 0, 1])
ticks(a2, [-2, -1, 0, 1, 2], [-1.5, 0, 1.5])
a1.text(0, -1.22, r"넓이 $\pi$", color=C_BLUE, fontsize=13, ha="center", va="top")
a2.text(0, -1.72, r"넓이 $2 \times 1.5 \times \pi = 3\pi$", color=C_ORANGE, fontsize=13, ha="center", va="top")
a1.set_ylim(-1.55, 1.3)
a2.set_ylim(-2.05, 1.8)
fig.tight_layout(w_pad=3)
save(fig, out(3))

# 그림 4: sin x 와 sin 2x 의 주기
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$\sin x$ 와 $\sin 2x$ 의 한 주기")
x = np.linspace(-0.3, 4.3 * np.pi, 1000)
ax.plot(x, np.sin(x), color=C_BLUE, lw=2.5, label=r"$y = \sin x$")
ax.plot(x, np.sin(2 * x), color=C_ORANGE, lw=2.5, label=r"$y = \sin 2x$")
for y0, L, color, lab in [(-1.32, 2 * np.pi, C_BLUE, r"주기 $2\pi$"), (1.32, np.pi, C_ORANGE, r"주기 $\pi$")]:
    ax.annotate("", xy=(L, y0), xytext=(0, y0),
                arrowprops=dict(arrowstyle="<|-|>", color=color, lw=1.6, mutation_scale=14, shrinkA=0, shrinkB=0))
    ax.plot([L, L], [0, y0], color=color, lw=1, ls=":")
    ax.text(L / 2, y0 + (0.1 if y0 > 0 else -0.1), lab, color=color, fontsize=13, ha="center",
            va="bottom" if y0 > 0 else "top")
ax.axhline(0, color=C_BLACK, lw=0.8)
ax.set_xlim(-0.3, 4.3 * np.pi)
ax.set_ylim(-1.85, 2.2)
xt = [0, np.pi, 2 * np.pi, 3 * np.pi, 4 * np.pi]
ax.set_xticks(xt, [r"$0$", r"$\pi$", r"$2\pi$", r"$3\pi$", r"$4\pi$"])
ticks(ax, None, [-1, 0, 1])
ax.grid(True, color=C_GRID, lw=0.8)
ax.legend(loc="upper right", ncol=2, fontsize=13, frameon=False)
clean(ax)
save(fig, out(4))


# 그림 5: sin x / x 와 sin(pi x)/(pi x)
def sinc(x):
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(x == 0, 1.0, np.sin(x) / np.where(x == 0, 1, x))


fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$\frac{\sin x}{x}$ 를 가로로 $\frac{1}{\pi}$ 배")
x = np.linspace(-10.5, 10.5, 3001)
ax.fill_between(x, 0, sinc(np.pi * x), color=C_ORANGE, alpha=0.18, lw=0)
ax.plot(x, sinc(x), color=C_BLUE, lw=2.5, label=r"$y = \frac{\sin x}{x}$ (넓이 $\pi$)")
ax.plot(x, sinc(np.pi * x), color=C_ORANGE, lw=2.5, label=r"$y = \frac{\sin \pi x}{\pi x}$ (넓이 $1$)")
for n in (1, 2, 3):
    for s in (-1, 1):
        ax.plot(s * n * np.pi, 0, "o", color=C_BLUE, ms=6, zorder=6)
        if n < 3:
            ax.plot(s * n, 0, "o", color=C_ORANGE, ms=6, zorder=6)
arrow(ax, (np.pi, -0.33), (1, -0.33))
arrow(ax, (-np.pi, -0.33), (-1, -0.33))
ax.plot([np.pi, np.pi], [0, -0.33], color=C_GRAY, lw=1, ls=":")
ax.plot([-np.pi, -np.pi], [0, -0.33], color=C_GRAY, lw=1, ls=":")
ax.plot([1, 1], [0, -0.33], color=C_GRAY, lw=1, ls=":")
ax.plot([-1, -1], [0, -0.33], color=C_GRAY, lw=1, ls=":")
ax.axhline(0, color=C_BLACK, lw=0.8)
ax.set_xlim(-10.5, 10.5)
ax.set_ylim(-0.48, 1.42)
xt = [-3 * np.pi, -2 * np.pi, -np.pi, -1, 0, 1, np.pi, 2 * np.pi, 3 * np.pi]
ax.set_xticks(xt, [r"$-3\pi$", r"$-2\pi$", r"$-\pi$", r"$-1$", r"$0$", r"$1$", r"$\pi$", r"$2\pi$", r"$3\pi$"])
ticks(ax, None, [0, 0.5, 1])
ax.grid(True, color=C_GRID, lw=0.8)
ax.legend(loc="upper center", ncol=2, fontsize=13, frameon=False)
clean(ax)
save(fig, out(5))

# 그림 6: 로그(가로 확대 = 세로 이동), 지수(가로 이동 = 세로 확대)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 5.4))
title(a1, r"$\log_2 4x = 2 + \log_2 x$")
x = np.linspace(0.02, 8.5, 800)
a1.plot(x, np.log2(x), color=C_BLUE, lw=2.5, label=r"$y = \log_2 x$")
a1.plot(x, np.log2(4 * x), color=C_ORANGE, lw=2.5, label=r"$y = \log_2 4x$")
arrow(a1, (4, 2), (1, 2))
arrow(a1, (1, 0), (1, 2))
a1.plot(4, 2, "o", color=C_BLUE, ms=7, zorder=6)
a1.plot(1, 0, "o", color=C_BLUE, ms=7, zorder=6)
a1.plot(1, 2, "o", color=C_ORANGE, ms=7, zorder=6)
a1.text(2.5, 2.15, r"가로 $\frac{1}{4}$ 배", color=C_GRAY, fontsize=12, ha="center", va="bottom")
a1.text(1.15, 1.55, r"위로 $2$", color=C_GRAY, fontsize=12, ha="left", va="center")
a1.axhline(0, color=C_BLACK, lw=0.8)
a1.axvline(0, color=C_BLACK, lw=0.8)
a1.set_xlim(-0.5, 8.5)
a1.set_ylim(-3, 6.4)
ticks(a1, [0, 1, 2, 4, 8], [-2, 0, 2, 4])
a1.grid(True, color=C_GRID, lw=0.8)
a1.legend(loc="upper left", fontsize=12, frameon=False)
clean(a1)

title(a2, r"$2^{x+2} = 4 \times 2^x$")
x = np.linspace(-4.5, 3.2, 800)
a2.plot(x, 2.0 ** x, color=C_BLUE, lw=2.5, label=r"$y = 2^x$")
a2.plot(x, 2.0 ** (x + 2), color=C_ORANGE, lw=2.5, label=r"$y = 2^{x+2}$")
arrow(a2, (2, 4), (0, 4))
arrow(a2, (0, 1), (0, 4))
a2.plot(2, 4, "o", color=C_BLUE, ms=7, zorder=6)
a2.plot(0, 1, "o", color=C_BLUE, ms=7, zorder=6)
a2.plot(0, 4, "o", color=C_ORANGE, ms=7, zorder=6)
a2.text(1, 4.25, r"왼쪽으로 $2$", color=C_GRAY, fontsize=12, ha="center", va="bottom")
a2.text(0.12, 3.3, r"세로 $4$ 배", color=C_GRAY, fontsize=12, ha="left", va="center")
a2.axhline(0, color=C_BLACK, lw=0.8)
a2.axvline(0, color=C_BLACK, lw=0.8)
a2.set_xlim(-4.5, 3.2)
a2.set_ylim(-0.6, 9.6)
ticks(a2, [-4, -2, 0, 2], [0, 1, 4, 8])
a2.grid(True, color=C_GRID, lw=0.8)
a2.legend(loc="upper left", fontsize=12, frameon=False)
clean(a2)
fig.tight_layout(w_pad=2.5)
save(fig, out(6))
