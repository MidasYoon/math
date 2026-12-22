"""040 무게중심 좌표 — 그림 1~6 (matplotlib, mplstyle)
사용: python 040_barycentric.py <출력 폴더>
"""
import sys, os, math
from mplstyle import *
import numpy as np
from matplotlib.patches import Polygon, Circle

outdir = sys.argv[1]
FIGSIZE = (9.3, 5.4)


def out(n):
    return os.path.join(outdir, f"fig-{n:03d}.png")


def blank(ax):
    ax.set_aspect("equal")
    ax.axis("off")


def weight(ax, p, w, color, scale=0.13, fs=13):
    """무게 w 인 추 (넓이가 w 에 비례하는 원, 안에 숫자)."""
    r = scale * math.sqrt(w)
    ax.add_patch(Circle(p, r, facecolor=color, edgecolor="none", alpha=0.9, zorder=5))
    ax.text(p[0], p[1], rf"${w}$", color="white", ha="center", va="center", fontsize=fs, zorder=6)


def dot(ax, p, color=C_BLACK, ms=7, z=6):
    ax.plot(p[0], p[1], "o", color=color, ms=ms, zorder=z)


def label(ax, p, s, dx=0.0, dy=0.0, color=C_BLACK, fs=15, **kw):
    ax.text(p[0] + dx, p[1] + dy, s, color=color, fontsize=fs, ha="center", va="center", **kw)


# ── 그림 1: 두 점 지렛대 ─────────────────────────────
fig, ax = plt.subplots(figsize=FIGSIZE)
blank(ax)
title(ax, r"지렛대의 평형: 무거운 쪽으로 받침점이 다가간다")
A, B, P = np.array([0.0, 0.0]), np.array([3.0, 0.0]), np.array([1.0, 0.0])
ax.plot([A[0], B[0]], [0, 0], color=C_BLACK, lw=4, solid_capstyle="round", zorder=3)
# 받침점
ax.add_patch(Polygon([[1, -0.03], [0.82, -0.36], [1.18, -0.36]], closed=True, facecolor=C_RED, edgecolor="none", zorder=2))
ax.plot([0.6, 1.4], [-0.37, -0.37], color=C_GRAY, lw=1.5)
# 추를 매단 줄
for p, w, c in [(A, 2, C_BLUE), (B, 1, C_ORANGE)]:
    ax.plot([p[0], p[0]], [0, 0.42], color=C_GRAY, lw=1.2, zorder=1)
    weight(ax, (p[0], 0.42 + 0.13 * math.sqrt(w) * 1.6), w, c, scale=0.2, fs=16)
label(ax, A, r"$\mathrm{A}$", dy=-0.28)
label(ax, B, r"$\mathrm{B}$", dy=-0.28)
label(ax, P, r"$\mathrm{P}$", dx=0.0, dy=-0.58, color=C_RED)
# 거리
ax.annotate("", xy=(0, 0.18 * 0 - 0.75), xytext=(1, -0.75), arrowprops=dict(arrowstyle="<->", color=C_GRAY, lw=1.2))
ax.annotate("", xy=(1, -0.75), xytext=(3, -0.75), arrowprops=dict(arrowstyle="<->", color=C_GRAY, lw=1.2))
label(ax, (0.5, -0.92), r"$\overline{\mathrm{PA}} = 1$", fs=14, color=C_TEXT)
label(ax, (2.0, -0.92), r"$\overline{\mathrm{PB}} = 2$", fs=14, color=C_TEXT)
ax.text(3.55, 0.55, r"$\alpha = 2$,\ $\beta = 1$", fontsize=15, color=C_TEXT, va="center")
ax.text(3.55, 0.05, r"$2 \times 1 = 1 \times 2$", fontsize=15, color=C_TEXT, va="center")
ax.text(3.55, -0.45, r"$\mathrm{P} = \dfrac{2\mathrm{A} + 1\,\mathrm{B}}{2 + 1}$", fontsize=15, color=C_RED, va="center")
ax.set_xlim(-0.5, 5.6)
ax.set_ylim(-1.1, 1.05)
save(fig, out(1))

# 공통 삼각형 (그림 2~4): 무게 α = 2, β = 1, γ = 3
TA, TB, TC = np.array([1.2, 4.0]), np.array([0.0, 0.0]), np.array([5.0, 0.0])
al, be, ga = 2, 1, 3
TP = (al * TA + be * TB + ga * TC) / (al + be + ga)
TE = (be * TB + ga * TC) / (be + ga)


