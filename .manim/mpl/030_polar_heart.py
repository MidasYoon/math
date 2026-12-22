"""030 극좌표와 사랑방정식 — 그림 1~5 (matplotlib, mplstyle)
사용: python 030_polar_heart.py <출력 폴더>
"""
import sys, os, math
from mplstyle import *
import numpy as np
from matplotlib.patches import Arc

outdir = sys.argv[1]


def out(n):
    return os.path.join(outdir, f"fig-{n:03d}.png")


def plain(ax, lim):
    """정사각 비율, 가는 회색 x·y 축만."""
    ax.set_aspect("equal")
    ax.axis("off")
    ax.axhline(0, color=C_GRAY, lw=0.8, zorder=0)
    ax.axvline(0, color=C_GRAY, lw=0.8, zorder=0)
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)


# ── 그림 1: 극좌표의 정의 ──
R, TH = 2.0, math.radians(35)
px, py = R * math.cos(TH), R * math.sin(TH)
fig, ax = plt.subplots(figsize=(8.4, 5.4))
ax.set_aspect("equal")
ax.axis("off")
title(ax, r"점 하나를 거리 $r$ 과 각 $\theta$ 로 나타내기")
ax.annotate("", xy=(2.75, 0), xytext=(-0.4, 0), arrowprops=dict(arrowstyle="-|>", color=C_BLACK, lw=1.2))
ax.annotate("", xy=(0, 1.75), xytext=(0, -0.3), arrowprops=dict(arrowstyle="-|>", color=C_BLACK, lw=1.2))
ax.text(2.78, 0, r"$x$", va="center", fontsize=15)
ax.text(0, 1.8, r"$y$", ha="center", fontsize=15)
ax.text(-0.06, -0.06, r"O", ha="right", va="top", fontsize=14)
# r (파랑)
ax.plot([0, px], [0, py], color=C_BLUE, lw=3)
ax.text(px / 2 - 0.1, py / 2 + 0.1, r"$r$", color=C_BLUE, fontsize=18, ha="right")
# θ (빨강)
ax.add_patch(Arc((0, 0), 0.9, 0.9, theta1=0, theta2=math.degrees(TH), color=C_RED, lw=2))
ax.text(0.52, 0.15, r"$\theta$", color=C_RED, fontsize=17)
# x = r cos θ (초록), y = r sin θ (주황)
ax.plot([0, px], [0, 0], color=C_GREEN, lw=3.5)
ax.plot([px, px], [0, py], color=C_ORANGE, lw=3.5)
ax.text(px / 2, -0.12, r"$x = r\cos\theta$", color=C_GREEN, fontsize=15, ha="center", va="top")
ax.text(px + 0.08, py / 2, r"$y = r\sin\theta$", color=C_ORANGE, fontsize=15, va="center")
ax.plot(px, py, "o", color=C_BLACK, ms=8, zorder=5)
ax.text(px + 0.08, py + 0.08, r"P", fontsize=15)
ax.set_xlim(-0.5, 2.95)
ax.set_ylim(-0.55, 1.9)
save(fig, out(1))

# ── 그림 2: 극좌표로는 간단한 곡선들 ──
fig, axs = plt.subplots(1, 4, figsize=(13, 3.9))
t = np.linspace(0, 2 * np.pi, 1200)
# 원 r = 1
ax = axs[0]
plain(ax, 1.25)
ax.plot(np.cos(t), np.sin(t), color=C_BLUE, lw=2.5)
ax.set_title(r"원 $r = 1$", fontsize=14, color=C_TEXT)
# 나선 r = θ/(2π)  (θ: 0 ~ 6π)
ax = axs[1]
th = np.linspace(0, 6 * np.pi, 2000)
r = th / (2 * np.pi)
plain(ax, 3.2)
ax.plot(r * np.cos(th), r * np.sin(th), color=C_ORANGE, lw=2.2)
ax.set_title(r"나선 $r = \frac{\theta}{2\pi}$", fontsize=14, color=C_TEXT)
# 장미 r = cos 3θ
ax = axs[2]
plain(ax, 1.15)
r = np.cos(3 * t)
ax.plot(r * np.cos(t), r * np.sin(t), color=C_GREEN, lw=2.5)
ax.set_title(r"장미 $r = \cos 3\theta$ ($3$ 잎)", fontsize=14, color=C_TEXT)
# 장미 r = cos 2θ
ax = axs[3]
plain(ax, 1.15)
r = np.cos(2 * t)
ax.plot(r * np.cos(t), r * np.sin(t), color=C_PURPLE, lw=2.5)
ax.set_title(r"장미 $r = \cos 2\theta$ ($4$ 잎)", fontsize=14, color=C_TEXT)
fig.subplots_adjust(wspace=0.15)
save(fig, out(2))

