"""160 삼각함수로 정확히 쓸 수 있는 각 — 그림 1~6 (matplotlib, mplstyle)
사용: python 160_exact_trig.py <출력 폴더>
"""
import sys, os, math
from mplstyle import *
import numpy as np
from matplotlib.patches import Arc, FancyArrowPatch, FancyBboxPatch, Polygon

outdir = sys.argv[1]
FIGSIZE = (9.3, 5.4)
D = math.pi / 180


def out(n):
    return os.path.join(outdir, f"fig-{n:03d}.png")


def clean(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def angle_arc(ax, c, r, a1, a2, color, lw=1.8):
    ax.add_patch(Arc(c, 2 * r, 2 * r, theta1=a1, theta2=a2, color=color, lw=lw))


def right_mark(ax, p, u, v, size, color=C_BLACK):
    """p 에서 단위벡터 u, v 방향의 직각 표시."""
    p, u, v = np.array(p), np.array(u), np.array(v)
    pts = [p + size * u, p + size * (u + v), p + size * v]
    ax.plot([q[0] for q in pts], [q[1] for q in pts], color=color, lw=1)


# ───────── 그림 1: 30°·60°, 45° 직각삼각형 ─────────
fig, axes = plt.subplots(1, 2, figsize=FIGSIZE)
title(axes[0], r"출발점: $30^\circ$, $45^\circ$, $60^\circ$")
s3 = math.sqrt(3) / 2
# 왼쪽: 빗변 1, 30-60-90
ax = axes[0]
O, A, B = (0, 0), (s3, 0), (s3, 0.5)
ax.add_patch(Polygon([O, A, B], closed=True, fill=True, facecolor=C_BLUE, alpha=0.12, edgecolor=C_BLUE, lw=2))
right_mark(ax, A, (-1, 0), (0, 1), 0.05)
angle_arc(ax, O, 0.22, 0, 30, C_RED)
ax.text(0.26, 0.06, r"$30^\circ$", color=C_RED, fontsize=13, va="center")
angle_arc(ax, B, 0.13, 210, 270, C_RED)
ax.text(s3 - 0.1, 0.27, r"$60^\circ$", color=C_RED, fontsize=13, ha="center")
ax.text(s3 / 2 - 0.05, 0.3, r"$1$", fontsize=14, ha="center")
ax.text(s3 / 2, -0.07, r"$\frac{\sqrt3}{2}$", fontsize=15, ha="center", va="top")
ax.text(s3 + 0.04, 0.25, r"$\frac12$", fontsize=15, ha="left", va="center")
ax.text(0.45, -0.3, "정삼각형의 반쪽", fontsize=13, ha="center", color=C_TEXT)
ax.set_xlim(-0.1, 1.05)
ax.set_ylim(-0.38, 0.75)
ax.set_aspect("equal")
ax.axis("off")
# 오른쪽: 빗변 1, 45-45-90
ax = axes[1]
h = math.sqrt(2) / 2
O, A, B = (0, 0), (h, 0), (h, h)
ax.add_patch(Polygon([O, A, B], closed=True, fill=True, facecolor=C_GREEN, alpha=0.12, edgecolor=C_GREEN, lw=2))
right_mark(ax, A, (-1, 0), (0, 1), 0.05)
angle_arc(ax, O, 0.2, 0, 45, C_RED)
ax.text(0.23, 0.08, r"$45^\circ$", color=C_RED, fontsize=13, va="center")
ax.text(h / 2 - 0.07, h / 2 + 0.06, r"$1$", fontsize=14, ha="center")
ax.text(h / 2, -0.07, r"$\frac{\sqrt2}{2}$", fontsize=15, ha="center", va="top")
ax.text(h + 0.04, h / 2, r"$\frac{\sqrt2}{2}$", fontsize=15, ha="left", va="center")
ax.text(0.4, -0.3, "정사각형의 반쪽", fontsize=13, ha="center", color=C_TEXT)
ax.set_xlim(-0.1, 1.05)
ax.set_ylim(-0.38, 0.85)
ax.set_aspect("equal")
ax.axis("off")
save(fig, out(1))

# ───────── 그림 2: 정오각형과 18° ─────────
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"정오각형 속의 $36^\circ$, $72^\circ$, $18^\circ$")
R = 1.0
names = "ABCDE"
P = {}
for i, nme in enumerate(names):
    a = (90 - 72 * i) * D  # A 맨 위, 시계 방향
    P[nme] = np.array([R * math.cos(a), R * math.sin(a)])