def tri(ax, lw=1.8):
    ax.add_patch(Polygon([TA, TB, TC], closed=True, fill=False, edgecolor=C_BLACK, lw=lw, zorder=3))


# ── 그림 2: 세 무게를 두 번의 지렛대로 ─────────────────
fig, ax = plt.subplots(figsize=FIGSIZE)
blank(ax)
title(ax, r"세 무게의 평형점은 지렛대를 두 번 써서 찾는다")
tri(ax)
ax.plot([TA[0], TE[0]], [TA[1], TE[1]], color=C_PURPLE, lw=1.8, ls="--", zorder=2)
weight(ax, TA + np.array([-0.38, 0.12]), al, C_BLUE, scale=0.2)
weight(ax, TB + np.array([-0.32, -0.12]), be, C_ORANGE, scale=0.2)
weight(ax, TC + np.array([0.4, -0.12]), ga, C_GREEN, scale=0.2)
weight(ax, TE + np.array([0.0, -0.55]), be + ga, C_PURPLE, scale=0.2)
dot(ax, TA); dot(ax, TB); dot(ax, TC)
dot(ax, TE, C_PURPLE)
dot(ax, TP, C_RED, ms=9)
label(ax, TA, r"$\mathrm{A}$", dx=0.12, dy=0.28)
label(ax, TB, r"$\mathrm{B}$", dx=-0.42, dy=0.25)
label(ax, TC, r"$\mathrm{C}$", dx=0.32, dy=0.32)
label(ax, TE, r"$\mathrm{E}$", dx=0.28, dy=0.22, color=C_PURPLE)
label(ax, TP, r"$\mathrm{P}$", dx=0.3, dy=0.12, color=C_RED)
# 비
label(ax, (TB + TE) / 2, r"$3$", dy=-0.28, fs=14, color=C_GRAY)
label(ax, (TE + TC) / 2, r"$1$", dy=-0.28, fs=14, color=C_GRAY)
label(ax, (TA + TP) / 2, r"$4$", dx=-0.22, dy=-0.05, fs=14, color=C_GRAY)
label(ax, (TP + TE) / 2, r"$2$", dx=-0.2, dy=-0.05, fs=14, color=C_GRAY)
ax.text(5.9, 3.5, r"\textbf{1단계}  $\mathrm{B}$, $\mathrm{C}$ 의 무게 $1$, $3$ 을", fontsize=13, color=C_TEXT)
ax.text(5.9, 3.0, r"$\overline{\mathrm{BE}} : \overline{\mathrm{EC}} = 3 : 1$ 인 점 $\mathrm{E}$ 에 모은다", fontsize=13, color=C_TEXT)
ax.text(5.9, 2.5, r"$\Rightarrow$ $\mathrm{E}$ 에 무게 $4$", fontsize=13, color=C_PURPLE)
ax.text(5.9, 1.6, r"\textbf{2단계}  $\mathrm{A}$ 의 무게 $2$ 와 $\mathrm{E}$ 의 무게 $4$ 를", fontsize=13, color=C_TEXT)
ax.text(5.9, 1.1, r"$\overline{\mathrm{AP}} : \overline{\mathrm{PE}} = 4 : 2$ 인 점 $\mathrm{P}$ 에 모은다", fontsize=13, color=C_TEXT)
ax.text(5.9, 0.4, r"$\Rightarrow$ $\mathrm{P} = \dfrac{2\mathrm{A} + \mathrm{B} + 3\mathrm{C}}{6}$", fontsize=13, color=C_RED)
ax.set_xlim(-0.7, 11.6)
ax.set_ylim(-1.0, 4.6)
save(fig, out(2))

# ── 그림 3: 같은 밑변, 높이의 비 ─────────────────────
fig, ax = plt.subplots(figsize=FIGSIZE)
blank(ax)
title(ax, r"밑변이 같으면 넓이의 비는 높이의 비")
ax.add_patch(Polygon([TP, TB, TC], closed=True, facecolor=C_BLUE, alpha=0.25, edgecolor="none", zorder=1))
tri(ax)
ax.plot([TP[0], TB[0]], [TP[1], TB[1]], color=C_BLUE, lw=1.8, zorder=3)
ax.plot([TP[0], TC[0]], [TP[1], TC[1]], color=C_BLUE, lw=1.8, zorder=3)
ax.plot([TA[0], TE[0]], [TA[1], TE[1]], color=C_PURPLE, lw=1.6, ls="--", zorder=2)
# 높이 (점선)
for p, c in [(TA, C_GRAY), (TP, C_BLUE)]:
    ax.plot([p[0], p[0]], [p[1], 0], color=c, lw=1.4, ls=":", zorder=2)
    s = 0.13
    ax.plot([p[0], p[0] + s, p[0] + s], [s, s, 0], color=c, lw=1.0)
