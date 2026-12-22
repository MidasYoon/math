"""060 지수·로그의 역함수 관계 — 그림 1~9 (matplotlib, mplstyle)
사용: python 060_exp_log_inverse.py <출력 폴더>
"""
import sys, os, math
from mplstyle import *
import numpy as np

outdir = sys.argv[1]
FIGSIZE = (9.3, 5.4)
L = math.log
E = math.e
A_TAN = E ** (1 / E)      # e^{1/e}
A_LOW = E ** (-E)         # e^{-e}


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


def logb(x, a):
    return np.log(x) / L(a)


# 그림 1: 역함수는 y = x 대칭 (a = 2, a = 1/2)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 5.4))
for ax, a, ttl in ((a1, 2.0, r"$a = 2$"), (a2, 0.5, r"$a = \tfrac12$")):
    title(ax, ttl)
    x = np.linspace(-2.5, 3.5, 600)
    xp = np.linspace(0.02, 3.5, 600)
    lab = "2" if a == 2 else r"\frac12"
    ax.plot(x, a ** x, color=C_BLUE, lw=2.5, label=rf"$y = {lab}^x$" if a == 2 else r"$y = \left(\tfrac12\right)^x$")
    ax.plot(xp, logb(xp, a), color=C_ORANGE, lw=2.5, label=rf"$y = \log_{{{lab}}} x$")
    ax.plot([-2.5, 3.5], [-2.5, 3.5], color=C_GREEN, lw=1.6, label=r"$y = x$")
    pairs = [(1, 2)] if a == 2 else [(-1, 2)]
    for (p, q) in pairs:
        if q > 3.4:
            continue
        ax.plot([p, q], [q, p], color=C_GRAY, lw=1.2, ls="--")
        pt(ax, p, q, C_BLUE, ms=7)
        pt(ax, q, p, C_ORANGE, ms=7)
    if a == 2:
        ax.text(1 - 0.12, 2 + 0.12, r"$(1,\ 2)$", color=C_BLUE, fontsize=12, ha="right")
        ax.text(2 + 0.12, 1 - 0.1, r"$(2,\ 1)$", color=C_ORANGE, fontsize=12, va="top")
    else:
        ax.text(-1 - 0.12, 2 + 0.12, r"$(-1,\ 2)$", color=C_BLUE, fontsize=12, ha="right")
        ax.text(2 - 0.1, -1 - 0.15, r"$(2,\ -1)$", color=C_ORANGE, fontsize=12, va="top", ha="right")
        c = bisect(lambda t: 0.5 ** t - t, 0, 1)
        pt(ax, c, c, C_BLACK, ms=7)
    ax.set_xlim(-2.5, 3.5)
    ax.set_ylim(-2.5, 3.5)
    ax.set_aspect("equal")
    ticks(ax, [-2, -1, 0, 1, 2, 3], [-2, -1, 0, 1, 2, 3])
    axes0(ax)
    ax.legend(loc="lower right" if a == 2 else "upper right", fontsize=11.5, frameon=False)
save(fig, out(1))

# 그림 2: ln a = (ln x)/x 의 그래프 — 최댓값 1/e (x = e)
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$a^x = x$ 의 근은 $y = \frac{\ln x}{x}$ 와 수평선 $y = \ln a$ 의 교점")
x = np.linspace(0.6, 14, 800)
ax.plot(x, np.log(x) / x, color=C_BLACK, lw=2.5, label=r"$y = \frac{\ln x}{x}$")
levels = [(L(1.6), C_GRAY, r"$a = 1.6$ : 만나지 않음"),
          (1 / E, C_RED, r"$a = e^{1/e}$ : $x = e$ 에서 접함"),
          (L(math.sqrt(2)), C_BLUE, r"$a = \sqrt2$ : $x = 2,\ 4$")]
for yv, cc, lab in levels:
    ax.axhline(yv, color=cc, lw=1.6, ls="--", label=lab)