pent = [P[n] for n in names]
ax.add_patch(Polygon(pent, closed=True, fill=False, edgecolor=C_BLACK, lw=1.8))
ax.add_patch(Polygon([P["A"], P["C"], P["D"]], closed=True, facecolor=C_BLUE, alpha=0.12, edgecolor=C_BLUE, lw=2.2))
M = (P["C"] + P["D"]) / 2
ax.plot([P["A"][0], M[0]], [P["A"][1], M[1]], color=C_GRAY, lw=1.4, ls="--")
right_mark(ax, M, (1, 0), (0, 1), 0.06)
off = {"A": (0, 0.1), "B": (0.1, 0.02), "C": (0.08, -0.08), "D": (-0.08, -0.08), "E": (-0.1, 0.02)}
for n in names:
    ax.text(P[n][0] + off[n][0], P[n][1] + off[n][1], rf"${n}$", fontsize=14, ha="center", va="center")
ax.text(M[0], M[1] - 0.1, r"$M$", fontsize=14, ha="center", va="center")
# A 의 18° (오른쪽 반)
angle_arc(ax, P["A"], 0.42, 270, 288, C_RED, lw=2.2)
ax.text(P["A"][0] + 0.07, P["A"][1] - 0.53, r"$18^\circ$", color=C_RED, fontsize=13, ha="left")
angle_arc(ax, P["A"], 0.28, 252, 288, C_ORANGE, lw=1.6)
ax.text(P["A"][0] - 0.2, P["A"][1] - 0.28, r"$36^\circ$", color=C_ORANGE, fontsize=12, ha="right")
# C 의 72°
v1 = P["D"] - P["C"]
v2 = P["A"] - P["C"]
a1 = math.degrees(math.atan2(v1[1], v1[0]))
a2 = math.degrees(math.atan2(v2[1], v2[0]))
angle_arc(ax, P["C"], 0.2, min(a1, a2), max(a1, a2), C_ORANGE, lw=1.6)
ax.text(P["C"][0] - 0.3, P["C"][1] + 0.13, r"$72^\circ$", color=C_ORANGE, fontsize=12, ha="center")
# 길이 표시
mid = (P["A"] + P["C"]) / 2
ax.text(mid[0] + 0.1, mid[1] + 0.05, r"$d$", fontsize=15, color=C_BLUE, ha="left")
ax.text((M[0] + P["C"][0]) / 2, M[1] - 0.12, r"$\frac{s}{2}$", fontsize=15, color=C_BLUE, ha="center", va="center")
# 오른쪽 설명
ax.text(1.45, 0.45, r"$\sin 18^\circ = \cos 72^\circ = \dfrac{CM}{AC} = \dfrac{s/2}{d}$", fontsize=14, ha="left", color=C_TEXT)
ax.text(1.45, 0.0, r"$\dfrac{d}{s} = \varphi$ (황금비) 이므로", fontsize=14, ha="left", color=C_TEXT)
ax.text(1.45, -0.45, r"$\sin 18^\circ = \dfrac{1}{2\varphi} = \dfrac{\sqrt5 - 1}{4}$", fontsize=14, ha="left", color=C_RED)
ax.set_xlim(-1.25, 3.7)
ax.set_ylim(-1.05, 1.2)
ax.set_aspect("equal")
ax.axis("off")
save(fig, out(2))

# ───────── 그림 3: 각을 만들어 가는 흐름 ─────────
fig, ax = plt.subplots(figsize=(10.5, 5.4))
title(ax, r"정확히 쓸 수 있는 각을 넓혀 가는 길")
ax.axis("off")


def box(x, y, text, color, w=1.5, h=0.62, fs=15):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.04,rounding_size=0.12",
                                facecolor="white", edgecolor=color, lw=2))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=color)


def arrow(p, q, color=C_BLACK, text=None, tpos=None, fs=12, rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=16, color=color, lw=1.6,
                                 connectionstyle=f"arc3,rad={rad}"))
    if text:
        ax.text(tpos[0], tpos[1], text, ha="center", va="center", fontsize=fs, color=color)


