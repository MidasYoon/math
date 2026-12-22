"""100 모의고사 근사와 도형 극한 — 그림 1~9 (matplotlib, mplstyle)
사용: python 100_geometric_limits.py <출력 폴더>
"""
import sys, os, math
from mplstyle import *
import numpy as np
from matplotlib.patches import Polygon, Arc, Circle, Wedge

outdir = sys.argv[1]
sin, cos, tan, pi = math.sin, math.cos, math.tan, math.pi


def out(n):
    return os.path.join(outdir, f"fig-{n:03d}.png")


def geo(ax):
    """도형 그림용 축: 같은 비율, 테두리·눈금 없음."""
    ax.set_aspect("equal")
    ax.axis("off")


def clean(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def pt(ax, P, color=C_BLACK, ms=6, z=8):
    ax.plot(P[0], P[1], "o", color=color, ms=ms, zorder=z)


def lab(ax, P, s, dx=0.0, dy=0.0, color=C_BLACK, fs=14, ha="center", va="center"):
    ax.text(P[0] + dx, P[1] + dy, s, color=color, fontsize=fs, ha=ha, va=va, zorder=9)


def seg(ax, P, Q, color=C_BLACK, lw=1.6, ls="-", z=4):
    ax.plot([P[0], Q[0]], [P[1], Q[1]], color=color, lw=lw, ls=ls, zorder=z)


def poly(ax, pts, color, alpha=0.35, z=2):
    ax.add_patch(Polygon(pts, closed=True, facecolor=color, alpha=alpha, edgecolor="none", zorder=z))


def foot(P, A, B):
    d = np.subtract(B, A)
    t = np.dot(np.subtract(P, A), d) / np.dot(d, d)
    return tuple(np.add(A, t * d))


def inter(A, B, C, D):
    d1 = np.subtract(B, A)
    d2 = np.subtract(D, C)
    den = d1[0] * d2[1] - d1[1] * d2[0]
    t = ((C[0] - A[0]) * d2[1] - (C[1] - A[1]) * d2[0]) / den
    return tuple(np.add(A, t * d1))


def angle_mark(ax, V, a1, a2, r, color=C_BLACK, text=None, tr=None, fs=13):
    """꼭짓점 V 에서 각 a1 → a2 (라디안) 의 호 표시."""
    ax.add_patch(Arc(V, 2 * r, 2 * r, theta1=math.degrees(a1), theta2=math.degrees(a2),
                     color=color, lw=1.2, zorder=5))
    if text:
        m = (a1 + a2) / 2
        rr = tr if tr else r * 1.6
        ax.text(V[0] + rr * cos(m), V[1] + rr * sin(m), text, color=color, fontsize=fs,
                ha="center", va="center", zorder=9)


def right_mark(ax, V, d1, d2, s=0.04, color=C_BLACK):
    """V 에서 단위벡터 d1, d2 방향의 직각 표시."""
    d1 = np.array(d1) / np.linalg.norm(d1)
    d2 = np.array(d2) / np.linalg.norm(d2)
    p1 = np.array(V) + s * d1
    p3 = np.array(V) + s * d2
    p2 = p1 + s * d2
    ax.plot([p1[0], p2[0], p3[0]], [p1[1], p2[1], p3[1]], color=color, lw=1, zorder=5)


# ───────────────── 그림 1: 단위원에서 sin, tan, 1 - cos (θ = 0.6, 0.3) ─────────────────
fig, axes = plt.subplots(1, 2, figsize=(10, 4.7))
for ax, th in zip(axes, (0.6, 0.3)):
    O, A = (0, 0), (1, 0)
    P = (cos(th), sin(th))
    H = (cos(th), 0)
    T = (1, tan(th))
    t = np.linspace(0, pi / 2, 200)
    ax.plot(np.cos(t), np.sin(t), color=C_GRAY, lw=1.2)
    seg(ax, O, (1.15, 0), C_BLACK, 1)
    seg(ax, O, (0, 1.05), C_BLACK, 1)
    seg(ax, O, T, C_GRAY, 1.1)
    tt = np.linspace(0, th, 100)
    ax.plot(np.cos(tt), np.sin(tt), color=C_ORANGE, lw=3.5, zorder=5)
    seg(ax, H, P, C_BLUE, 3, z=6)
    seg(ax, A, T, C_GREEN, 3, z=6)
    seg(ax, H, A, C_RED, 4, z=7)
    angle_mark(ax, O, 0, th, 0.14, C_BLACK, r"$\theta$", tr=0.24)
    for Q in (O, P, H, A, T):
        pt(ax, Q, C_BLACK, 4)
    lab(ax, O, r"$\mathrm{O}$", -0.06, -0.06)
    lab(ax, P, r"$\mathrm{P}$", -0.06, 0.05)
    lab(ax, H, r"$\mathrm{H}$", -0.02, -0.08)
    lab(ax, A, r"$\mathrm{A}$", 0.07, -0.06)
    ax.text(0.06, 0.70, rf"$\theta = {th}$", fontsize=14, color=C_TEXT)
    ax.text(0.06, 0.61, rf"$\sin\theta \approx {sin(th):.3f}$", fontsize=12.5, color=C_BLUE)
    ax.text(0.06, 0.53, rf"$\tan\theta \approx {tan(th):.3f}$", fontsize=12.5, color=C_GREEN)
    ax.text(0.06, 0.45, rf"$1-\cos\theta \approx {1 - cos(th):.3f}$", fontsize=12.5, color=C_RED)
    ax.set_xlim(-0.1, 1.2)
    ax.set_ylim(-0.12, 1.07)
    geo(ax)
title(axes[0], r"$\theta$ 를 반으로 줄이면")
save(fig, out(1))

# ───────────────── 그림 2: 로그 눈금에서 기울기 = 차수 ─────────────────
fig, ax = plt.subplots(figsize=(9.3, 5.6))
title(ax, r"로그 눈금에서는 기울기가 곧 차수")
x = np.logspace(-2, 0, 300)
ax.loglog(x, np.sin(x), color=C_BLUE, lw=2.6, label=r"$\sin\theta$ (차수 $1$)")
ax.loglog(x, 1 - np.cos(x), color=C_RED, lw=2.6, label=r"$1-\cos\theta$ (차수 $2$)")
ax.loglog(x, x - np.sin(x), color=C_PURPLE, lw=2.6, label=r"$\theta-\sin\theta$ (차수 $3$)")
ax.loglog(x, x, color=C_GRAY, lw=1.3, ls="--", label=r"회색 점선: $\theta$, $\frac{\theta^2}{2}$, $\frac{\theta^3}{6}$")
ax.loglog(x, x ** 2 / 2, color=C_GRAY, lw=1.3, ls="--")
ax.loglog(x, x ** 3 / 6, color=C_GRAY, lw=1.3, ls="--")
ax.set_xticks([0.01, 0.1, 1], [r"$0.01$", r"$0.1$", r"$1$"])
ax.set_yticks([1e-7, 1e-5, 1e-3, 1e-1, 1], [r"$10^{-7}$", r"$10^{-5}$", r"$10^{-3}$", r"$10^{-1}$", r"$1$"])
ax.minorticks_off()
ax.set_xlim(0.01, 1)
ax.set_ylim(1e-7, 2)
ax.set_xlabel(r"$\theta$", fontsize=13)
ax.grid(True, color=C_GRID, lw=0.8)
clean(ax)
ax.legend(loc="lower right", fontsize=12, frameon=False)
save(fig, out(2))

# ───────────────── 그림 3: 2017 가14 (θ = 0.6, 0.3) ─────────────────
fig, axes = plt.subplots(1, 2, figsize=(10, 4.8))
for ax, th in zip(axes, (0.6, 0.3)):
    O, A, B = (0, 0), (1, 0), (0, 1)
    P = (cos(th), sin(th))
    H = (cos(th), 0)
    Q = (cos(th), 1 - cos(th))
    t = np.linspace(0, pi / 2, 200)
    ax.plot(np.cos(t), np.sin(t), color=C_BLACK, lw=1.5)
    seg(ax, O, A)
    seg(ax, O, B)
    seg(ax, A, B, C_GRAY, 1.3)
    seg(ax, O, P, C_GRAY, 1.1)
    seg(ax, P, H, C_BLACK, 1.3)
    poly(ax, [A, Q, H], C_ORANGE, 0.6)
    seg(ax, H, A, C_RED, 3, z=6)
    seg(ax, H, Q, C_RED, 3, z=6)
    right_mark(ax, H, (0, 1), (1, 0), 0.035)
    angle_mark(ax, O, 0, th, 0.15, C_BLACK, r"$\theta$", tr=0.25)
    for X in (O, A, B, P, H, Q):
        pt(ax, X, C_BLACK, 4)
    lab(ax, O, r"$\mathrm{O}$", -0.06, -0.06)
    lab(ax, A, r"$\mathrm{A}$", 0.07, -0.05)
    lab(ax, B, r"$\mathrm{B}$", -0.07, 0.0)
    lab(ax, P, r"$\mathrm{P}$", 0.06, 0.05)
    lab(ax, H, r"$\mathrm{H}$", -0.03, -0.08)
    lab(ax, Q, r"$\mathrm{Q}$", -0.07, 0.03)
    S = (1 - cos(th)) ** 2 / 2
    ax.text(0.25, 1.12, rf"$\theta = {th}$", fontsize=14, color=C_TEXT)
    ax.text(0.25, 1.02, rf"$1-\cos\theta \approx {1 - cos(th):.4f}$", fontsize=12.5, color=C_RED)
    ax.text(0.25, 0.92, rf"$S(\theta) \approx {S:.5f}$", fontsize=12.5, color=C_ORANGE)
    ax.set_xlim(-0.12, 1.15)
    ax.set_ylim(-0.12, 1.2)
    geo(ax)
title(axes[0], r"$2017$학년도 가형 $14$번: 삼각형 $\mathrm{AQH}$")
save(fig, out(3))

# ───────────────── 그림 4: 2008 가28 (θ = 0.5) ─────────────────
th = 0.5
B, C = (-1, 0), (1, 0)
A = (0, tan(th))
r = tan(th / 2)
O = (0, r)
D = foot(O, A, B)
E = foot(O, A, C)
fig, ax = plt.subplots(figsize=(9.3, 4.6))
title(ax, r"$2008$학년도 가형 $28$번 ($\theta = 0.5$)")
poly(ax, [A, B, C], C_GRAY, 0.08, z=1)
ax.plot([A[0], B[0], C[0], A[0]], [A[1], B[1], C[1], A[1]], color=C_BLACK, lw=1.6)
ax.add_patch(Circle(O, r, fill=False, color=C_BLUE, lw=1.6, zorder=3))
seg(ax, B, O, C_GRAY, 1, "--")
seg(ax, (0, 0), O, C_GREEN, 3, z=6)
poly(ax, [O, E, D], C_ORANGE, 0.6, z=4)
seg(ax, O, D, C_ORANGE, 1.6, z=5)
seg(ax, O, E, C_ORANGE, 1.6, z=5)
seg(ax, D, E, C_ORANGE, 1.6, z=5)
angle_mark(ax, B, 0, th, 0.35, C_BLACK, r"$\theta$", tr=0.47)
angle_mark(ax, C, pi - th, pi, 0.35, C_BLACK, r"$\theta$", tr=0.47)
angle_mark(ax, B, 0, th / 2, 0.6, C_GRAY, r"$\frac{\theta}{2}$", tr=0.72, fs=12)
aD = math.atan2(D[1] - O[1], D[0] - O[0])
aE = math.atan2(E[1] - O[1], E[0] - O[0])
angle_mark(ax, O, aE, aD, 0.07, C_RED, r"$2\theta$", tr=0.15, fs=12)
for X in (A, B, C, O, D, E, (0, 0)):
    pt(ax, X, C_BLACK, 4)
lab(ax, A, r"$\mathrm{A}$", 0, 0.07)
lab(ax, B, r"$\mathrm{B}$", -0.07, -0.03)
lab(ax, C, r"$\mathrm{C}$", 0.07, -0.03)
lab(ax, O, r"$\mathrm{O}$", 0.06, -0.06, fs=12)
lab(ax, D, r"$\mathrm{D}$", -0.06, 0.05)
lab(ax, E, r"$\mathrm{E}$", 0.06, 0.05)
ax.text(0.04, r / 2 - 0.01, r"$r$", color=C_GREEN, fontsize=13, va="center")
ax.text(1.12, 0.48, rf"$r = \tan\tfrac{{\theta}}{{2}} \approx {r:.3f}$", color=C_GREEN, fontsize=12.5)
ax.text(1.12, 0.36, rf"$S = \tfrac12 r^2 \sin 2\theta \approx {0.5 * r * r * sin(2 * th):.4f}$", color=C_ORANGE,
        fontsize=12.5)
ax.text(1.12, 0.24, rf"$\tfrac{{\theta^3}}{{4}} \approx {th ** 3 / 4:.4f}$", color=C_ORANGE, fontsize=12.5)
ax.set_xlim(-1.15, 2.0)
ax.set_ylim(-0.08, 0.62)
geo(ax)
save(fig, out(4))

# ───────────────── 그림 5: 2018 가17 (θ = 0.5) — 전체와 확대 ─────────────────
th = 0.5
A, B = (0, 0), (1, 0)
D = (cos(th), sin(th))
C = (1 + cos(th), sin(th))
E = (1 + cos(th), 0)
F = foot(E, A, C)
G = inter(E, F, B, C)
fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw=dict(width_ratios=[1.6, 1]))
ax = axes[0]
ax.plot([A[0], B[0], C[0], D[0], A[0]], [A[1], B[1], C[1], D[1], A[1]], color=C_BLACK, lw=1.6)
seg(ax, B, E, C_GRAY, 1.2, "--")
seg(ax, A, C, C_GRAY, 1.2)
seg(ax, C, E, C_BLUE, 2.4)
seg(ax, E, F, C_GREEN, 1.6)
poly(ax, [C, F, G], C_ORANGE, 0.8, z=5)
right_mark(ax, E, (0, 1), (-1, 0), 0.05)
angle_mark(ax, A, 0, th, 0.3, C_BLACK, r"$\theta$", tr=0.4)
for X in (A, B, C, D, E, F, G):
    pt(ax, X, C_BLACK, 3.5)
