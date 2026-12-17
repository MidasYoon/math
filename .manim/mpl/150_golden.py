"""150 황금비와 피보나치 — 그림 1~4 (matplotlib)
사용: python 150_golden.py <출력 폴더>
"""
import sys, os, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, Arc

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "cm"

outdir = sys.argv[1]
os.makedirs(outdir, exist_ok=True)
ORANGE, GREEN, BLUE, PURPLE, BLACK, RED, GRAY = "#e8710a", "#1e8e3e", "#1a73e8", "#8e44c8", "#1a1a1a", "#d93025", "#808080"
TXT = "#333333"
PHI = (1 + 5 ** 0.5) / 2


def title(ax, t):
    ax.set_title(t, fontsize=14, fontweight="bold", loc="left", color=TXT, pad=12)


def save(fig, n):
    fig.savefig(os.path.join(outdir, f"fig-{n:03d}.png"), bbox_inches="tight", facecolor="white")
    plt.close(fig)


# 그림 1: 선분 나누기 + 황금 직사각형
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
ax.set_aspect("equal")
ax.axis("off")
title(ax, "황금비로 나눈 선분과 황금 직사각형")
y0 = 2.0
ax.plot([0, PHI], [y0, y0], color=BLUE, lw=5, solid_capstyle="butt")
ax.plot([PHI, PHI + 1], [y0, y0], color=ORANGE, lw=5, solid_capstyle="butt")
for x in [0, PHI, PHI + 1]:
    ax.plot([x, x], [y0 - 0.07, y0 + 0.07], color=BLACK, lw=1.5)
ax.text(PHI / 2, y0 + 0.12, r"$\varphi$", color=BLUE, ha="center", fontsize=15)
ax.text(PHI + 0.5, y0 + 0.12, r"$1$", color=ORANGE, ha="center", fontsize=15)
ax.annotate("", (0, y0 - 0.2), (PHI + 1, y0 - 0.2), arrowprops=dict(arrowstyle="<->", color=GRAY))
ax.text((PHI + 1) / 2, y0 - 0.38, r"$\varphi + 1$", color=GRAY, ha="center", va="center", fontsize=13)
ax.text(PHI + 1.25, y0, r"$(\varphi+1) : \varphi \;=\; \varphi : 1$", fontsize=14, va="center", color=TXT)
# 직사각형
ax.add_patch(Rectangle((0, 0), 1, 1, facecolor=BLUE, alpha=0.25, edgecolor=BLUE, lw=2))
ax.add_patch(Rectangle((1, 0), PHI - 1, 1, facecolor=ORANGE, alpha=0.3, edgecolor=ORANGE, lw=2))
ax.add_patch(Rectangle((0, 0), PHI, 1, fill=False, edgecolor=BLACK, lw=2))
ax.text(0.5, 0.5, "정사각형\n$1 \\times 1$", ha="center", va="center", fontsize=12, color=BLUE)
ax.text(1 + (PHI - 1) / 2, 0.5, r"$\frac{1}{\varphi}$", ha="center", va="center", fontsize=15, color=ORANGE)
ax.text(1 + (PHI - 1) / 2, -0.1, r"$\varphi - 1$", ha="center", va="top", fontsize=12, color=ORANGE)
ax.text(PHI / 2, 1.06, r"가로 $\varphi$", ha="center", va="bottom", fontsize=12, color=TXT)
ax.text(-0.06, 0.5, r"세로 $1$", ha="right", va="center", fontsize=12, color=TXT)
ax.text(PHI + 0.25, 0.5, "남은 주황 직사각형도\n가로 : 세로 $= \\varphi : 1$", fontsize=12, va="center", color=ORANGE)
ax.set_xlim(-0.6, 4.6)
ax.set_ylim(-0.5, 2.5)
save(fig, 1)