box(0.9, 3.0, r"$30^\circ$", C_BLUE)
box(0.9, 2.1, r"$45^\circ$", C_BLUE)
box(0.9, 1.2, r"$60^\circ$", C_BLUE)
ax.text(0.9, 3.65, "삼각형", fontsize=12, ha="center", color=C_BLUE)
box(0.9, -0.1, r"$18^\circ$", C_ORANGE)
ax.text(0.9, -0.75, "정오각형", fontsize=12, ha="center", color=C_ORANGE)
box(3.6, 2.55, r"$15^\circ$", C_GREEN)
box(6.1, 1.2, r"$3^\circ$", C_RED)
box(8.9, 1.2, r"$3^\circ$ 의 배수" "\n" r"$31$ 개", C_PURPLE, w=1.9, h=1.0)
arrow((1.68, 2.95), (2.82, 2.65), C_GREEN)
arrow((1.68, 2.12), (2.82, 2.45), C_GREEN)
ax.text(2.25, 3.2, r"$45^\circ - 30^\circ$", fontsize=12, ha="center", color=C_GREEN)
arrow((4.25, 2.3), (5.5, 1.45), C_RED)
arrow((1.68, -0.05), (5.35, 1.05), C_RED)
ax.text(4.25, 0.15, r"$18^\circ - 15^\circ$", fontsize=12, ha="center", color=C_RED)
arrow((6.88, 1.2), (7.9, 1.2), C_PURPLE)
ax.text(7.2, 2.0, r"$3^\circ$ 씩 더하기", fontsize=12, ha="center", color=C_PURPLE)
# 1° 는 막힘
box(8.9, -0.35, r"$1^\circ$", C_GRAY)
ax.add_patch(FancyArrowPatch((6.5, 0.85), (8.1, -0.3), arrowstyle="-|>", mutation_scale=16, color=C_GRAY, lw=1.4, ls="--"))
ax.text(7.05, -0.2, r"$\div 3$", fontsize=12, ha="center", color=C_GRAY)
ax.plot([7.25, 7.55], [0.45, 0.15], color=C_RED, lw=2.5)
ax.plot([7.25, 7.55], [0.15, 0.45], color=C_RED, lw=2.5)
ax.text(8.9, -0.95, "실수 거듭제곱근으로는 불가능", fontsize=11, ha="center", color=C_GRAY)
ax.set_xlim(-0.1, 10.5)
ax.set_ylim(-1.2, 3.9)
ax.set_aspect("equal")
save(fig, out(3))

# ───────── 그림 4: 0°~90° 의 정수 각 ─────────
fig, ax = plt.subplots(figsize=(10.5, 3.2))
title(ax, r"$0^\circ \sim 90^\circ$ 의 정수 각 가운데 정확히 쓸 수 있는 각")
ax.axis("off")
ax.plot([0, 90], [0, 0], color=C_BLACK, lw=1.2)
for n in range(91):
    if n % 3 == 0:
        ax.plot(n, 0, "o", color=C_BLUE, ms=7, zorder=3)
    else:
        ax.plot([n, n], [-0.18, 0.18], color=C_GRAY, lw=1)
for n in [0, 3, 15, 18, 30, 36, 45, 54, 60, 72, 75, 90]:
    ax.text(n, 0.45, rf"${n}^\circ$", fontsize=12, ha="center", va="center", color=C_BLUE)
ax.plot(1, 0, "o", color=C_RED, ms=6, zorder=4)
ax.annotate(r"$1^\circ$", xy=(1, -0.1), xytext=(1, -0.85), fontsize=12, color=C_RED, ha="center",
            arrowprops=dict(arrowstyle="-", color=C_RED, lw=1))
ax.plot([], [], "o", color=C_BLUE, ms=7, label=r"$3^\circ$ 의 배수 ($31$ 개): 실수 거듭제곱근으로 쓸 수 있음")
ax.plot([], [], color=C_GRAY, lw=1.5, label=r"나머지 정수 각 ($60$ 개): 쓸 수 없음")
ax.legend(loc="lower center", bbox_to_anchor=(0.55, -0.05), ncol=1, fontsize=12, frameon=False)
ax.set_xlim(-3, 93)
ax.set_ylim(-2.2, 0.8)
save(fig, out(4))

# ───────── 그림 5: cos 1° 의 삼차방정식 ─────────
c3 = math.cos(3 * D)
roots = [math.cos(k * D) for k in (1, 121, 241)]
fig, (ax, ins) = plt.subplots(1, 2, figsize=(10.5, 5.2), gridspec_kw={"width_ratios": [1.7, 1]})
title(ax, r"$4x^3 - 3x = \cos 3^\circ$ 의 실근 세 개")
x = np.linspace(-1.12, 1.12, 600)
ax.plot(x, 4 * x ** 3 - 3 * x, color=C_BLUE, lw=2.2, label=r"$y = 4x^3 - 3x$")
ax.axhline(c3, color=C_ORANGE, lw=1.8, label=r"$y = \cos 3^\circ \approx 0.9986$")
for r in roots:
    ax.plot(r, c3, "o", color=C_RED, ms=7, zorder=4)
ax.annotate(r"$\cos 1^\circ$", xy=(roots[0], c3), xytext=(0.62, 1.6), fontsize=13, color=C_RED,
            arrowprops=dict(arrowstyle="-", color=C_RED, lw=1))
ax.annotate(r"$\cos 121^\circ$", xy=(roots[1], c3), xytext=(-1.1, 1.6), fontsize=13, color=C_RED,
            arrowprops=dict(arrowstyle="-", color=C_RED, lw=1))
