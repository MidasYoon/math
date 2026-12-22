"""270 컨볼루션 — 그림 1~5 (matplotlib, mplstyle)
사용: python 270_convolution.py <출력 폴더>
"""
import sys, os, math
from mplstyle import *
import numpy as np

outdir = sys.argv[1]
FIGSIZE = (9.3, 5.4)
K = 5  # 수능 2018 가형 30번의 답에서 나온 k


def out(n):
    return os.path.join(outdir, f"fig-{n:03d}.png")


def clean(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def tent(u):
    return np.clip(1 - np.abs(u), 0, None)


# 그림 1: 주사위 한 개 / 두 개 / 세 개의 합
one = np.ones(6) / 6
two = np.convolve(one, one)
three = np.convolve(two, one)
fig, axes = plt.subplots(1, 3, figsize=FIGSIZE, gridspec_kw=dict(width_ratios=[6, 11, 16]))
title(axes[0], "주사위 눈의 합의 확률")
for ax, p, start, color, name in [
    (axes[0], one, 1, C_BLUE, r"한 개"),
    (axes[1], two, 2, C_ORANGE, r"두 개의 합"),
    (axes[2], three, 3, C_GREEN, r"세 개의 합"),
]:
    xs = np.arange(start, start + len(p))
    ax.bar(xs, p, color=color, width=0.75)
    ax.set_xlabel(name, fontsize=13)
    ax.set_ylim(0, 0.19)
    ticks = {1: [1, 6], 2: [2, 7, 12], 3: [3, 10, 11, 18]}[start]
    ax.set_xticks(ticks, [rf"${v}$" for v in ticks])
    ax.grid(True, axis="y", color=C_GRID, lw=0.8)
    ax.set_axisbelow(True)
    clean(ax)
axes[0].set_yticks([0, 0.05, 0.1, 0.15])
for ax in axes[1:]:
    ax.set_yticks([0, 0.05, 0.1, 0.15], [])
fig.tight_layout()
save(fig, out(1))

# 그림 2: 상자 * 상자 = 텐트
T0 = 0.6
fig, (a1, a2) = plt.subplots(1, 2, figsize=FIGSIZE)
title(a1, r"뒤집고 밀어서 겹친 길이 ($t = 0.6$)")
a1.fill_between([0, 1], 0, 1, color=C_BLUE, alpha=0.15, lw=0)
a1.plot([-0.6, 0, 0, 1, 1, 1.8], [0, 0, 1, 1, 0, 0], color=C_BLUE, lw=2.5, label=r"$b(x)$")
a1.plot([-0.6, T0 - 1, T0 - 1, T0, T0, 1.8], [0, 0, 1.0, 1.0, 0, 0], color=C_ORANGE, lw=2.5, ls="--", label=r"$b(0.6 - x)$")
a1.fill_between([0, T0], 0, 1, color=C_GREEN, alpha=0.35, lw=0, label=r"겹친 부분 (길이 $0.6$)")
a1.set_xlim(-0.6, 1.8)
a1.set_ylim(-0.05, 1.45)
a1.set_xticks([-0.4, 0, T0, 1], [r"$-0.4$", r"$0$", r"$0.6$", r"$1$"])
a1.set_yticks([0, 1], [r"$0$", r"$1$"])
a1.set_xlabel(r"$x$", fontsize=13)
a1.legend(loc="upper center", fontsize=11, frameon=False, ncol=1)
clean(a1)
tt = np.linspace(-0.3, 2.3, 400)
title(a2, r"결과 $(b * b)(t)$")
a2.plot(tt, tent(tt - 1), color=C_ORANGE, lw=2.5)
a2.plot([T0, T0], [0, T0], color=C_GREEN, lw=1.2, ls=":")
a2.plot(T0, T0, "o", color=C_GREEN, ms=9, zorder=3)
a2.text(T0 - 0.06, T0 + 0.06, r"$(b*b)(0.6) = 0.6$", color=C_GREEN, fontsize=13, ha="right")
a2.set_xlim(-0.3, 2.3)
a2.set_ylim(-0.05, 1.45)
a2.set_xticks([0, T0, 1, 2], [r"$0$", r"$0.6$", r"$1$", r"$2$"])
a2.set_yticks([0, 1], [r"$0$", r"$1$"])
a2.set_xlabel(r"$t$", fontsize=13)
clean(a2)
fig.tight_layout()
save(fig, out(2))

# 그림 3: 텐트로 cos 를 평균 내면 4/π² 배
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"텐트로 평균 낸 $\cos \pi x$")
x = np.linspace(-3, 3, 800)
ax.fill_between(x, 0, tent(x), color=C_GRAY, alpha=0.25, lw=0, label=r"가중치 텐트 ($t = 0$)")
ax.plot(x, np.cos(np.pi * x), color=C_BLUE, lw=2.2, label=r"$\cos \pi x$")
ax.plot(x, 4 / math.pi ** 2 * np.cos(np.pi * x), color=C_ORANGE, lw=2.8, label=r"$\frac{4}{\pi^2}\cos \pi t \approx 0.405\cos\pi t$")
ax.axhline(0, color=C_BLACK, lw=0.8)
ax.set_xlim(-3, 3)
ax.set_ylim(-1.15, 1.6)
ax.set_xticks(range(-3, 4), [rf"${v}$" for v in range(-3, 4)])
ax.set_yticks([-1, -0.405, 0, 0.405, 1], [r"$-1$", r"$-0.405$", r"$0$", r"$0.405$", r"$1$"])
ax.grid(True, color=C_GRID, lw=0.8)
ax.legend(loc="upper center", ncol=3, fontsize=12, frameon=False)
clean(ax)
save(fig, out(3))