# 그림 2: 정오각형과 36-72-72 삼각형
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
ax.set_aspect("equal")
ax.axis("off")
title(ax, "정오각형의 대각선 : 한 변 = 황금비")
ang = [math.radians(90 + 72 * k) for k in range(5)]  # A 위, 반시계로 B, C, D, E
P = {n: (math.cos(a), math.sin(a)) for n, a in zip("ABCDE", ang)}
# 시계 방향 이름으로: A(위) B(왼위) C(왼아래) D(오른아래) E(오른위)
ax.add_patch(Polygon([P[k] for k in "ABCDE"], closed=True, fill=False, edgecolor=BLACK, lw=2))
A, C, D = np.array(P["A"]), np.array(P["C"]), np.array(P["D"])
ax.add_patch(Polygon([A, C, D], closed=True, facecolor=BLUE, alpha=0.15, edgecolor=BLUE, lw=2.2))
# C 의 각 이등분선과 AD 의 교점 F: AF = s
s = np.linalg.norm(C - D)
d = np.linalg.norm(A - D)
F = A + (D - A) * (s / d)
ax.plot([C[0], F[0]], [C[1], F[1]], color=GREEN, lw=2.2)
for n, p in P.items():
    off = np.array(p) * 0.12
    ax.text(p[0] + off[0], p[1] + off[1], f"${n}$", ha="center", va="center", fontsize=15)
ax.plot(*F, "o", color=GREEN, ms=6)
ax.text(F[0] + 0.09, F[1] + 0.02, "$F$", color=GREEN, fontsize=15, va="center")
ax.text(*(A + np.array([0, -0.28])), r"$36^\circ$", ha="center", fontsize=12, color=BLUE)
ax.text(*(C + np.array([0.22, 0.08])), r"$36^\circ$", fontsize=11, color=GREEN)
ax.text(*(C + np.array([0.3, -0.07])), r"$36^\circ$", fontsize=11, color=GREEN)
ax.text(*(D + np.array([-0.3, 0.1])), r"$72^\circ$", fontsize=12, color=BLUE)
ax.text((C[0] + D[0]) / 2, C[1] - 0.15, "$s$", ha="center", fontsize=15, color=BLUE)
mid = (A + C) / 2
ax.text(mid[0] - 0.12, mid[1], "$d$", ha="right", fontsize=15, color=BLUE)
m1 = (A + F) / 2
ax.text(m1[0] + 0.08, m1[1] + 0.05, "$s$", fontsize=14, color=GREEN)
m2 = (F + D) / 2
ax.text(m2[0] + 0.08, m2[1] + 0.03, "$d-s$", fontsize=14, color=GREEN)
ax.text(1.55, 0.35, r"$\triangle ACD \sim \triangle CDF$", fontsize=14, color=TXT)
ax.text(1.55, -0.05, r"$\dfrac{d}{s} = \dfrac{s}{d-s}$", fontsize=15, color=TXT)
ax.text(1.55, -0.5, r"$\dfrac{d}{s} = \varphi = 1.618\cdots$", fontsize=15, color=BLUE)
ax.set_xlim(-1.5, 3.4)
ax.set_ylim(-1.15, 1.25)
save(fig, 2)

# 그림 3: 이웃한 피보나치 수의 비
F_ = [1, 1]
while len(F_) < 16:
    F_.append(F_[-1] + F_[-2])
ns = np.arange(1, 15)
r = [F_[n] / F_[n - 1] for n in ns]
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
ax.axhline(PHI, color=RED, ls="--", lw=1.6, label=r"$\varphi = 1.6180\cdots$")
ax.plot(ns, r, color=BLUE, lw=1.2, alpha=0.5)
ax.plot(ns, r, "o", color=BLUE, ms=7, label=r"$F_{n+1} / F_n$")
for n, v, lab in [(1, r[0], "1/1"), (2, r[1], "2/1"), (3, r[2], "3/2"), (4, r[3], "5/3"), (5, r[4], "8/5"), (6, r[5], "13/8")]:
    ax.annotate(f"${lab}$", (n, v), textcoords="offset points", xytext=(8, 6 if v > PHI else -14), fontsize=11, color=TXT)
ax.set_xticks(ns)
ax.set_ylim(0.9, 2.1)
ax.set_xlabel("$n$", fontsize=12, color=TXT)
ax.grid(True, color="#e6e6e6", lw=0.8)
for sp in ax.spines.values():
    sp.set_color("#dddddd")
ax.tick_params(colors=TXT, labelsize=11, length=0)
title(ax, "이웃한 피보나치 수의 비는 위아래를 오가며 황금비에 다가감")
ax.legend(loc="upper right", frameon=False, fontsize=12)
save(fig, 3)

