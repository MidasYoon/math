"""210 12음계는 왜 12개일까 — 그림 1~6 (matplotlib, mplstyle)
사용: python 210_twelve_tone.py <출력 폴더>
"""
import sys, os, math
from mplstyle import *
import numpy as np
from matplotlib.patches import Arc, FancyArrowPatch, Rectangle

outdir = sys.argv[1]
FIGSIZE = (9.3, 5.4)
L32 = math.log2(1.5)  # 5도 = 0.58496 옥타브


def out(n):
    return os.path.join(outdir, f"fig-{n:03d}.png")


def clean(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def cents(r):
    return 1200 * math.log2(r)


# 그림 1: 도·솔·미의 배음
fig, axes = plt.subplots(3, 1, figsize=FIGSIZE, sharex=True)
title(axes[0], "도·솔·미의 배음")
rows = [
    (1.0, C_BLUE, r"도 ($f$)", []),
    (1.5, C_ORANGE, r"솔 ($\frac{3}{2}f$)", [3, 6, 9, 12]),
    (1.25, C_GREEN, r"미 ($\frac{5}{4}f$)", [5, 10]),
]
XMAX = 12.6
for ax, (base, color, name, common) in zip(axes, rows):
    n = np.arange(1, int(XMAX / base) + 1)
    xs = base * n
    for c in common:
        for a2 in axes:
            a2.axvline(c, color=C_GRAY, lw=1.1, ls="--", zorder=0)
    ax.vlines(xs, 0, 1 / n ** 0.5, color=color, lw=4)
    ax.set_ylim(0, 1.12)
    ax.set_yticks([])
    ax.text(-0.02, 0.5, name, transform=ax.transAxes, ha="right", va="center", fontsize=13, color=color)
    clean(ax)
    ax.spines["left"].set_visible(False)
axes[-1].set_xlim(0, XMAX)
axes[-1].set_xticks(range(1, 13), [rf"${v}f$" for v in range(1, 13)])
axes[-1].set_xlabel("진동수", fontsize=13)
fig.subplots_adjust(left=0.14, hspace=0.25)
save(fig, out(1))

# 그림 2: 5도를 12번 쌓는 나선과 피타고라스 콤마
names = ["도", "솔", "레", "라", "미", "시", r"파$\sharp$", r"도$\sharp$", r"솔$\sharp$", r"레$\sharp$", r"라$\sharp$", r"미$\sharp$", r"시$\sharp$"]
fig, ax = plt.subplots(figsize=FIGSIZE)
ax.set_aspect("equal")
ax.axis("off")
title(ax, r"5도를 $12$ 번 쌓으면 생기는 피타고라스 콤마")


def pos(k):
    frac = (k * L32) % 1
    ang = math.pi / 2 - 2 * math.pi * frac  # 맨 위에서 시계 방향
    r = 1 + 0.045 * k
    return ang, r


# 평균율 자리 (회색 눈금)
for j in range(12):
    a = math.pi / 2 - 2 * math.pi * j / 12
    ax.plot([1.72 * math.cos(a), 1.82 * math.cos(a)], [1.72 * math.sin(a), 1.82 * math.sin(a)], color=C_GRAY, lw=2)
ax.add_patch(plt.Circle((0, 0), 1.77, fill=False, color=C_GRID, lw=1))
for k in range(13):
    a, r = pos(k)
    x, y = r * math.cos(a), r * math.sin(a)
    color = C_RED if k == 12 else C_BLUE
    ax.plot(x, y, "o", color=color, ms=9, zorder=3)
    lr = r - 0.2
    ax.text(lr * math.cos(a), lr * math.sin(a), names[k], ha="center", va="center", fontsize=12, color=color)
# 콤마 호
a0, _ = pos(0)
a12, r12 = pos(12)
ax.add_patch(Arc((0, 0), 2 * r12, 2 * r12, theta1=math.degrees(a12), theta2=math.degrees(a0), color=C_RED, lw=3))
ax.plot([0, r12 * math.cos(a0)], [0, r12 * math.sin(a0)], color=C_GRAY, lw=0.8, ls=":")
ax.text(0.22, 1.73, r"피타고라스 콤마" "\n" r"$23.46$ 센트", color=C_RED, fontsize=12, ha="left", va="center")
ax.set_xlim(-2.6, 2.6)
ax.set_ylim(-1.95, 2.0)
ax.plot([], [], "o", color=C_BLUE, ms=8, label=r"5도를 $0 \sim 11$ 번 쌓은 음")
ax.plot([], [], "o", color=C_RED, ms=8, label=r"$12$ 번째 (시$\sharp$)")
ax.plot([], [], color=C_GRAY, lw=2, label="평균율의 $12$ 음 자리")
ax.legend(loc="lower left", fontsize=11, frameon=False)
save(fig, out(2))

# 그림 3: 한 옥타브를 n 개로 나눌 때 5도의 오차
N = np.arange(1, 61)
err = np.array([1200 * abs(round(n * L32) / n - L32) for n in N])
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"한 옥타브를 $n$ 개로 나눌 때 5도의 오차")
ax.plot(N, err, "o", color=C_GRAY, ms=5)
best = 1e9
for n, e in zip(N, err):
    if e < best:
        best = e
        if n >= 5:
            ax.plot(n, e, "o", color=C_RED, ms=9, zorder=3)
            ax.text(n, e * 1.6, rf"${n}$", color=C_RED, fontsize=14, ha="center", va="bottom")