pt(ax, E, 1 / E, C_RED)
pt(ax, 2, L(2) / 2, C_BLUE)
pt(ax, 4, L(4) / 4, C_BLUE)
ax.plot([E, E], [0, 1 / E], color=C_RED, lw=1, ls=":")
ax.set_xlim(0, 14)
ax.set_ylim(-0.3, 0.62)
ax.set_xticks([0, 1, 2, E, 4, 6, 8, 10, 12, 14],
              [r"$0$", r"$1$", r"$2$", r"$e$", r"$4$", r"$6$", r"$8$", r"$10$", r"$12$", r"$14$"])
ax.set_yticks([-0.2, 0, 0.2, 1 / E, 0.6], [r"$-0.2$", r"$0$", r"$0.2$", r"$\frac1e$", r"$0.6$"])
axes0(ax)
ax.legend(loc="lower right", fontsize=11.5, frameon=False)
save(fig, out(2))

# 그림 3: a > 1 의 세 경우
fig, axs = plt.subplots(1, 3, figsize=(13, 4.9))
cases = [(math.sqrt(2), r"$a = \sqrt2$ : 두 점", [(2, 2), (4, 4)]),
         (A_TAN, r"$a = e^{1/e}$ : 한 점에서 접함", [(E, E)]),
         (1.6, r"$a = 1.6$ : 만나지 않음", [])]
for ax, (a, ttl, pts) in zip(axs, cases):
    title(ax, ttl)
    x = np.linspace(-1, 6, 600)
    xp = np.linspace(0.01, 6, 600)
    ax.plot(x, a ** x, color=C_BLUE, lw=2.5, label=r"$y = a^x$")
    ax.plot(xp, logb(xp, a), color=C_ORANGE, lw=2.5, label=r"$y = \log_a x$")
    ax.plot([-1, 6], [-1, 6], color=C_GREEN, lw=1.6, label=r"$y = x$")
    for (p, q) in pts:
        pt(ax, p, q, C_RED)
    if a == math.sqrt(2):
        ax.text(2.2, 1.7, r"$(2,\ 2)$", color=C_RED, fontsize=12, va="top")
        ax.text(4.2, 3.7, r"$(4,\ 4)$", color=C_RED, fontsize=12, va="top")
    elif a == A_TAN:
        ax.text(E + 0.25, E - 0.35, r"$(e,\ e)$", color=C_RED, fontsize=12, va="top")
    ax.set_xlim(-1, 6)
    ax.set_ylim(-1, 6)
    ax.set_aspect("equal")
    ticks(ax, [0, 2, 4, 6], [0, 2, 4, 6])
    axes0(ax)
axs[0].legend(loc="upper left", fontsize=11, frameon=False)
save(fig, out(3))