# 그림 4: k = 5 일 때 잘린 cos 와 두 텐트
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"잘린 $\cos$ 파동 $h(x)$ 와 텐트 ($k = 5$)")
x = np.linspace(2.5, 15.5, 2000)
inside = (x >= K) & (x <= K + 8)
ax.plot(x, np.where(inside, np.cos(np.pi * x), np.nan), color=C_BLUE, lw=2.2, label=r"$h(x)$ : $[5,\ 13]$ 에서 $\cos \pi x$")
ax.plot([2.5, K], [0, 0], color=C_BLUE, lw=2.2)
ax.plot([K + 8, 15.5], [0, 0], color=C_BLUE, lw=2.2)
ax.axvspan(K, K + 8, color=C_GRAY, alpha=0.08, lw=0)
for tc, color, name in [(9, C_ORANGE, r"$t = 9$ 의 텐트 (모두 안)"), (K, C_GREEN, r"$t = 5$ 의 텐트 (절반만 안)")]:
    xx = np.linspace(tc - 1, tc + 1, 200)
    ax.fill_between(xx, 0, tent(xx - tc), color=color, alpha=0.25, lw=0)
    ax.plot(xx, tent(xx - tc), color=color, lw=2.2, label=name)
ax.axhline(0, color=C_BLACK, lw=0.8)
ax.set_xlim(2.5, 15.5)
ax.set_ylim(-1.2, 1.75)
ax.set_xticks(range(3, 16), [rf"${v}$" for v in range(3, 16)])
ax.set_yticks([-1, 0, 1], [r"$-1$", r"$0$", r"$1$"])
ax.set_xlabel(r"$x$", fontsize=13)
ax.legend(loc="upper center", ncol=3, fontsize=11, frameon=False)
clean(ax)
save(fig, out(4))

# 그림 5: g(t) 의 그래프와 극소점
xs = np.linspace(K, K + 8, 40001)
dx = xs[1] - xs[0]


def g(t):
    y = tent(xs - t) * np.cos(np.pi * xs)
    return (y.sum() - 0.5 * (y[0] + y[-1])) * dx


ts = np.linspace(2.5, 15.5, 1301)
G = np.array([g(t) for t in ts])
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$g(t)$ 의 그래프 ($k = 5$)")
ax.plot(ts, 4 / math.pi ** 2 * np.cos(np.pi * ts), color=C_GRAY, lw=1.5, ls="--", label=r"$\frac{4}{\pi^2}\cos\pi t$")
ax.plot(ts, G, color=C_ORANGE, lw=2.8, label=r"$g(t)$")
for a in (K, K + 2, K + 4, K + 6, K + 8):
    ga = -2 / math.pi ** 2 if a in (K, K + 8) else -4 / math.pi ** 2
    ax.plot(a, ga, "o", color=C_RED, ms=9, zorder=3)
    lab = r"$-\frac{2}{\pi^2}$" if a in (K, K + 8) else r"$-\frac{4}{\pi^2}$"
    ax.text(a, ga - 0.07, lab, color=C_RED, fontsize=14, ha="center", va="top",
            bbox=dict(facecolor="white", edgecolor="none", pad=1.5), zorder=4)
ax.axhline(0, color=C_BLACK, lw=0.8)
ax.set_xlim(2.5, 15.5)
ax.set_ylim(-0.62, 0.62)
ax.set_xticks(range(3, 16), [rf"${v}$" for v in range(3, 16)])
ax.set_yticks([-0.4, -0.2, 0, 0.2, 0.4], [r"$-0.4$", r"$-0.2$", r"$0$", r"$0.2$", r"$0.4$"])
ax.set_xlabel(r"$t$", fontsize=13)
ax.grid(True, color=C_GRID, lw=0.8)
ax.legend(loc="upper center", ncol=2, fontsize=12, frameon=False)
clean(ax)
save(fig, out(5))