lab(ax, A, r"$\mathrm{A}$", -0.07, -0.03)
lab(ax, B, r"$\mathrm{B}$", 0, -0.07)
lab(ax, C, r"$\mathrm{C}$", 0.07, 0.04)
lab(ax, D, r"$\mathrm{D}$", -0.02, 0.07)
lab(ax, E, r"$\mathrm{E}$", 0.06, -0.05)
ax.add_patch(plt.Rectangle((C[0] - 0.2, C[1] - 0.12), 0.25, 0.17, fill=False, ec=C_RED, lw=1.2, ls="--"))
ax.set_title(r"\boldmath $2018$학년도 가형 $17$번 ($\theta = 0.5$)", loc="left", fontsize=14, fontweight="bold", color=C_TEXT, pad=10)
ax.set_xlim(-0.12, 2.0)
ax.set_ylim(-0.12, 0.62)
geo(ax)
ax = axes[1]
seg(ax, C, B, C_BLACK, 1.6)
seg(ax, C, A, C_GRAY, 1.2)
seg(ax, C, E, C_BLUE, 2.4)
seg(ax, E, F, C_GREEN, 1.6)
seg(ax, C, D, C_BLACK, 1.6)
poly(ax, [C, F, G], C_ORANGE, 0.8, z=5)
right_mark(ax, F, np.subtract(C, F), np.subtract(G, F), 0.008)
aCA = math.atan2(A[1] - C[1], A[0] - C[0])
aCB = math.atan2(B[1] - C[1], B[0] - C[0])
angle_mark(ax, C, aCA, aCB, 0.05, C_RED, r"$\tfrac{\theta}{2}$", tr=0.085, fs=12)
for X in (C, F, G):
    pt(ax, X, C_BLACK, 4)
