"""260 뷔퐁의 바늘과 큰 수의 법칙 — 그림 1~5 (matplotlib, mplstyle)
사용: python 260_buffon.py <출력 폴더>
"""
import sys, os, math, random
from mplstyle import *
import numpy as np
from matplotlib.patches import Arc

outdir = sys.argv[1]
FIGSIZE = (9.3, 5.4)


def out(n):
    return os.path.join(outdir, f"fig-{n:03d}.png")


def throw(rng):
    """바늘(l = d = 1) 하나를 던져 걸리면 True. 방향은 π 를 쓰지 않고 사분원 안의 점으로 뽑음 (본문 5절)."""
    x = rng.random() / 2
    while True:
        u, v = rng.random(), rng.random()
        r2 = u * u + v * v
        if 0 < r2 <= 1:
            break
    return x <= 0.5 * v / math.sqrt(r2)


# 그림 1: 평행선 위에 떨어뜨린 바늘 20개
rng = random.Random(4)
fig, ax = plt.subplots(figsize=FIGSIZE)
ax.set_aspect("equal")
ax.axis("off")
title(ax, r"평행선 위에 떨어뜨린 바늘 $20$ 개 ($l = d$)")
for k in range(5):
    ax.plot([-0.3, 8.3], [k, k], color=C_BLACK, lw=1.6)
hit = 0
for _ in range(20):
    while True:  # 끝점이 선에 닿을락 말락 한 바늘은 헷갈리므로 다시 뽑음
        cx, cy = rng.uniform(0.4, 7.6), rng.uniform(0.15, 3.85)
        a = rng.uniform(0, math.pi)
        dx, dy = 0.5 * math.cos(a), 0.5 * math.sin(a)
        y1, y2 = cy - dy, cy + dy
        if min(abs(y - round(y)) for y in (y1, y2)) > 0.06:
            break
    crosses = math.floor(y1) != math.floor(y2)
    hit += crosses
    ax.plot([cx - dx, cx + dx], [y1, y2], color=C_RED if crosses else C_BLUE, lw=3, solid_capstyle="round")
ax.plot([], [], color=C_RED, lw=3, label=rf"선에 걸린 바늘 (${hit}$ 개)")
ax.plot([], [], color=C_BLUE, lw=3, label=rf"걸리지 않은 바늘 (${20 - hit}$ 개)")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=2, frameon=False, fontsize=12)
save(fig, out(1))

# 그림 2: 바늘 하나를 x 와 θ 로 나타내기
L, X, TH = 1.0, 0.33, math.radians(35)
fig, ax = plt.subplots(figsize=FIGSIZE)
ax.set_aspect("equal")
ax.axis("off")
title(ax, r"바늘 하나를 두 수 $x$, $\theta$ 로 나타내기")
for yy in (0, 1):
    ax.plot([-1.1, 1.3], [yy, yy], color=C_BLACK, lw=1.6)
ax.text(-1.15, 0, "평행선", ha="right", va="center", fontsize=12, color=C_TEXT)
ax.text(-1.15, 1, "평행선", ha="right", va="center", fontsize=12, color=C_TEXT)
# 선 간격 d
ax.annotate("", xy=(1.22, 0), xytext=(1.22, 1), arrowprops=dict(arrowstyle="<->", color=C_GRAY, lw=1.2))
ax.text(1.27, 0.5, r"$d$", va="center", fontsize=15, color=C_GRAY)
cx, cy = 0.0, X
hx, hy = 0.5 * L * math.cos(TH), 0.5 * L * math.sin(TH)
ax.plot([cx - hx, cx + hx], [cy - hy, cy + hy], color=C_BLUE, lw=4, solid_capstyle="round", zorder=3)
ax.plot(cx, cy, "o", color=C_BLACK, ms=7, zorder=4)
# x: 가운데 점에서 아래 선까지 (초록)
ax.plot([cx, cx], [0, cy], color=C_GREEN, lw=2.5)
ax.text(cx + 0.03, cy / 2, r"$x$", color=C_GREEN, fontsize=17, va="center")
# (l/2) sin θ: 아래 끝점에서 가운데 높이까지 (주황)
ex, ey = cx - hx, cy - hy
ax.plot([ex, cx], [cy, cy], color=C_GRAY, lw=1, ls="--")
ax.plot([ex, ex], [ey, cy], color=C_ORANGE, lw=2.5)
ax.text(ex - 0.03, (ey + cy) / 2, r"$\frac{l}{2}\sin\theta$", color=C_ORANGE, fontsize=17, ha="right", va="center")
# 각 θ
ax.plot([ex, ex + 0.3], [ey, ey], color=C_GRAY, lw=1, ls="--")
ax.add_patch(Arc((ex, ey), 0.36, 0.36, theta1=0, theta2=math.degrees(TH), color=C_BLACK, lw=1.2))
ax.text(ex + 0.21, ey + 0.045, r"$\theta$", fontsize=15, color=C_BLACK)
# 바늘 절반 l/2
ax.text(cx + hx / 2 - 0.02, cy + hy / 2 + 0.06, r"$\frac{l}{2}$", fontsize=16, color=C_BLUE, ha="right")
ax.set_xlim(-1.6, 1.45)
ax.set_ylim(-0.12, 1.1)
ax.plot([], [], color=C_BLUE, lw=4, label="바늘")
ax.plot([], [], color=C_GREEN, lw=2.5, label=r"가운데 점에서 선까지의 거리 $x$")
ax.plot([], [], color=C_ORANGE, lw=2.5, label=r"바늘 절반의 세로 높이 $\frac{l}{2}\sin\theta$")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.0), ncol=3, frameon=False, fontsize=11)
save(fig, out(2))

