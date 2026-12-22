"""070 sin x / x 는 왜 1 로 갈까 — 그림 1~5 (matplotlib, mplstyle)
사용: python 070_sinx_limit.py <출력 폴더>
"""
import sys, os, math
from mplstyle import *
import numpy as np
from matplotlib.patches import Polygon, Wedge, Arc

outdir = sys.argv[1]
FIGSIZE = (9.3, 5.4)


def out(n):
    return os.path.join(outdir, f"fig-{n:03d}.png")


def clean(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


# 그림 1: 단위원의 세 넓이 — 삼각형 OAP < 부채꼴 OAP < 삼각형 OAT
X = 0.85
c, s, t = math.cos(X), math.sin(X), math.tan(X)
fig, axes = plt.subplots(1, 3, figsize=(13.5, 5.0))
panels = [
    (C_BLUE, r"삼각형 $OAP = \frac{1}{2}\sin x$"),
    (C_ORANGE, r"부채꼴 $OAP = \frac{1}{2}x$"),
    (C_GREEN, r"삼각형 $OAT = \frac{1}{2}\tan x$"),
]
th = np.linspace(0, math.pi / 2, 200)
for k, (ax, (col, ttl)) in enumerate(zip(axes, panels)):
    ax.set_aspect("equal")
    ax.axis("off")
    title(ax, ttl)
    # 단위원(1사분면)과 축
    ax.plot(np.cos(th), np.sin(th), color=C_GRAY, lw=1.3)
    ax.plot([0, 1.25], [0, 0], color=C_BLACK, lw=1.0)
    ax.plot([0, 0], [0, 1.4], color=C_BLACK, lw=1.0)
    ax.plot([1, 1], [-0.05, 1.38], color=C_GRAY, lw=1.0, ls="--")  # 접선 x = 1
    if k == 0:
        ax.add_patch(Polygon([(0, 0), (1, 0), (c, s)], closed=True, fc=col, alpha=0.30, ec=col, lw=2))
    elif k == 1:
        ax.add_patch(Wedge((0, 0), 1, 0, math.degrees(X), fc=col, alpha=0.30, ec=col, lw=2))
    else:
        ax.add_patch(Polygon([(0, 0), (1, 0), (1, t)], closed=True, fc=col, alpha=0.30, ec=col, lw=2))
    ax.plot([0, 1], [0, t], color=C_BLACK, lw=1.0)  # 반지름을 늘인 선 OT
    # 높이 표시
    if k == 0:
        ax.plot([c, c], [0, s], color=col, lw=2.2, ls=":")
        ax.text(c - 0.03, s * 0.42, r"$\sin x$", color=col, fontsize=15, ha="right", va="center")
    elif k == 2:
        ax.text(1.04, t * 0.5, r"$\tan x$", color=col, fontsize=15, ha="left", va="center")
    else:
        ax.text(0.9 * math.cos(X / 2) - 0.02, 0.9 * math.sin(X / 2), r"호 $x$", color=col, fontsize=15,
                ha="right", va="center")
    ax.add_patch(Arc((0, 0), 0.34, 0.34, theta1=0, theta2=math.degrees(X), color=C_BLACK, lw=1.2))
    ax.text(0.2 * math.cos(X / 2) + 0.02, 0.2 * math.sin(X / 2) - 0.005, r"$x$", fontsize=14, va="center")
    for (px, py, lab, ha, va) in [(0, 0, r"$O$", "right", "top"), (1, 0, r"$A$", "left", "top"),
                                  (c, s, r"$P$", "right", "bottom"), (1, t, r"$T$", "left", "bottom")]:
        ax.plot(px, py, "o", color=C_BLACK, ms=4.5, zorder=5)
        ax.text(px + (0.03 if ha == "left" else -0.03), py + (0.03 if va == "bottom" else -0.03), lab,
                fontsize=14, ha=ha, va=va)
    ax.text(0.5, -0.1, r"$1$", fontsize=13, ha="center", va="top")
    ax.set_xlim(-0.15, 1.35)
    ax.set_ylim(-0.22, 1.42)
save(fig, out(1))

# 그림 2: cos x < sin x / x < 1 — 샌드위치
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$\cos x$ 와 $1$ 사이에 끼인 $\frac{\sin x}{x}$")
xx = np.linspace(-1.5, 1.5, 601)
xx_nz = np.where(np.abs(xx) < 1e-9, 1e-9, xx)
ax.fill_between(xx, np.cos(xx), 1, color=C_GRAY, alpha=0.12, lw=0)
ax.axhline(1, color=C_RED, lw=1.8, ls="--", label=r"$y = 1$")
ax.plot(xx, np.sin(xx_nz) / xx_nz, color=C_BLUE, lw=2.6, label=r"$y = \frac{\sin x}{x}$")
ax.plot(xx, np.cos(xx), color=C_GREEN, lw=2.2, label=r"$y = \cos x$")
ax.plot(0, 1, "o", mfc="white", mec=C_BLUE, mew=1.8, ms=8, zorder=5)
ax.set_xlim(-1.55, 1.55)
ax.set_ylim(0, 1.12)
ax.set_xticks([-1.5, -1, -0.5, 0, 0.5, 1, 1.5],
              [r"$-1.5$", r"$-1$", r"$-0.5$", r"$0$", r"$0.5$", r"$1$", r"$1.5$"])
ax.set_yticks([0, 0.25, 0.5, 0.75, 1], [r"$0$", r"$0.25$", r"$0.5$", r"$0.75$", r"$1$"])
ax.tick_params(labelsize=13)
ax.grid(True, color=C_GRID, lw=0.8)
ax.set_xlabel(r"$x$ (라디안)", fontsize=13)
ax.legend(loc="lower center", fontsize=14, ncol=3, frameon=True)
clean(ax)
save(fig, out(2))

# 그림 3: 라디안의 sin x 와 도 단위의 sin x° — 같은 곡선을 가로로 180/π 배
fig, axes = plt.subplots(1, 2, figsize=(13.0, 4.9))
K = 180 / math.pi
for ax, scale, col, name, tick_vals, tick_labs, slope_lab in [
    (axes[0], 1.0, C_BLUE, r"라디안: $y = \sin x$",
     [-2 * math.pi, -math.pi, 0, math.pi, 2 * math.pi],
     [r"$-2\pi$", r"$-\pi$", r"$0$", r"$\pi$", r"$2\pi$"], r"기울기 $1$"),
    (axes[1], K, C_ORANGE, r"도: $y = \sin x^\circ$",
     [-360, -180, 0, 180, 360],
     [r"$-360$", r"$-180$", r"$0$", r"$180$", r"$360$"], r"기울기 $\frac{\pi}{180}$"),
]:
    title(ax, name)
    xs = np.linspace(-2 * math.pi, 2 * math.pi, 800) * scale
    ax.plot(xs, np.sin(xs / scale), color=col, lw=2.5)
    tl = np.linspace(-1.35, 1.35, 2) * scale
    ax.plot(tl, tl / scale, color=C_RED, lw=1.8, ls="--")
    ax.text(1.4 * scale, 1.18, slope_lab, color=C_RED, fontsize=15, ha="left", va="center")
    ax.axhline(0, color=C_BLACK, lw=0.9)
    ax.axvline(0, color=C_BLACK, lw=0.9)
    ax.set_xticks(tick_vals, tick_labs)
    ax.set_yticks([-1, 0, 1], [r"$-1$", r"$0$", r"$1$"])
    ax.tick_params(labelsize=13)
    ax.set_xlim(-2 * math.pi * scale * 1.04, 2 * math.pi * scale * 1.04)
    ax.set_ylim(-1.45, 1.45)
    ax.grid(True, color=C_GRID, lw=0.8)
    clean(ax)
axes[0].set_xlabel(r"$x$ (라디안)", fontsize=13)
axes[1].set_xlabel(r"$x$ (도)", fontsize=13)
fig.subplots_adjust(wspace=0.18)
save(fig, out(3))

# 그림 4: 화살 높이 1 - cos x 와 x^2/2
X = 0.75
c, s = math.cos(X), math.sin(X)
fig, axes = plt.subplots(1, 2, figsize=(13.0, 5.4), gridspec_kw=dict(width_ratios=[1.0, 1.15]))
ax = axes[0]
ax.set_aspect("equal")
ax.axis("off")
title(ax, r"단위원의 현과 화살")
tt = np.linspace(0, 2 * math.pi, 400)
ax.plot(np.cos(tt), np.sin(tt), color=C_GRAY, lw=1.2)
ta = np.linspace(-X, X, 200)
ax.plot(np.cos(ta), np.sin(ta), color=C_ORANGE, lw=3.0)  # 호 (길이 2x)
ax.plot([c, c], [-s, s], color=C_BLUE, lw=2.2)  # 현 (반쪽 길이 sin x)
ax.plot([0, c], [0, s], color=C_BLACK, lw=1.0)
ax.plot([0, c], [0, -s], color=C_BLACK, lw=1.0)
ax.plot([-1, c], [0, 0], color=C_GRAY, lw=1.2, ls="--")  # 지름의 나머지 1 + cos x
ax.plot([c, 1], [0, 0], color=C_RED, lw=3.4, solid_capstyle="butt")  # 화살 1 - cos x
ax.add_patch(Arc((0, 0), 0.4, 0.4, theta1=0, theta2=math.degrees(X), color=C_BLACK, lw=1.1))
ax.text(0.25 * math.cos(X / 2), 0.25 * math.sin(X / 2), r"$x$", fontsize=14, va="center")
ax.text(c - 0.04, s / 2 + 0.05, r"$\sin x$", color=C_BLUE, fontsize=15, ha="right", va="center")
ax.text(math.cos(X / 2) * 1.06, math.sin(X / 2) * 1.06 + 0.02, r"호 $x$", color=C_ORANGE, fontsize=15,
        ha="left", va="bottom")
ax.text(1.03, -0.1, r"$1-\cos x$", color=C_RED, fontsize=15, ha="left", va="top")
ax.text(-0.5, -0.06, r"$1+\cos x$", color=C_GRAY, fontsize=14, ha="center", va="top")
for (px, py, lab, dx, dy, ha) in [(0, 0, r"$O$", -0.03, -0.07, "right"), (1, 0, r"$A$", 0.04, 0.0, "left"),
                                  (c, s, r"$P$", 0.04, 0.04, "left"), (c, -s, r"$P'$", 0.04, -0.07, "left")]:
    ax.plot(px, py, "o", color=C_BLACK, ms=4.5, zorder=5)
    ax.text(px + dx, py + dy, lab, fontsize=14, ha=ha, va="center")
ax.set_xlim(-1.15, 1.6)
ax.set_ylim(-1.15, 1.15)

ax = axes[1]
title(ax, r"화살 높이 $1-\cos x$ 와 $\frac{x^2}{2}$")
xs = np.linspace(0, 1.6, 400)
ax.plot(xs, 1 - np.cos(xs), color=C_RED, lw=2.6, label=r"$y = 1-\cos x$")
ax.plot(xs, xs ** 2 / 2, color=C_PURPLE, lw=2.2, ls="--", label=r"$y = \frac{x^2}{2}$")
ax.set_xlim(0, 1.6)
ax.set_ylim(0, 1.3)
ax.set_xticks([0, 0.4, 0.8, 1.2, 1.6], [r"$0$", r"$0.4$", r"$0.8$", r"$1.2$", r"$1.6$"])
ax.set_yticks([0, 0.4, 0.8, 1.2], [r"$0$", r"$0.4$", r"$0.8$", r"$1.2$"])
ax.tick_params(labelsize=13)
ax.grid(True, color=C_GRID, lw=0.8)
ax.set_xlabel(r"$x$ (라디안)", fontsize=13)
ax.legend(loc="upper left", fontsize=14)
clean(ax)
fig.subplots_adjust(wspace=0.12)
save(fig, out(4))

# 그림 5: sin x 의 평균변화율이 cos x 로 다가감
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"$\frac{\sin(x+h)-\sin x}{h}$ 는 $h \to 0$ 일 때 $\cos x$ 로")
xs = np.linspace(-math.pi, math.pi, 600)
for h, col in [(1.0, C_ORANGE), (0.5, C_GREEN), (0.1, C_BLUE)]:
    ax.plot(xs, (np.sin(xs + h) - np.sin(xs)) / h, color=col, lw=2.0, label=rf"$h = {h:g}$")
ax.plot(xs, np.cos(xs), color=C_BLACK, lw=2.4, ls="--", label=r"$y = \cos x$")
ax.axhline(0, color=C_BLACK, lw=0.9)
ax.set_xlim(-math.pi, math.pi)
ax.set_ylim(-1.25, 1.25)
ax.set_xticks([-math.pi, -math.pi / 2, 0, math.pi / 2, math.pi],
              [r"$-\pi$", r"$-\frac{\pi}{2}$", r"$0$", r"$\frac{\pi}{2}$", r"$\pi$"])
ax.set_yticks([-1, -0.5, 0, 0.5, 1], [r"$-1$", r"$-0.5$", r"$0$", r"$0.5$", r"$1$"])
ax.tick_params(labelsize=13)
ax.grid(True, color=C_GRID, lw=0.8)
ax.set_xlabel(r"$x$ (라디안)", fontsize=13)
ax.legend(loc="lower center", fontsize=13, ncol=4)
clean(ax)
save(fig, out(5))