lab(ax, C, r"$\mathrm{C}$", 0.015, -0.012)
lab(ax, F, r"$\mathrm{F}$", -0.012, 0.01)
lab(ax, G, r"$\mathrm{G}$", 0.014, -0.004)
SS = 0.5 * sin(th) ** 2 * sin(th / 2) ** 2 * tan(th / 2)
ax.text(C[0] - 0.19, C[1] + 0.025, rf"$S \approx {SS:.5f}$, $\tfrac{{\theta^5}}{{16}} \approx {th ** 5 / 16:.5f}$",
        color=C_ORANGE, fontsize=12)
ax.set_title(r"\boldmath 빨간 점선 상자 확대", loc="left", fontsize=14, fontweight="bold", color=C_TEXT, pad=10)
ax.set_xlim(C[0] - 0.2, C[0] + 0.05)
ax.set_ylim(C[1] - 0.12, C[1] + 0.05)
ax.set_aspect("equal")
ax.set_xticks([])
ax.set_yticks([])
for s in ax.spines.values():
    s.set_color(C_RED)
    s.set_linestyle("--")
save(fig, out(5))

# ───────────────── 그림 6: 2011 가30 (θ = 0.5) ─────────────────
th = 0.5
O = (0, 0)
P = (cos(th), sin(th))
xq = math.log(1 + sin(th))
Q = (xq, sin(th))
R = (xq, 0)
T = (xq, xq * tan(th))
fig, ax = plt.subplots(figsize=(9.3, 5.4))
title(ax, r"$2011$학년도 가형 $30$번 ($\theta = 0.5$)")
t = np.linspace(0, pi / 2, 200)
ax.plot(np.cos(t), np.sin(t), color=C_BLACK, lw=1.4, label=r"원 $x^2+y^2=1$")
x = np.linspace(-0.1, 0.75, 200)
ax.plot(x, np.exp(x) - 1, color=C_BLUE, lw=2.4, label=r"$y = e^x - 1$")
ax.plot(x, x, color=C_BLUE, lw=1.2, ls=":", label=r"$y = x$ (원점에서의 접선)")
seg(ax, (-0.1, 0), (1.15, 0), C_BLACK, 1)
seg(ax, (0, -0.1), (0, 1.05), C_BLACK, 1)
seg(ax, O, P, C_GRAY, 1.4)
seg(ax, Q, P, C_GRAY, 1.2, "--")
seg(ax, Q, R, C_GRAY, 1.2)
poly(ax, [O, R, T], C_ORANGE, 0.6, z=3)
seg(ax, O, R, C_RED, 3.5, z=6)
angle_mark(ax, O, 0, th, 0.16, C_BLACK, r"$\theta$", tr=0.26)
for X in (O, P, Q, R, T):
    pt(ax, X, C_BLACK, 4)