# 그림 3: (θ, x) 직사각형과 사인 곡선 아래 넓이
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"바늘 하나는 직사각형 안의 점 하나 ($l = d$)")
th = np.linspace(0, math.pi / 2, 300)
ax.fill_between(th, 0, 0.5 * np.sin(th), color=C_ORANGE, alpha=0.28, lw=0)
ax.plot(th, 0.5 * np.sin(th), color=C_ORANGE, lw=2.5)
ax.text(0.62, 0.36, r"$x = \frac{l}{2}\sin\theta$", color=C_ORANGE, fontsize=16, ha="right", va="center")
ax.plot([0, math.pi / 2, math.pi / 2, 0, 0], [0, 0, 0.5, 0.5, 0], color=C_BLACK, lw=1.6)
ax.text(1.05, 0.17, r"걸림" "\n" r"$x \le \frac{l}{2}\sin\theta$", ha="center", va="center", fontsize=14, color=C_TEXT)
ax.text(0.45, 0.47, "걸리지 않음", ha="center", va="center", fontsize=14, color=C_TEXT)
ax.set_xticks([0, math.pi / 4, math.pi / 2], [r"$0$", r"$\frac{\pi}{4}$", r"$\frac{\pi}{2}$"])
ax.set_yticks([0, 0.25, 0.5], [r"$0$", r"$\frac{d}{4}$", r"$\frac{d}{2}$"])
ax.tick_params(labelsize=14)
ax.set_xlabel(r"바늘의 각 $\theta$", fontsize=13)
ax.set_ylabel(r"가운데 점에서 선까지 $x$", fontsize=13)
ax.set_xlim(-0.05, math.pi / 2 + 0.05)
ax.set_ylim(-0.02, 0.56)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, out(3))

# 그림 4: π 의 어림값 (본문 5절 표와 같은 실험, seed 2026)
rng = random.Random(2026)
N = 10 ** 6
ns, est = [], []
marks = set(np.unique(np.logspace(1, 6, 600).astype(int)))
hits = 0
for n in range(1, N + 1):
    hits += throw(rng)
    if n in marks:
        ns.append(n)
        est.append(2 * n / hits)
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"바늘을 던져 어림한 $\pi$")
ax.plot(ns, est, color=C_BLUE, lw=1.8, label=r"어림값 $\frac{2n}{k}$")
ax.axhline(math.pi, color=C_RED, lw=1.8, ls="--", label=r"$\pi = 3.14159\cdots$")
ax.set_xscale("log")
ax.set_xlim(10, N)
ax.set_ylim(2.6, 3.8)
ax.grid(True, color=C_GRID, lw=0.8)
ax.set_xlabel(r"던진 횟수 $n$", fontsize=13)
ax.set_ylabel(r"$\pi$ 의 어림값", fontsize=13)
ax.legend(loc="upper right", fontsize=13)
save(fig, out(4))

# 그림 5: 걸린 비율 — 실험 다섯 번과 ±2σ 깔때기
P = 2 / math.pi
N = 10 ** 4
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"걸린 비율은 $\frac{2}{\pi}$ 로 모인다 (실험 $5$ 번)")
marks = set(np.unique(np.logspace(0, 4, 400).astype(int)))
for seed in range(5):
    rng = random.Random(100 + seed)
    ns, fr, hits = [], [], 0
    for n in range(1, N + 1):
        hits += throw(rng)
        if n in marks:
            ns.append(n)
            fr.append(hits / n)
    ax.plot(ns, fr, color=C_GRAY, lw=1.2, alpha=0.9, label="실험 한 번" if seed == 0 else None)
nn = np.logspace(1, 4, 300)
band = 2 * np.sqrt(P * (1 - P) / nn)
ax.plot(nn, P + band, color=C_GREEN, lw=2, label=r"$\frac{2}{\pi} \pm 2\sqrt{\frac{p(1-p)}{n}}$")
ax.plot(nn, P - band, color=C_GREEN, lw=2)
ax.axhline(P, color=C_RED, lw=1.8, ls="--", label=r"$\frac{2}{\pi} \approx 0.6366$")
ax.set_xscale("log")
ax.set_xlim(10, N)
ax.set_ylim(0.3, 1.0)
ax.grid(True, color=C_GRID, lw=0.8)
ax.set_xlabel(r"던진 횟수 $n$", fontsize=13)
ax.set_ylabel(r"걸린 비율 $\frac{k}{n}$", fontsize=13)
ax.legend(loc="lower right", fontsize=12)
save(fig, out(5))
