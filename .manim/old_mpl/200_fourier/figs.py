import sys, os, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "dejavusans"
outdir = sys.argv[1]
ORANGE, GREEN, BLUE, PURPLE, BLACK, RED, GRAY = "#e8710a", "#1e8e3e", "#1a73e8", "#8e44c8", "#1a1a1a", "#d93025", "#808080"
pi = math.pi

def style(ax, title, size=14):
    ax.grid(True, color="#e6e6e6", lw=0.8)
    for s in ax.spines.values():
        s.set_color("#dddddd")
    ax.tick_params(colors="#333333", labelsize=11, length=0)
    ax.set_title(title, fontsize=size, fontweight="bold", loc="left", color="#333333", pad=12)

def pi_ticks(ax, lo, hi):
    labels = {-3: r"$-3\pi$", -2: r"$-2\pi$", -1: r"$-\pi$", 0: "0", 1: r"$\pi$", 2: r"$2\pi$", 3: r"$3\pi$"}
    ks = [k for k in range(lo, hi + 1)]
    ax.set_xticks([k * pi for k in ks]); ax.set_xticklabels([labels[k] for k in ks])

def square_sum(x, N):
    s = np.zeros_like(x)
    for k in range(1, N + 1):
        n = 2 * k - 1
        s += 4 / pi * np.sin(n * x) / n
    return s

# 그림 1: 사각파 부분합
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
x = np.linspace(-pi, pi, 20001)
for N, c, lw in [(1, ORANGE, 1.6), (3, GREEN, 1.6), (10, BLUE, 1.6), (50, PURPLE, 1.4)]:
    hi = 2 * N - 1
    lab = r"항 %d개 (sin x)" % N if N == 1 else r"항 %d개 (sin %dx 까지)" % (N, hi)
    ax.plot(x, square_sum(x, N), color=c, lw=lw, label=lab)
ax.plot([-pi, 0], [-1, -1], color=BLACK, lw=2.6, label="사각파")
ax.plot([0, pi], [1, 1], color=BLACK, lw=2.6)
ax.plot([0, 0], [-1, 1], color=BLACK, lw=1.0, ls=":")
ax.axhline(0, color=GRAY, lw=1)
xp = pi / 100
yp = square_sum(np.array([xp]), 50)[0]
ax.annotate("약 1.18 (약 9% 튀어나옴)", (xp, yp), textcoords="offset points", xytext=(30, 18),
            fontsize=11, color=PURPLE, arrowprops=dict(arrowstyle="->", color=PURPLE, lw=1.2))