lab(ax, O, r"$\mathrm{O}$", -0.05, -0.05)
lab(ax, P, r"$\mathrm{P}$", 0.05, 0.04)
lab(ax, Q, r"$\mathrm{Q}$", -0.05, 0.04)
lab(ax, R, r"$\mathrm{R}$", 0.0, -0.06)
lab(ax, T, r"$\mathrm{T}$", 0.05, -0.02)
ax.text(0.62, 0.2, rf"$\overline{{\mathrm{{OR}}}} = \ln(1+\sin\theta) \approx {xq:.3f}$", color=C_RED, fontsize=12.5)
ax.set_xlim(-0.12, 1.25)
ax.set_ylim(-0.1, 1.05)
geo(ax)
ax.legend(loc="upper right", fontsize=12, frameon=False)
save(fig, out(6))

# ───────────────── 그림 7: 활꼴 넓이 ─────────────────
fig, axes = plt.subplots(1, 2, figsize=(11, 4.8), gridspec_kw=dict(width_ratios=[1, 1.25]))
ax = axes[0]
th = 1.0
O = (0, 0)
A = (1, 0)
P = (cos(th), sin(th))
ax.add_patch(Wedge(O, 1, 0, math.degrees(th), facecolor=C_BLUE, alpha=0.18, edgecolor="none"))
tt = np.linspace(0, th, 100)
ax.fill(np.concatenate([np.cos(tt), [A[0]]]), np.concatenate([np.sin(tt), [A[1]]]), color=C_PURPLE, alpha=0.6, lw=0)
t = np.linspace(-0.1, pi / 2 + 0.1, 200)
ax.plot(np.cos(t), np.sin(t), color=C_GRAY, lw=1.2)
seg(ax, O, A)
seg(ax, O, P)
seg(ax, A, P, C_BLACK, 1.4)
angle_mark(ax, O, 0, th, 0.15, C_BLACK, r"$\theta$", tr=0.25)
for X in (O, A, P):
    pt(ax, X, C_BLACK, 4)