# 그림 4: 0 < a < 1 — a = 1/2 (한 점), a = 1/16 (세 점)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 5.6))
for ax, a, ttl in ((a1, 0.5, r"$a = \tfrac12$ : $y = x$ 위의 한 점"),
                   (a2, 1 / 16, r"$a = \tfrac1{16}$ : 세 점")):
    title(ax, ttl)
    x = np.linspace(0, 1.2, 600)
    xp = np.linspace(0.002, 1.2, 600)
    ax.plot(x, a ** x, color=C_BLUE, lw=2.5, label=r"$y = a^x$")
    ax.plot(xp, logb(xp, a), color=C_ORANGE, lw=2.5, label=r"$y = \log_a x$")
    ax.plot([0, 1.2], [0, 1.2], color=C_GREEN, lw=1.6, label=r"$y = x$")
    c = bisect(lambda t: a ** t - t, 1e-9, 1)
    pt(ax, c, c, C_BLACK)
    if a == 0.5:
        ax.annotate(r"$(c,\ c)$", xy=(c, c), xytext=(0.15, 0.42), color=C_BLACK, fontsize=12,
                    arrowprops=dict(arrowstyle="-", color=C_BLACK, lw=0.8, shrinkB=5))
    else:
        P, Q = (0.25, 0.5), (0.5, 0.25)
        ax.plot([P[0] - 0.12, Q[0] + 0.12], [P[1] + 0.12, Q[1] - 0.12], color=C_PURPLE, lw=1.4, ls="-.")
        pt(ax, *P, C_RED)
        pt(ax, *Q, C_RED)
        ax.text(P[0] + 0.03, P[1] + 0.05, r"$\left(\tfrac14,\ \tfrac12\right)$", color=C_RED, fontsize=12)
        ax.text(Q[0] + 0.03, Q[1] + 0.05, r"$\left(\tfrac12,\ \tfrac14\right)$", color=C_RED, fontsize=12)
        ax.annotate(r"$(c,\ c)$", xy=(c, c), xytext=(0.08, 0.2), color=C_BLACK, fontsize=12,
                    arrowprops=dict(arrowstyle="-", color=C_BLACK, lw=0.8, shrinkB=5))
        ax.annotate(r"기울기 $-1$", xy=(0.17, 0.58), xytext=(0.3, 0.78), color=C_PURPLE, fontsize=12,
                    arrowprops=dict(arrowstyle="-", color=C_PURPLE, lw=0.8, shrinkB=3))
    ax.set_xlim(0, 1.2)
    ax.set_ylim(0, 1.2)
    ax.set_aspect("equal")
    ticks(ax, [0, 0.25, 0.5, 0.75, 1], [0, 0.25, 0.5, 0.75, 1])
    axes0(ax)
h, lb = a1.get_legend_handles_labels()
fig.legend(h, lb, loc="lower center", ncol=3, fontsize=12, frameon=False, bbox_to_anchor=(0.5, 0.0))
save(fig, out(4))

# 그림 5: y = x 위 교점 (c, c) 에서의 기울기 ln c 와 밑 a = c^{1/c}
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$y = x$ 위의 교점에서 $y = a^x$ 의 기울기")
cc_ = np.linspace(0.12, 0.999, 800)
aa = cc_ ** (1 / cc_)
ax.plot(aa, np.log(cc_), color=C_BLUE, lw=2.5, label=r"기울기 $\ln c$ ($a = c^{1/c}$)")
ax.axhline(-1, color=C_RED, lw=1.5, ls="--", label=r"기울기 $-1$")
ax.axvline(A_LOW, color=C_PURPLE, lw=1.5, ls=":")
pt(ax, A_LOW, -1, C_PURPLE)
ax.text(A_LOW * 1.12, -0.45, r"$a = e^{-e} \approx 0.066$", color=C_PURPLE, fontsize=12)
ax.text(A_LOW * 1.12, -0.6, r"$c = \frac1e$", color=C_PURPLE, fontsize=12)
ax.text(0.0028, -1.75, r"교점 $3$개", color=C_RED, fontsize=13)
ax.text(0.2, -0.3, r"교점 $1$개", color=C_BLUE, fontsize=13)
ax.set_xscale("log")
ax.set_xlim(0.002, 1)
ax.set_ylim(-2.2, 0.1)
ax.set_xticks([0.01, A_LOW, 0.25, 1], [r"$0.01$", r"$e^{-e}$", r"$\frac14$", r"$1$"])
ax.set_xticks([], minor=True)
ticks(ax, None, [-2, -1.5, -1, -0.5, 0])
ax.set_xlabel(r"밑 $a$ (로그 눈금)", fontsize=12)
ax.grid(True, color=C_GRID, lw=0.8)
clean(ax)
ax.legend(loc="lower right", fontsize=12, frameon=False)
save(fig, out(5))