# ── 그림 3: 카디오이드 r = 1 - sin θ — 왼쪽 r 그래프, 오른쪽 곡선 ──
marks = [  # (θ, 표시 글자)
    (0, r"$0$"),
    (math.pi / 2, r"$\frac{\pi}{2}$"),
    (math.pi, r"$\pi$"),
    (3 * math.pi / 2, r"$\frac{3\pi}{2}$"),
]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5.4), gridspec_kw=dict(width_ratios=[1.25, 1]))
title(a1, r"카디오이드 $r = 1 - \sin\theta$")
th = np.linspace(0, 2 * np.pi, 800)
r = 1 - np.sin(th)
a1.plot(th, r, color=C_RED, lw=2.5)
for tm, lab in marks:
    rm = 1 - math.sin(tm)
    a1.plot(tm, rm, "o", color=C_BLUE, ms=7, zorder=5)
a1.set_xticks([0, math.pi / 2, math.pi, 3 * math.pi / 2, 2 * math.pi],
              [r"$0$", r"$\frac{\pi}{2}$", r"$\pi$", r"$\frac{3\pi}{2}$", r"$2\pi$"])
a1.set_yticks([0, 1, 2], [r"$0$", r"$1$", r"$2$"])
a1.tick_params(labelsize=14)
a1.set_xlabel(r"각 $\theta$", fontsize=13)
a1.set_ylabel(r"원점에서의 거리 $r$", fontsize=13)
a1.grid(True, color=C_GRID, lw=0.8)
a1.set_xlim(0, 2 * np.pi)
a1.set_ylim(-0.1, 2.2)
for s in ("top", "right"):
    a1.spines[s].set_visible(False)

plain(a2, 2.35)
a2.set_ylim(-2.35, 1.15)
a2.set_xlim(-1.75, 1.75)
x, y = r * np.cos(th), r * np.sin(th)
a2.plot(x, y, color=C_RED, lw=2.5)
for k in range(24):  # θ 를 15° 간격으로 바꾸며 그은 반지름
    tk = k * math.pi / 12
    rk = 1 - math.sin(tk)
    a2.plot([0, rk * math.cos(tk)], [0, rk * math.sin(tk)], color=C_GRAY, lw=0.7, alpha=0.6, zorder=1)
labs = [r"$\theta = 0$", r"$\theta = \tfrac{\pi}{2}$", r"$\theta = \pi$", r"$\theta = \tfrac{3\pi}{2}$"]
offs = [(0.08, 0.12, "left", "bottom"), (0.0, 0.42, "center", "bottom"),
        (-0.08, 0.12, "right", "bottom"), (0.0, -0.14, "center", "top")]
a2.set_ylim(-2.55, 1.15)
for i, (tm, lab) in enumerate(marks):
    rm = 1 - math.sin(tm)
    xm, ym = rm * math.cos(tm), rm * math.sin(tm)
    a2.plot(xm, ym, "o", color=C_BLUE, ms=7, zorder=5)
    dx, dy, ha, va = offs[i]
    a2.text(xm + dx, ym + dy, labs[i], fontsize=13, color=C_BLUE, ha=ha, va=va,
            bbox=dict(facecolor="white", edgecolor="none", pad=1))
save(fig, out(3))

# ── 그림 4: r 을 2 배 하면 곡선이 2 배로 커진다 ──
fig, ax = plt.subplots(figsize=(7.4, 6.4))
plain(ax, 4.4)
ax.set_xlim(-3.6, 3.6)
ax.set_ylim(-4.4, 1.4)
title(ax, r"$r$ 를 $2$ 배 하면 원점 중심으로 $2$ 배 확대")
r1 = 1 - np.sin(th)
ax.plot(r1 * np.cos(th), r1 * np.sin(th), color=C_RED, lw=2.5, label=r"$r = 1 - \sin\theta$")
ax.plot(2 * r1 * np.cos(th), 2 * r1 * np.sin(th), color=C_BLUE, lw=2.5, label=r"$r = 2(1 - \sin\theta)$")
for tk in (math.radians(200), math.radians(250), math.radians(320)):
    rk = 1 - math.sin(tk)
    ax.annotate("", xy=(2 * rk * math.cos(tk), 2 * rk * math.sin(tk)), xytext=(rk * math.cos(tk), rk * math.sin(tk)),
                arrowprops=dict(arrowstyle="-|>", color=C_GRAY, lw=1.3))
    ax.plot([0, rk * math.cos(tk)], [0, rk * math.sin(tk)], color=C_GRAY, lw=1, ls="--")