lab(ax, O, r"$\mathrm{O}$", -0.06, -0.05)
lab(ax, A, r"$\mathrm{A}$", 0.07, -0.04)
lab(ax, P, r"$\mathrm{P}$", 0.04, 0.06)
ax.text(0.33, 0.22, r"삼각형", color=C_BLUE, fontsize=12.5)
ax.annotate(r"활꼴", xy=(0.86, 0.33), xytext=(1.05, 0.62), color=C_PURPLE, fontsize=13,
            arrowprops=dict(arrowstyle="-", color=C_PURPLE, lw=0.9))
ax.set_title(r"\boldmath 반지름 $1$, 중심각 $\theta$ ($\theta = 1$)", loc="left", fontsize=14, fontweight="bold", color=C_TEXT, pad=10)
ax.set_xlim(-0.12, 1.3)
ax.set_ylim(-0.12, 1.08)
geo(ax)
ax = axes[1]
x = np.linspace(0.02, 1.5, 300)
ax.plot(x, (x - np.sin(x)) / 2 / x ** 3, color=C_PURPLE, lw=2.6, label=r"$\dfrac{(\theta-\sin\theta)/2}{\theta^3}$")
ax.axhline(1 / 12, color=C_PURPLE, lw=1.2, ls="--")
ax.axhline(0, color=C_RED, lw=2.2, label=r"$\sin\theta \approx \theta$ 로 지운 값 $0$")
ax.text(1.5, 1 / 12 + 0.003, r"$\frac{1}{12}$", color=C_PURPLE, fontsize=14, ha="right", va="bottom")
ax.set_xlim(0, 1.5)
ax.set_ylim(-0.01, 0.1)
ax.set_xticks([0, 0.5, 1, 1.5], [r"$0$", r"$0.5$", r"$1$", r"$1.5$"])
ax.set_yticks([0, 0.02, 0.04, 0.06, 0.08], [r"$0$", r"$0.02$", r"$0.04$", r"$0.06$", r"$0.08$"])
ax.set_xlabel(r"$\theta$", fontsize=13)
ax.grid(True, color=C_GRID, lw=0.8)
clean(ax)
ax.legend(loc="center right", fontsize=12.5, frameon=False)
ax.set_title(r"\boldmath 활꼴 넓이 $\div\, \theta^3$", loc="left", fontsize=14, fontweight="bold", color=C_TEXT, pad=10)
save(fig, out(7))