# 그림 7: 2011 가·나 16 — R 은 Q 를 y = x 에 대칭한 점
x1 = bisect(lambda t: 0.5 ** t - t, 0, 1)
x2 = bisect(lambda t: math.log2(t) - 0.5 ** t, 1, 2)
y2 = math.log2(x2)
x3, y3 = y2, x2
fig, ax = plt.subplots(figsize=(8.6, 6.0))
title(ax, r"$\mathrm{R}$ 은 $\mathrm{Q}$ 를 $y = x$ 에 대칭한 점")
x = np.linspace(0.02, 2.4, 800)
ax.plot(x, np.abs(np.log2(x)), color=C_BLUE, lw=2.5, label=r"$y = |\log_2 x|$")
xx = np.linspace(-0.3, 2.4, 600)
ax.plot(xx, 0.5 ** xx, color=C_ORANGE, lw=2.5, label=r"$y = \left(\tfrac12\right)^x$")
ax.plot(xx, 2.0 ** xx, color=C_GREEN, lw=2.5, label=r"$y = 2^x$")
ax.plot([-0.3, 2.4], [-0.3, 2.4], color=C_GRAY, lw=1.2, ls="--", label=r"$y = x$")
ax.plot([x2, x3], [y2, y3], color=C_PURPLE, lw=1.3, ls="-.")
pt(ax, x1, x1, C_BLACK)
pt(ax, x2, y2, C_RED)
pt(ax, x3, y3, C_PURPLE)
pt(ax, 0, 1, C_GRAY, ms=6)
ax.annotate(r"$\mathrm{P}(x_1,\ y_1)$", xy=(x1, x1), xytext=(0.05, -0.2), color=C_BLACK, fontsize=12,
            arrowprops=dict(arrowstyle="-", color=C_BLACK, lw=0.8, shrinkB=5))
ax.text(x2 + 0.05, y2 - 0.06, r"$\mathrm{Q}(x_2,\ y_2)$", color=C_RED, fontsize=12, va="top")
ax.text(x3 - 0.06, y3 + 0.05, r"$\mathrm{R}(x_3,\ y_3)$", color=C_PURPLE, fontsize=12, ha="right")
ax.set_xlim(-0.3, 2.4)
ax.set_ylim(-0.3, 2.4)
ax.set_aspect("equal")
ticks(ax, [0, 0.5, 1, 1.5, 2], [0, 0.5, 1, 1.5, 2])
axes0(ax)
ax.legend(loc="upper right", fontsize=11.5, frameon=False)
save(fig, out(7))

# 그림 8: 2013 나 30 — n = 3 일 때 영역과 y = x 위의 격자점
n = 3
xL = bisect(lambda t: 2 ** t - n - t, -n + 1e-9, 0)
xR = bisect(lambda t: 2 ** t - n - t, 0, 4)
fig, ax = plt.subplots(figsize=(8.6, 6.4))
title(ax, r"$n = 3$ 일 때 : $y = x$ 위의 격자점 $5$개")
xs = np.linspace(xL, xR, 400)
ax.fill_between(xs, 2.0 ** xs - n, np.log2(xs + n), color=C_PURPLE, alpha=0.12, lw=0)
x = np.linspace(-3.5, 3.5, 600)
ax.plot(x, 2.0 ** x - n, color=C_BLUE, lw=2.5, label=r"$y = 2^x - 3$")
xp = np.linspace(-n + 0.0005, 3.5, 800)
ax.plot(xp, np.log2(xp + n), color=C_ORANGE, lw=2.5, label=r"$y = \log_2(x + 3)$")
ax.plot([-3.5, 3.5], [-3.5, 3.5], color=C_GREEN, lw=1.6, label=r"$y = x$")
for v in range(-2, 3):
    pt(ax, v, v, C_RED, ms=7)
pt(ax, 3, 3, C_GRAY, ms=7)
ax.text(3.1, 2.4, r"$(3,\ 3)$ 은 밖", color=C_GRAY, fontsize=12, va="top")
ax.set_xlim(-3.5, 4.3)
ax.set_ylim(-3.5, 3.6)
ax.set_aspect("equal")
ticks(ax, [-3, -2, -1, 0, 1, 2, 3], [-3, -2, -1, 0, 1, 2, 3])
axes0(ax)
ax.legend(loc="upper left", fontsize=11.5, frameon=False)
save(fig, out(8))