pi_ticks(ax, -1, 1)
ax.set_xlim(-pi, pi); ax.set_ylim(-1.6, 1.75)
style(ax, "sin 파동을 더할수록 사각파에 다가가는 부분합")
ax.legend(loc="lower right", frameon=False, fontsize=10.5)
fig.savefig(os.path.join(outdir, "fig-001.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# 그림 2: 직교성 — 넓이 상쇄
fig, axes = plt.subplots(1, 2, figsize=(9.3, 4.6), dpi=150, sharey=True)
x = np.linspace(-pi, pi, 4001)
for ax, (m, n, title) in zip(axes, [(1, 2, r"$\sin x \cdot \sin 2x$ — 넓이 합 0"), (2, 2, r"$\sin 2x \cdot \sin 2x$ — 넓이 합 $\pi$")]):
    y = np.sin(m * x) * np.sin(n * x)
    ax.fill_between(x, y, 0, where=y >= 0, color=BLUE, alpha=0.30, lw=0, label="위쪽 넓이 (+)")
    ax.fill_between(x, y, 0, where=y < 0, color=ORANGE, alpha=0.35, lw=0, label="아래쪽 넓이 (-)")
    ax.plot(x, y, color=BLACK, lw=2)
    ax.axhline(0, color=GRAY, lw=1)
    pi_ticks(ax, -1, 1)
    ax.set_xlim(-pi, pi); ax.set_ylim(-1.15, 1.3)
    style(ax, title, size=13)
axes[0].legend(loc="upper left", frameon=False, fontsize=10.5, ncol=1)
fig.tight_layout(w_pad=2)
fig.savefig(os.path.join(outdir, "fig-002.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# 그림 3: 도는 원 세 개 → 사각파 부분합
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
x0 = 0.9  # 현재 각도
cols = [BLUE, GREEN, ORANGE]
cx, cy = -2.2, 0.0
th = np.linspace(0, 2 * pi, 300)
for i, n in enumerate([1, 3, 5]):
    r = 4 / (pi * n)
    ax.plot(cx + r * np.cos(th), cy + r * np.sin(th), color=cols[i], lw=1.4, alpha=0.8)
    nx, ny = cx + r * math.cos(n * x0), cy + r * math.sin(n * x0)
    ax.plot([cx, nx], [cy, ny], color=cols[i], lw=2)
    ax.plot(cx, cy, "o", color=cols[i], ms=4)
    cx, cy = nx, ny
ax.plot(cx, cy, "o", color=RED, ms=7, zorder=5)
# 오른쪽: 높이를 가로로 펼침
off = 0.6
xs = np.linspace(0, 2 * pi, 2000)
ys = square_sum(xs, 3)
ax.plot(off + xs, ys, color=PURPLE, lw=1.8, label=r"부분합 $\frac{4}{\pi}(\sin x + \frac{\sin 3x}{3} + \frac{\sin 5x}{5})$")
ax.plot([off, off + pi], [1, 1], color=BLACK, lw=2.2, label="사각파")
ax.plot([off + pi, off + 2 * pi], [-1, -1], color=BLACK, lw=2.2)
ax.plot(off + x0, cy, "o", color=RED, ms=7, zorder=5)
ax.plot([cx, off + x0], [cy, cy], color=RED, lw=1.2, ls="--")
ax.axhline(0, color=GRAY, lw=1)
ax.text(-2.2, -1.75, "원 3개: 빠르기 1, 3, 5배\n반지름 " + r"$\frac{4}{\pi},\ \frac{4}{3\pi},\ \frac{4}{5\pi}$", ha="center", va="top", fontsize=11, color="#333333")
ax.text(off + pi, -1.75, r"가로축: 각도 $x$ (0 → $2\pi$)", ha="center", va="top", fontsize=11, color="#333333")
ax.set_aspect("equal")
ax.set_xlim(-3.8, off + 2 * pi + 0.2); ax.set_ylim(-2.4, 2.0)
ax.set_xticks([]); ax.set_yticks([-1, 0, 1])
style(ax, "도는 원 세 개를 이어 붙이면 — 끝점의 높이가 부분합")
ax.legend(loc="upper right", frameon=False, fontsize=10.5)
fig.savefig(os.path.join(outdir, "fig-003.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# 그림 4: x^2 반복과 푸리에 부분합
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
x = np.linspace(-3 * pi, 3 * pi, 6001)
per = (x + pi) % (2 * pi) - pi
ax.plot(x, per ** 2, color=BLACK, lw=2.8, label=r"$x^2$ ($-\pi \sim \pi$ 를 반복)")
for N, c, ls in [(1, ORANGE, "--"), (3, GREEN, "--"), (10, BLUE, "-")]:
    s = pi ** 2 / 3 + sum(4 * (-1) ** n * np.cos(n * x) / n ** 2 for n in range(1, N + 1))
    lab = r"$\cos$ 항 %d개" % N
    ax.plot(x, s, color=c, lw=1.6, ls=ls, label=lab)
ax.axhline(pi ** 2, color=RED, ls=":", lw=1.4)
ax.text(-3 * pi + 0.1, pi ** 2 + 0.25, r"$\pi^2 \approx 9.87$", color=RED, fontsize=11)
ax.axhline(0, color=GRAY, lw=1)
pi_ticks(ax, -3, 3)
ax.set_xlim(-3 * pi, 3 * pi); ax.set_ylim(-1, 12.8)
style(ax, r"$x^2$ 를 반복한 함수와 푸리에 부분합")
ax.legend(loc="upper center", ncol=4, frameon=False, fontsize=10.5)
fig.savefig(os.path.join(outdir, "fig-004.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)