ax.text(TA[0] - 0.12, TA[1] / 2, r"$h_{\mathrm{A}}$", fontsize=15, color=C_GRAY, ha="right", va="center")
ax.text(TP[0] - 0.1, TP[1] / 2 + 0.1, r"$h_{\mathrm{P}}$", fontsize=15, color=C_BLUE, ha="right", va="center")
dot(ax, TA); dot(ax, TB); dot(ax, TC)
dot(ax, TE, C_PURPLE)
dot(ax, TP, C_RED, ms=9)
label(ax, TA, r"$\mathrm{A}$", dx=0.12, dy=0.28)
label(ax, TB, r"$\mathrm{B}$", dx=-0.25, dy=-0.1)
label(ax, TC, r"$\mathrm{C}$", dx=0.25, dy=-0.1)
label(ax, TE, r"$\mathrm{E}$", dx=0.05, dy=-0.3, color=C_PURPLE)
label(ax, TP, r"$\mathrm{P}$", dx=0.3, dy=0.15, color=C_RED)
ax.text(5.9, 3.3, r"$\dfrac{\triangle\mathrm{PBC}}{\triangle\mathrm{ABC}} = \dfrac{h_{\mathrm{P}}}{h_{\mathrm{A}}} = \dfrac{\overline{\mathrm{PE}}}{\overline{\mathrm{AE}}}$", fontsize=16, color=C_TEXT)
ax.text(5.9, 2.0, r"$= \dfrac{\alpha}{\alpha + \beta + \gamma} = \dfrac{2}{6}$", fontsize=16, color=C_BLUE)
ax.set_xlim(-0.7, 10.6)
ax.set_ylim(-0.6, 4.6)
save(fig, out(3))

# ── 그림 4: 가중심 정리, 세 넓이 ──────────────────────
fig, ax = plt.subplots(figsize=FIGSIZE)
blank(ax)
title(ax, r"가중심 정리: 세 삼각형의 넓이 비 $= \alpha : \beta : \gamma$")
regions = [
    ([TP, TB, TC], C_BLUE, r"$\triangle\mathrm{PBC}$", r"$2$"),
    ([TP, TC, TA], C_ORANGE, r"$\triangle\mathrm{PCA}$", r"$1$"),
    ([TP, TA, TB], C_GREEN, r"$\triangle\mathrm{PAB}$", r"$3$"),
]
for pts, c, _, _ in regions:
    ax.add_patch(Polygon(pts, closed=True, facecolor=c, alpha=0.3, edgecolor=c, lw=1.6, zorder=1))
tri(ax)
for pts, c, nm, v in regions:
    g = sum(pts) / 3
    ax.text(g[0], g[1], v, fontsize=17, color=c, ha="center", va="center", zorder=7)
weight(ax, TA + np.array([-0.38, 0.12]), al, C_BLUE, scale=0.2)
weight(ax, TB + np.array([-0.32, -0.12]), be, C_ORANGE, scale=0.2)
weight(ax, TC + np.array([0.4, -0.12]), ga, C_GREEN, scale=0.2)
dot(ax, TP, C_RED, ms=9)
label(ax, TA, r"$\mathrm{A}$", dx=0.18, dy=0.3)
label(ax, TB, r"$\mathrm{B}$", dx=-0.42, dy=0.25)
label(ax, TC, r"$\mathrm{C}$", dx=0.32, dy=0.32)
label(ax, TP, r"$\mathrm{P}$", dx=0.0, dy=-0.32, color=C_RED)
ax.text(5.9, 3.4, r"$2\overrightarrow{\mathrm{PA}} + \overrightarrow{\mathrm{PB}} + 3\overrightarrow{\mathrm{PC}} = \vec{0}$", fontsize=15, color=C_TEXT)
ax.text(5.9, 2.5, r"$\triangle\mathrm{PBC}$", fontsize=15, color=C_BLUE)
ax.text(7.08, 2.5, r"$:$", fontsize=15, color=C_TEXT)
ax.text(7.3, 2.5, r"$\triangle\mathrm{PCA}$", fontsize=15, color=C_ORANGE)
ax.text(8.45, 2.5, r"$:$", fontsize=15, color=C_TEXT)
ax.text(8.7, 2.5, r"$\triangle\mathrm{PAB}$", fontsize=15, color=C_GREEN)
ax.text(5.9, 1.8, r"$= 2 : 1 : 3$", fontsize=15, color=C_TEXT)
ax.text(5.9, 0.9, r"꼭짓점의 무게 $=$ 마주 보는 삼각형의 넓이", fontsize=13, color=C_TEXT)
ax.set_xlim(-0.7, 10.6)
ax.set_ylim(-0.6, 4.6)
save(fig, out(4))