# 그림 6: 2008 가 10 — f(x) = (√3)^{x-1} 와 역함수가 (1, 1), (3, 3) 에서 만남
a, m = math.sqrt(3), 1
fig, ax = plt.subplots(figsize=(8.6, 6.0))
title(ax, r"$f(x) = (\sqrt3)^{x-1}$ 과 그 역함수")
x = np.linspace(-1.5, 4.6, 600)
ax.plot(x, a ** (x - m), color=C_BLUE, lw=2.5, label=r"$y = (\sqrt3)^{x-1}$")
xp = np.linspace(0.01, 4.6, 600)
ax.plot(xp, m + logb(xp, a), color=C_ORANGE, lw=2.5, label=r"$y = 1 + \log_{\sqrt3} x$")
ax.plot([-1.5, 4.6], [-1.5, 4.6], color=C_GREEN, lw=1.6, label=r"$y = x$")
pt(ax, 1, 1, C_RED)
pt(ax, 3, 3, C_RED)
ax.text(1.15, 0.85, r"$(1,\ 1)$", color=C_RED, fontsize=12, va="top")
ax.text(3.15, 2.85, r"$(3,\ 3)$", color=C_RED, fontsize=12, va="top")
ax.set_xlim(-1.5, 4.6)
ax.set_ylim(-1.5, 4.6)
ax.set_aspect("equal")
ticks(ax, [-1, 0, 1, 2, 3, 4], [-1, 0, 1, 2, 3, 4])
axes0(ax)
ax.legend(loc="upper left", fontsize=11.5, frameon=False)
save(fig, out(6))

# 그림 9: 2023 미적분 29 — 역함수의 정적분 = 직사각형 - 곡선 아래 넓이
f9 = lambda t: np.exp(2 * t) + np.exp(t) - 6
l2 = L(2)
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$\textstyle\int_0^{14} g(y)\,dy$ 는 곡선 왼쪽의 넓이")
ys = np.linspace(0, 14, 400)
gs = np.log((-1 + np.sqrt(1 + 4 * (ys + 6))) / 2)
ax.fill_betweenx(ys, 0, gs, color=C_ORANGE, alpha=0.18, lw=0, label=r"$\textstyle\int_0^{14} g(y)\,dy$")
xs = np.linspace(l2, 2 * l2, 300)
ax.fill_between(xs, 0, f9(xs), color=C_GREEN, alpha=0.18, lw=0,
                label=r"$\textstyle\int_{\ln 2}^{2\ln 2} f(x)\,dx = 8 - 6\ln 2$")
x = np.linspace(-0.2, 1.55, 600)
ax.plot(x, f9(x), color=C_BLUE, lw=2.5, label=r"$y = f(x) = e^{2x} + e^x - 6$")
ax.plot([0, 2 * l2, 2 * l2], [14, 14, 0], color=C_BLACK, lw=1.2, ls="--")
pt(ax, l2, 0, C_RED)
pt(ax, 2 * l2, 14, C_RED)
ax.text(l2 + 0.03, -0.7, r"$(\ln 2,\ 0)$", color=C_RED, fontsize=12, va="top")
ax.text(2 * l2 + 0.04, 14.3, r"$(2\ln 2,\ 14)$", color=C_RED, fontsize=12)
ax.set_xlim(-0.2, 3.1)
ax.set_ylim(-5, 17)
ax.set_xticks([0, l2, 2 * l2], [r"$0$", r"$\ln 2$", r"$2\ln 2$"])
ticks(ax, None, [-4, 0, 4, 8, 12, 14])
axes0(ax)
ax.legend(loc="lower right", fontsize=11.5, frameon=False)
save(fig, out(9))