ax.plot(0, 0, "o", color=C_BLACK, ms=6)
ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.08), ncol=2, frameon=False, fontsize=13)
save(fig, out(4))

# ── 그림 5: 인터넷에 도는 하트 곡선 네 가지 ──
fig, axs = plt.subplots(2, 2, figsize=(10, 10.4))
circ = (np.cos(th), np.sin(th))

# (가) (x^2+y^2-1)^3 - x^2 y^3 = 0
ax = axs[0, 0]
plain(ax, 1.5)
g = np.linspace(-1.5, 1.5, 1500)
X, Y = np.meshgrid(g, g)
F = (X ** 2 + Y ** 2 - 1) ** 3 - X ** 2 * Y ** 3
ax.plot(*circ, color=C_GRAY, lw=1.4, ls="--")
ax.contour(X, Y, F, levels=[0], colors=[C_RED], linewidths=2.5)
ax.set_title(r"(가) $(x^2+y^2-1)^3 - x^2y^3 = 0$", fontsize=14, color=C_TEXT)

# (나) x^2 + (y - x^{2/3})^2 = 1
ax = axs[0, 1]
plain(ax, 1.5)
ax.set_ylim(-1.3, 1.7)
ax.plot(*circ, color=C_GRAY, lw=1.4, ls="--")
xs = np.sin(th)  # x = sin t, y = cbrt(x^2) + cos t 로 한 바퀴
ys = np.cbrt(xs ** 2) + np.cos(th)
ax.plot(xs, ys, color=C_RED, lw=2.5)
xx = np.linspace(-1, 1, 400)
ax.plot(xx, np.cbrt(xx ** 2), color=C_BLUE, lw=1.6)
ax.set_title(r"(나) $x^2 + \left(y - \sqrt[3]{x^2}\right)^2 = 1$", fontsize=14, color=C_TEXT)

# (다) 매개변수
ax = axs[1, 0]
plain(ax, 18)
pt = np.linspace(0, 2 * np.pi, 1200)
px_ = 16 * np.sin(pt) ** 3
py_ = 13 * np.cos(pt) - 5 * np.cos(2 * pt) - 2 * np.cos(3 * pt) - np.cos(4 * pt)
ax.plot(px_, py_, color=C_RED, lw=2.5)
ax.plot(0, 5, "o", color=C_BLUE, ms=6)
ax.plot(0, -17, "o", color=C_BLUE, ms=6)
ax.text(0.8, 5.6, r"$t=0$", fontsize=12, color=C_BLUE)
ax.text(1.2, -17, r"$t=\pi$", fontsize=12, color=C_BLUE, va="center")
ax.set_title(r"(다) $x = 16\sin^3 t,\ y = 13\cos t - 5\cos 2t - 2\cos 3t - \cos 4t$", fontsize=11.5, color=C_TEXT)

# (라) 극좌표 하트
ax = axs[1, 1]
plain(ax, 4.3)
ax.set_ylim(-4.3, 2.6)
pr = np.sin(th) * np.sqrt(np.abs(np.cos(th))) / (np.sin(th) + 1.4) - 2 * np.sin(th) + 2
ax.plot(pr * np.cos(th), pr * np.sin(th), color=C_RED, lw=2.5)
c1 = 1 - np.sin(th)
ax.plot(2 * c1 * np.cos(th), 2 * c1 * np.sin(th), color=C_GRAY, lw=1.4, ls="--")
ax.set_title(r"(라) $r = 2 - 2\sin\theta + \frac{\sin\theta\sqrt{|\cos\theta|}}{\sin\theta + 1.4}$", fontsize=13, color=C_TEXT)
fig.subplots_adjust(hspace=0.22, wspace=0.08)
save(fig, out(5))