ax.set_yscale("log")
ax.set_ylim(0.03, 300)
ax.set_xlim(0, 61)
ax.set_xlabel(r"한 옥타브를 나눈 수 $n$", fontsize=13)
ax.set_ylabel("5도의 오차 (센트)", fontsize=13)
ax.grid(True, color=C_GRID, lw=0.8)
clean(ax)
save(fig, out(3))

# 그림 4: 순정과 비교한 피타고라스 음률·평균율
labels = ["완전5도", "완전4도", "장3도", "단3도", "장6도", "단6도"]
just = [3 / 2, 4 / 3, 5 / 4, 6 / 5, 5 / 3, 8 / 5]
pyth = [3 / 2, 4 / 3, 81 / 64, 32 / 27, 27 / 16, 128 / 81]
equal = [700, 500, 400, 300, 900, 800]
dp = [cents(p) - cents(j) for p, j in zip(pyth, just)]
de = [e - cents(j) for e, j in zip(equal, just)]
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, "가장 잘 어울리는 정수비(순정)와의 차이")
x = np.arange(len(labels))
w = 0.36
ax.bar(x - w / 2, dp, w, color=C_ORANGE, label="피타고라스 음률")
ax.bar(x + w / 2, de, w, color=C_BLUE, label="평균율")
for xi, v in zip(x - w / 2, dp):
    if abs(v) > 0.5:
        ax.text(xi, v + (1 if v > 0 else -1), rf"${v:+.1f}$", ha="center", va="bottom" if v > 0 else "top", fontsize=10, color=C_ORANGE)
for xi, v in zip(x + w / 2, de):
    ax.text(xi, v + (1 if v > 0 else -1), rf"${v:+.1f}$", ha="center", va="bottom" if v > 0 else "top", fontsize=10, color=C_BLUE)
ax.axhline(0, color=C_BLACK, lw=1)
ax.set_xticks(x, labels, fontsize=13)
ax.set_ylim(-28, 28)
ax.set_yticks([-20, -10, 0, 10, 20], [r"$-20$", r"$-10$", r"$0$", r"$10$", r"$20$"])
ax.set_ylabel("순정과의 차이 (센트)", fontsize=13)
ax.grid(True, axis="y", color=C_GRID, lw=0.8)
ax.set_axisbelow(True)
ax.legend(loc="upper left", fontsize=12, frameon=False)
clean(ax)
save(fig, out(4))

# 그림 5: 음정의 성질 — 반음 하나씩 이동
fig, ax = plt.subplots(figsize=FIGSIZE)
ax.set_aspect("equal")
ax.axis("off")
title(ax, "음정의 성질 (화살표 하나가 반음 하나)")
node = {
    "겹감": (-3.3, 0), "감": (-1.9, 0), "완전": (0, 1.1), "단": (-0.75, -1.1),
    "장": (0.75, -1.1), "증": (1.9, 0), "겹증": (3.3, 0),
}
krange = {
    "겹감": r"$k \le -13$", "감": r"$-12 \sim -6$", "완전": r"$-1 \sim 1$", "단": r"$-5 \sim -2$",
    "장": r"$2 \sim 5$", "증": r"$6 \sim 12$", "겹증": r"$k \ge 13$",
}
ncolor = {"겹감": C_PURPLE, "감": C_PURPLE, "완전": C_GRAY, "단": C_ORANGE, "장": C_BLUE, "증": C_RED, "겹증": C_RED}
for name, (x0, y0) in node.items():
    ax.text(x0, y0, name, ha="center", va="center", fontsize=18, color=ncolor[name],
            bbox=dict(facecolor="white", edgecolor=ncolor[name], boxstyle="round,pad=0.35", lw=1.5))
    dy = 0.55 if name == "완전" else -0.55
    if name in ("단", "장"):
        dy = -0.55
    ax.text(x0, y0 + dy, krange[name], ha="center", va="center", fontsize=11, color=C_GRAY)