# ───────────────── 그림 8: 2019 가18 (θ = 0.5) ─────────────────
th = 0.5
B = (0, 0)
A = (1, 0)
C = (0, tan(th))
AD = 1 / (1 + sin(th))
D = (1 - AD, 0)
uAC = np.subtract(C, A) / np.linalg.norm(np.subtract(C, A))
E = tuple(np.add(A, AD * uAC))
fig, ax = plt.subplots(figsize=(9.3, 4.8))
title(ax, r"$2019$학년도 가형 $18$번 ($\theta = 0.5$)")
ax.add_patch(Wedge(A, AD, 180 - math.degrees(th), 180, facecolor=C_ORANGE, alpha=0.45, edgecolor=C_ORANGE, lw=1.2))
poly(ax, [B, C, E], C_BLUE, 0.35, z=2)
ax.plot([A[0], B[0], C[0], A[0]], [A[1], B[1], C[1], A[1]], color=C_BLACK, lw=1.6)
seg(ax, C, D, C_GRAY, 1.3, "--")
seg(ax, C, E, C_RED, 4, z=6)
right_mark(ax, B, (1, 0), (0, 1), 0.04)
angle_mark(ax, A, pi - th, pi, 0.22, C_BLACK, r"$\theta$", tr=0.3)
for X in (A, B, C, D, E):
    pt(ax, X, C_BLACK, 4)
lab(ax, A, r"$\mathrm{A}$", 0.06, -0.03)
lab(ax, B, r"$\mathrm{B}$", -0.06, -0.03)
lab(ax, C, r"$\mathrm{C}$", -0.06, 0.03)
lab(ax, D, r"$\mathrm{D}$", 0.0, -0.06)
lab(ax, E, r"$\mathrm{E}$", 0.04, 0.05)
ax.text(1.12, 0.42, rf"$\overline{{\mathrm{{AD}}}} = \frac{{1}}{{1+\sin\theta}} \approx {AD:.3f}$", color=C_ORANGE,
        fontsize=12.5)
ax.text(1.12, 0.32, rf"$\overline{{\mathrm{{AC}}}} = \frac{{1}}{{\cos\theta}} \approx {1 / cos(th):.3f}$", color=C_BLACK,
        fontsize=12.5)
ax.text(1.12, 0.22, rf"$\overline{{\mathrm{{CE}}}} \approx {1 / cos(th) - AD:.3f}$", color=C_RED, fontsize=12.5)
ax.set_xlim(-0.12, 1.9)
ax.set_ylim(-0.1, 0.62)
geo(ax)
save(fig, out(8))