# ── 2019 가형 19번 좌표: M 을 원점, BD 를 x 축 ─────────────
R3 = math.sqrt(3)
B3 = np.array([-6.0, 0, 0])
D3 = np.array([6.0, 0, 0])
C3 = np.array([0.0, 6 * R3, 0])
M3 = (B3 + D3) / 2
H3 = (3 * B3 + 2 * C3 + D3) / 6
A3 = H3 + np.array([0, 0, 3.0])
Q3 = np.array([0.0, H3[1], 0])

# ── 그림 5: 사면체 스케치 (정사영) ──────────────────────
AZ, EL = math.radians(-28), math.radians(22)


def pr(p):
    x, y, z = p
    u = x * math.cos(AZ) - y * math.sin(AZ)
    v = x * math.sin(AZ) + y * math.cos(AZ)
    return np.array([u, v * math.sin(EL) + z * math.cos(EL)])


fig, ax = plt.subplots(figsize=FIGSIZE)
blank(ax)
title(ax, r"사면체 $\mathrm{ABCD}$ 와 삼수선")
b, c, d, a, h, m, q = (pr(p) for p in (B3, C3, D3, A3, H3, M3, Q3))
ax.add_patch(Polygon([b, c, d], closed=True, facecolor=C_GRAY, alpha=0.12, edgecolor="none", zorder=0))
for p1, p2 in [(b, c), (c, d), (d, b)]:
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=C_BLACK, lw=1.8, zorder=2)
for p1 in (b, c, d):
    ax.plot([a[0], p1[0]], [a[1], p1[1]], color=C_GRAY, lw=1.2, zorder=1)
ax.plot([c[0], m[0]], [c[1], m[1]], color=C_PURPLE, lw=1.8, zorder=2)
ax.plot([a[0], h[0]], [a[1], h[1]], color=C_BLUE, lw=2.6, zorder=3)
ax.plot([h[0], q[0]], [h[1], q[1]], color=C_GREEN, lw=2.6, zorder=3)
ax.plot([a[0], q[0]], [a[1], q[1]], color=C_RED, lw=2.6, zorder=3)


def right_angle(ax, o, u1, u2, s=0.5, color=C_BLACK):
    o, u1, u2 = (np.asarray(t, float) for t in (o, u1, u2))
    u1 = u1 / np.linalg.norm(u1) * s
    u2 = u2 / np.linalg.norm(u2) * s
    pts = [pr(o + u1), pr(o + u1 + u2), pr(o + u2)]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=color, lw=1.0, zorder=4)


right_angle(ax, H3, A3 - H3, Q3 - H3)
right_angle(ax, Q3, H3 - Q3, C3 - Q3)
right_angle(ax, Q3, A3 - Q3, C3 - Q3, s=0.45, color=C_RED)
for p, s, dx, dy, col in [
    (b, r"$\mathrm{B}$", -0.45, -0.1, C_BLACK),
    (c, r"$\mathrm{C}$", 0.1, 0.45, C_BLACK),
    (d, r"$\mathrm{D}$", 0.45, -0.1, C_BLACK),
    (a, r"$\mathrm{A}$", -0.1, 0.45, C_BLACK),
    (h, r"$\mathrm{H}$", -0.15, -0.5, C_BLUE),
    (m, r"$\mathrm{M}$", 0.05, -0.5, C_PURPLE),
    (q, r"$\mathrm{Q}$", 0.5, -0.05, C_RED),
]:
    dot(ax, p, col, ms=6)
    label(ax, p, s, dx=dx, dy=dy, color=col)
ax.text((a[0] + h[0]) / 2 - 0.25, (a[1] + h[1]) / 2, r"$3$", fontsize=15, color=C_BLUE, ha="right", va="center")
ax.text((h[0] + q[0]) / 2, (h[1] + q[1]) / 2 - 0.4, r"$2$", fontsize=15, color=C_GREEN, ha="center", va="center")
ax.plot([], [], color=C_BLUE, lw=2.6, label=r"$\overline{\mathrm{AH}} \perp$ 평면 $\mathrm{BCD}$")
ax.plot([], [], color=C_GREEN, lw=2.6, label=r"$\overline{\mathrm{HQ}} \perp \overline{\mathrm{CM}}$")
ax.plot([], [], color=C_RED, lw=2.6, label=r"$\overline{\mathrm{AQ}} \perp \overline{\mathrm{CM}}$ (삼수선의 정리)")
ax.legend(loc="center left", bbox_to_anchor=(1.0, 0.5), frameon=False, fontsize=13)
save(fig, out(5))