ax.text(0, 2.05, r"$1$, $4$, $5$, $8$ 도", ha="center", fontsize=14, color=C_TEXT)
ax.text(0, -2.3, r"$2$, $3$, $6$, $7$ 도", ha="center", fontsize=14, color=C_TEXT)
for a, b in [("겹감", "감"), ("감", "완전"), ("완전", "증"), ("감", "단"), ("단", "장"), ("장", "증"), ("증", "겹증")]:
    (x1, y1), (x2, y2) = node[a], node[b]
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="<->", mutation_scale=16, color=C_BLACK, lw=1.3,
                                 shrinkA=24, shrinkB=24))
ax.text(4.1, -2.3, r"회색 글자: 5도를 쌓은 횟수 $k$", ha="right", fontsize=11, color=C_GRAY)
ax.set_xlim(-4.1, 4.1)
ax.set_ylim(-2.6, 2.4)
save(fig, out(5))

# 그림 6: 5도 직선 위의 음정 이름
LET = ["도", "레", "미", "파", "솔", "라", "시"]
QCOL = {"완전": C_GRAY, "장": C_BLUE, "단": C_ORANGE, "증": C_RED, "감": C_PURPLE, "겹증": C_RED, "겹감": C_PURPLE}


def quality(k):
    if -1 <= k <= 1:
        return "완전"
    if 2 <= k <= 5:
        return "장"
    if -5 <= k <= -2:
        return "단"
    if 6 <= k <= 12:
        return "증"
    if -12 <= k <= -6:
        return "감"
    return "겹증" if k > 0 else "겹감"


def note(k):
    idx = (4 * k) % 7
    acc = (k + 1) // 7
    s = LET[idx]
    if acc > 0:
        s += r"$" + r"\sharp" * acc + r"$"
    elif acc < 0:
        s += r"$" + r"\flat" * (-acc) + r"$"
    return s


KS = range(-13, 14)
fig, ax = plt.subplots(figsize=(12.4, 5.0))
ax.axis("off")
title(ax, r"5도 직선: 음정의 성질은 $k$ 의 구간으로 정해진다")
for k in KS:
    q = quality(k)
    c = QCOL[q]
    alpha = 0.18 if q.startswith("겹") else 0.32
    ax.add_patch(Rectangle((k - 0.5, -0.4), 1, 0.8, facecolor=c, alpha=alpha, lw=0))
    ax.text(k, 0, rf"${k}$", ha="center", va="center", fontsize=10, color=C_TEXT)
    ax.text(k, 0.75, note(k), ha="center", va="center", fontsize=10, color=C_TEXT)
    num = (4 * k) % 7 + 1
    if num == 1 and k != 0:
        num = 8 if k < 0 else 1
    ax.text(k, -0.75, q, ha="center", va="center", fontsize=9, color=c)
    ax.text(k, -1.12, rf"${num}$", ha="center", va="center", fontsize=10, color=c)
ax.text(-13.9, 0.75, "음", ha="right", va="center", fontsize=11, color=C_TEXT)
ax.text(-13.9, 0, r"$k$", ha="right", va="center", fontsize=12, color=C_TEXT)
ax.text(-13.9, -0.93, "음정", ha="right", va="center", fontsize=11, color=C_TEXT)
# 반음 = +7 화살표 (초록)
for a, b in [(-3, 4), (4, 11)]:
    ax.add_patch(FancyArrowPatch((a, 1.1), (b, 1.1), connectionstyle="arc3,rad=-0.35", arrowstyle="-|>",
                                 mutation_scale=16, color=C_GREEN, lw=2))
    ax.text((a + b) / 2, 2.0, r"$+7$ (반음 올림)", ha="center", va="center", fontsize=11, color=C_GREEN)
ax.text(-3, 1.25, "", fontsize=1)
ax.set_xlim(-14.6, 13.7)
ax.set_ylim(-1.5, 2.45)
save(fig, out(6))