# ───────────────── 그림 9: 2023 미적분 28 (θ = 0.3) + 3f 와 2g ─────────────────
th = 0.3
O, A, B, C = (0, 0), (-1, 0), (1, 0), (0, 1)
P = (cos(2 * th), sin(2 * th))
Q = (-sin(2 * th), cos(2 * th))
S = (0, tan(th))
dQC = np.subtract(C, Q)
R = inter(A, P, Q, (Q[0] - dQC[1], Q[1] + dQC[0]))
fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.9), gridspec_kw=dict(width_ratios=[1.35, 1]))
ax = axes[0]
t = np.linspace(0, pi, 300)
ax.plot(np.cos(t), np.sin(t), color=C_BLACK, lw=1.5)
seg(ax, A, B)
seg(ax, O, C)
seg(ax, A, P, C_BLACK, 1.3)
seg(ax, P, B, C_GRAY, 1.1)
seg(ax, Q, C, C_GRAY, 1.1)
seg(ax, A, C, C_PURPLE, 1.2, "--")
seg(ax, A, Q, C_PURPLE, 1.2, "--")
seg(ax, O, P, C_BLUE, 1.4)
poly(ax, [P, O, B], C_BLUE, 0.35)
poly(ax, [C, Q, R, S], C_ORANGE, 0.55)
seg(ax, Q, R, C_ORANGE, 1.6, z=5)
right_mark(ax, Q, np.subtract(C, Q), np.subtract(R, Q), 0.05)
angle_mark(ax, A, 0, th, 0.3, C_BLACK, r"$\theta$", tr=0.4)
for X in (O, A, B, C, P, Q, R, S):
    pt(ax, X, C_BLACK, 4)
lab(ax, O, r"$\mathrm{O}$", 0, -0.07)
lab(ax, A, r"$\mathrm{A}$", -0.07, -0.03)
lab(ax, B, r"$\mathrm{B}$", 0.07, -0.03)
lab(ax, C, r"$\mathrm{C}$", 0.0, 0.07)
lab(ax, P, r"$\mathrm{P}$", 0.06, 0.04)
lab(ax, Q, r"$\mathrm{Q}$", -0.06, 0.05)
lab(ax, R, r"$\mathrm{R}$", -0.02, -0.08)
lab(ax, S, r"$\mathrm{S}$", 0.07, 0.04)
ax.set_title(r"\boldmath $2023$학년도 미적분 $28$번 ($\theta = 0.3$)", loc="left", fontsize=14, fontweight="bold", color=C_TEXT, pad=10)
ax.set_xlim(-1.12, 1.12)
ax.set_ylim(-0.12, 1.1)
geo(ax)
ax = axes[1]
x = np.linspace(0.001, 0.5, 300)
f = np.sin(2 * x) / 2
g = np.sin(2 * x) - np.sin(x) ** 2 - np.tan(x) / 2
ax.plot(x, 3 * f, color=C_BLUE, lw=2.4, label=r"$3f(\theta)$")
ax.plot(x, 2 * g, color=C_ORANGE, lw=2.4, label=r"$2g(\theta)$")
ax.plot(x, 3 * f - 2 * g, color=C_RED, lw=2.6, label=r"$3f(\theta) - 2g(\theta)$")
ax.plot(x, 2 * x ** 2, color=C_RED, lw=1.3, ls="--", label=r"$2\theta^2$")
ax.set_xlim(0, 0.5)
ax.set_ylim(0, 1.6)
ax.set_xticks([0, 0.1, 0.2, 0.3, 0.4, 0.5], [r"$0$", r"$0.1$", r"$0.2$", r"$0.3$", r"$0.4$", r"$0.5$"])
ax.set_yticks([0, 0.5, 1, 1.5], [r"$0$", r"$0.5$", r"$1$", r"$1.5$"])
ax.set_xlabel(r"$\theta$", fontsize=13)
ax.grid(True, color=C_GRID, lw=0.8)
clean(ax)
ax.legend(loc="upper left", fontsize=12, frameon=False)
ax.set_title(r"\boldmath 거의 같은 두 넓이의 차", loc="left", fontsize=14, fontweight="bold", color=C_TEXT, pad=10)
save(fig, out(9))