# 그림 4: 피보나치 정사각형과 나선
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
ax.set_aspect("equal")
ax.axis("off")
title(ax, "피보나치 정사각형을 이어 붙인 $13 \\times 21$ 직사각형")
# 정사각형 배치: 반시계로 돌며 붙임 (오른쪽 → 위 → 왼쪽 → 아래)
x0, y0, x1, y1 = 0, 0, 1, 1  # 현재 직사각형
squares = [(0, 0, 1, 0)]  # (x, y, size, 사분원 방향 index)
dirs = ["right", "up", "left", "down"]
fib = [1, 1, 2, 3, 5, 8, 13]
cols = [BLUE, ORANGE, GREEN, PURPLE, BLUE, ORANGE, GREEN]
for i, sz in enumerate(fib[1:], start=1):
    dname = dirs[(i - 1) % 4]
    if dname == "right":
        sq = (x1, y0, sz)
        x1 += sz
    elif dname == "up":
        sq = (x0, y1, sz)
        y1 += sz
    elif dname == "left":
        sq = (x0 - sz, y0, sz)
        x0 -= sz
    else:
        sq = (x0, y0 - sz, sz)
        y0 -= sz
    squares.append((sq[0], sq[1], sz, i))
for idx, (x, y, sz, i) in enumerate(squares):
    ax.add_patch(Rectangle((x, y), sz, sz, facecolor=cols[idx], alpha=0.18, edgecolor=BLACK, lw=1.5))
    if sz >= 2:
        ax.text(x + sz / 2, y + sz / 2, f"${sz}$", ha="center", va="center", fontsize=10 + sz, color=TXT)


def corners(x, y, sz):
    return [(x, y), (x + sz, y), (x + sz, y + sz), (x, y + sz)]


def chain(start):
    """각 정사각형에서 이전 끝점을 시작으로 반시계 90° 사분원이 정사각형 꼭짓점에 닿는 중심을 찾음."""
    arcs, cur = [], start
    for (x, y, sz, i) in squares:
        cs = corners(x, y, sz)
        found = None
        for c in cs:
            vx, vy = cur[0] - c[0], cur[1] - c[1]
            if abs(math.hypot(vx, vy) - sz) > 1e-9 or not (abs(vx) < 1e-9 or abs(vy) < 1e-9):
                continue
            end = (c[0] - vy, c[1] + vx)  # 반시계 90° 회전
            if any(abs(end[0] - q[0]) < 1e-9 and abs(end[1] - q[1]) < 1e-9 for q in cs):
                found = (c, math.atan2(vy, vx), end)
                break
        if not found:
            return None
        arcs.append((found[0], found[1], sz))
        cur = found[2]
    return arcs


arcs = None
for st in corners(*squares[0][:3]):
    arcs = chain(st)
    if arcs:
        break
path_x, path_y = [], []
for c, t0, sz in arcs:
    t = np.linspace(t0, t0 + math.pi / 2, 40)
    path_x += list(c[0] + sz * np.cos(t))
    path_y += list(c[1] + sz * np.sin(t))
ax.plot(path_x, path_y, color=RED, lw=2.2)
ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, edgecolor=BLACK, lw=2.5))
ax.text((x0 + x1) / 2, y0 - 0.6, f"가로 ${x1 - x0}$", ha="center", va="top", fontsize=12, color=TXT)
ax.text(x0 - 0.6, (y0 + y1) / 2, f"세로 ${y1 - y0}$", ha="right", va="center", fontsize=12, color=TXT)
ax.text(x1 + 1, (y0 + y1) / 2 + 2,
        "$1^2+1^2+2^2+3^2$\n$+5^2+8^2+13^2$\n$= 273 = 13 \\times 21$", fontsize=12, va="center", color=TXT)
ax.text(x1 + 1, (y0 + y1) / 2 - 3, r"$\frac{21}{13} = 1.615\cdots \approx \varphi$", fontsize=14, va="center", color=BLUE)
ax.set_xlim(x0 - 4, x1 + 9)
ax.set_ylim(y0 - 2, y1 + 1)
save(fig, 4)