# ── 그림 6: 평면 BCD 를 위에서 본 그림 ────────────────────
fig, ax = plt.subplots(figsize=(9.3, 6.4))
blank(ax)
title(ax, r"평면 $\mathrm{BCD}$ 를 위에서 본 모습")
b, c, d, h, m, q = (p[:2] for p in (B3, C3, D3, H3, M3, Q3))
regions = [
    ([h, c, d], C_BLUE, r"$3$"),
    ([h, d, b], C_ORANGE, r"$2$"),
    ([h, b, c], C_GREEN, r"$1$"),
]
for pts, col, v in regions:
    ax.add_patch(Polygon(pts, closed=True, facecolor=col, alpha=0.22, edgecolor=col, lw=1.3, zorder=1))
    g = sum(pts) / 3
    ax.text(g[0], g[1], v, fontsize=17, color=col, ha="center", va="center", zorder=7)
ax.add_patch(Polygon([b, c, d], closed=True, fill=False, edgecolor=C_BLACK, lw=1.8, zorder=3))
ax.plot([c[0], m[0]], [c[1], m[1]], color=C_PURPLE, lw=1.8, ls="--", zorder=3)
ax.plot([h[0], q[0]], [h[1], q[1]], color=C_RED, lw=2.8, zorder=4)
s = 0.45
ax.plot([q[0] - s, q[0] - s, q[0]], [q[1], q[1] + s, q[1] + s], color=C_BLACK, lw=1.0, zorder=4)
weight(ax, b + np.array([-1.1, -0.45]), 3, C_BLUE, scale=0.42, fs=15)
weight(ax, c + np.array([0.0, 1.05]), 2, C_ORANGE, scale=0.42, fs=15)
weight(ax, d + np.array([0.75, -0.3]), 1, C_GREEN, scale=0.42, fs=15)
for p, sname, dx, dy, col in [
    (b, r"$\mathrm{B}$", 0.35, -0.6, C_BLACK),
    (c, r"$\mathrm{C}$", 0.8, 0.0, C_BLACK),
    (d, r"$\mathrm{D}$", -0.15, -0.65, C_BLACK),
    (h, r"$\mathrm{H}$", -0.55, 0.0, C_RED),
    (m, r"$\mathrm{M}$", 0.0, -0.6, C_PURPLE),
    (q, r"$\mathrm{Q}$", 0.55, 0.05, C_PURPLE),
]:
    dot(ax, p, col, ms=7)
    label(ax, p, sname, dx=dx, dy=dy, color=col)
ax.text((h[0] + q[0]) / 2, h[1] + 0.45, r"$2$", fontsize=16, color=C_RED, ha="center", va="center")
ax.text(7.6, 8.5, r"$\mathrm{H} = \dfrac{3\mathrm{B} + 2\mathrm{C} + \mathrm{D}}{6}$", fontsize=15, color=C_TEXT)
ax.text(7.6, 7.0, r"$\triangle\mathrm{CDH}$", fontsize=14, color=C_BLUE)
ax.text(9.8, 7.0, r"$:$", fontsize=14, color=C_TEXT)
ax.text(10.15, 7.0, r"$\triangle\mathrm{DBH}$", fontsize=14, color=C_ORANGE)
ax.text(12.35, 7.0, r"$:$", fontsize=14, color=C_TEXT)
ax.text(12.7, 7.0, r"$\triangle\mathrm{BCH}$", fontsize=14, color=C_GREEN)
ax.text(7.6, 6.0, r"$= 3 : 2 : 1$", fontsize=14, color=C_TEXT)
ax.text(7.6, 4.6, r"한 변의 길이 $12$, $\overline{\mathrm{BM}} = \overline{\mathrm{MD}} = 6$", fontsize=13, color=C_TEXT)
ax.text(7.6, 3.6, r"$\overline{\mathrm{HQ}} = 2$, $\mathrm{Q}$ 는 $\overline{\mathrm{CM}}$ 을 $2:1$ 로 나눈 점", fontsize=13, color=C_TEXT)
ax.set_xlim(-8.0, 15.4)
ax.set_ylim(-1.4, 12.3)
save(fig, out(6))