ax.annotate(r"$\cos 241^\circ$", xy=(roots[2], c3), xytext=(-0.3, 1.6), fontsize=13, color=C_RED,
            arrowprops=dict(arrowstyle="-", color=C_RED, lw=1))
ax.axhline(0, color=C_BLACK, lw=0.8)
ax.axvline(0, color=C_BLACK, lw=0.8)
ax.set_xlim(-1.15, 1.15)
ax.set_ylim(-2.0, 2.0)
ax.set_xticks([-1, -0.5, 0, 0.5, 1], [r"$-1$", r"$-\frac12$", r"$0$", r"$\frac12$", r"$1$"])
ax.set_yticks([-1, 0, 1], [r"$-1$", r"$0$", r"$1$"])
ax.grid(True, color=C_GRID, lw=0.8)
ax.legend(loc="lower right", fontsize=12, frameon=False)
clean(ax)
# 오른쪽: x = -1/2 근처 확대
xi = np.linspace(-0.535, -0.465, 300)
ins.plot(xi, 4 * xi ** 3 - 3 * xi, color=C_BLUE, lw=2.2)
ins.axhline(c3, color=C_ORANGE, lw=1.8)
ins.axhline(1, color=C_GRAY, lw=1, ls=":")
for r, lab, dx in [(roots[1], r"$\cos 121^\circ$", -0.004), (roots[2], r"$\cos 241^\circ$", 0.004)]:
    ins.plot(r, c3, "o", color=C_RED, ms=7)
    ins.text(r + dx, c3 - 0.0006, lab, fontsize=12, color=C_RED, ha="right" if dx < 0 else "left", va="top")
ins.set_xlim(-0.535, -0.465)
ins.set_ylim(0.9955, 1.0008)
ins.set_xticks([-0.52, -0.5, -0.48], [r"$-0.52$", r"$-0.5$", r"$-0.48$"])
ins.set_yticks([0.997, 0.9986, 1], [r"$0.997$", r"$0.9986$", r"$1$"])
ins.set_title(r"$x = -1/2$ 근처를 확대", fontsize=12, color=C_TEXT, loc="left")
ins.grid(True, color=C_GRID, lw=0.8)
clean(ins)
fig.subplots_adjust(wspace=0.3)
save(fig, out(5))

# ───────── 그림 6: 정17각형 ─────────
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"정 $17$ 각형과 $\cos(2\pi/17)$")
ax.set_aspect("equal")
ax.axis("off")
t = np.linspace(0, 2 * math.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=C_GRAY, lw=1)
ax.plot([-1.2, 1.25], [0, 0], color=C_BLACK, lw=0.8)
ax.plot([0, 0], [-1.2, 1.2], color=C_BLACK, lw=0.8)
V = [(math.cos(2 * math.pi * k / 17), math.sin(2 * math.pi * k / 17)) for k in range(17)]
ax.add_patch(Polygon(V, closed=True, fill=False, edgecolor=C_BLUE, lw=2))
for v in V:
    ax.plot(*v, "o", color=C_BLUE, ms=5)
th = 2 * math.pi / 17
cx, sy = V[1]
ax.plot([0, cx], [0, sy], color=C_GREEN, lw=1.6)
ax.plot([0, 1], [0, 0], color=C_GREEN, lw=1.6)
ax.plot([cx, cx], [sy, 0], color=C_RED, lw=1.4, ls="--")
ax.plot(cx, 0, "o", color=C_RED, ms=7, zorder=4)
angle_arc(ax, (0, 0), 0.35, 0, math.degrees(th), C_GREEN)
ax.text(0.38, 0.13, r"$2\pi/17$", fontsize=12, color=C_GREEN, va="center")
ax.annotate(r"$\cos(2\pi/17) \approx 0.9325$", xy=(cx, -0.02), xytext=(1.3, -0.95), fontsize=13, color=C_RED,
            arrowprops=dict(arrowstyle="-", color=C_RED, lw=1))
ax.text(1.55, 0.75, r"$\cos\dfrac{2\pi}{17} = -\dfrac{1}{16} + \dfrac{\sqrt{17}}{16} + \dfrac{\sqrt{34 - 2\sqrt{17}}}{16}$",
        fontsize=13, ha="left", va="center", color=C_TEXT)
ax.text(1.75, 0.2, r"$+\dfrac{1}{8}\sqrt{17 + 3\sqrt{17} - \sqrt{34 - 2\sqrt{17}} - 2\sqrt{34 + 2\sqrt{17}}}$",
        fontsize=13, ha="left", va="center", color=C_TEXT)
ax.text(1.55, -0.35, "제곱근만 쓰므로 자와 컴퍼스로 작도할 수 있다", fontsize=12, ha="left", va="center", color=C_BLUE)
ax.set_xlim(-1.2, 5.9)
ax.set_ylim(-1.15, 1.15)
save(fig, out(6))
