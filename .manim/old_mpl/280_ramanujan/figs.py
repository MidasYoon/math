import sys, os, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "dejavusans"
outdir = sys.argv[1]
ORANGE, GREEN, BLUE, PURPLE, BLACK, RED, GRAY = "#e8710a", "#1e8e3e", "#1a73e8", "#8e44c8", "#1a1a1a", "#d93025", "#808080"

def style(ax, title):
    ax.grid(True, color="#e6e6e6", lw=0.8)
    for s in ax.spines.values():
        s.set_color("#dddddd")
    ax.tick_params(colors="#333333", labelsize=11, length=0)
    ax.set_title(title, fontsize=14, fontweight="bold", loc="left", color="#333333", pad=12)

# 그림 1: 아벨 합 1 - 2x + 3x^2 - ...
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
x = np.linspace(0, 0.999, 600)
for N, c in [(2, ORANGE), (5, GREEN), (10, BLUE), (40, PURPLE)]:
    p = sum(((-1) ** k) * (k + 1) * x ** k for k in range(N))
    ax.plot(x, p, color=c, lw=1.6, ls="--", label=f"항 {N}개까지")
ax.plot(x, 1 / (1 + x) ** 2, color=BLACK, lw=2.6, label=r"$\dfrac{1}{(1+x)^2}$")
ax.axhline(0.25, color=RED, ls="--", lw=1.4)
ax.plot(1, 0.25, "o", color=RED, ms=8, zorder=6, clip_on=False)
ax.annotate("$x \\to 1$ 이면\n$\\frac{1}{4}$ 에 도착", (1, 0.25), textcoords="offset points", xytext=(10, 0),
            ha="left", va="center", fontsize=12, color=RED)
ax.axhline(0, color=GRAY, lw=1)
ax.set_xlim(0, 1.2)
ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
ax.set_ylim(-1.6, 2.1)
ax.set_xlabel("x", fontsize=11, color="#333333")
style(ax, r"$1 - 2x + 3x^2 - 4x^3 + \cdots$ 의 부분합과 $1/(1+x)^2$")
ax.legend(loc="upper left", frameon=False, fontsize=11, ncol=2)
fig.savefig(os.path.join(outdir, "fig-001.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# 그림 2: 1/(1-x) 와 급수 부분합, x=2 에서 -1
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
ax.axvspan(-1, 1, color=GREEN, alpha=0.08)
ax.text(0, 5.3, "급수가 성립하는 범위\n$-1 < x < 1$", ha="center", va="top", fontsize=11, color=GREEN)
xs = np.linspace(-1.6, 2.6, 1200)
for N, c in [(3, ORANGE), (6, BLUE), (12, PURPLE)]:
    p = sum(xs ** k for k in range(N))
    ax.plot(xs, p, color=c, lw=1.5, ls="--", label=f"$1 + x + \\cdots + x^{{{N-1}}}$")
for seg in [xs[xs < 0.985], xs[xs > 1.015]]:
    ax.plot(seg, 1 / (1 - seg), color=BLACK, lw=2.6, label=r"$\dfrac{1}{1-x}$" if seg[0] < 0 else None)
ax.axvline(1, color=RED, ls=":", lw=1.2)
ax.plot(2, -1, "o", color=RED, ms=8, zorder=6)
ax.annotate("x = 2 에서 함수값 $-1$\n(급수는 $1 + 2 + 4 + \\cdots$ 로 발산)", (2, -1), textcoords="offset points",
            xytext=(0, 40), ha="center", va="bottom", fontsize=11, color=RED,
            arrowprops=dict(arrowstyle="->", color=RED, lw=1, shrinkB=6))
ax.axhline(0, color=GRAY, lw=1)
ax.axvline(0, color=GRAY, lw=1)
ax.set_xlim(-1.6, 2.6)
ax.set_ylim(-4, 5.5)
ax.set_xlabel("x", fontsize=11, color="#333333")
style(ax, r"급수는 $x = 2$ 에서 무너져도, 함수 $1/(1-x)$ 는 값 $-1$ 을 가진다")
ax.legend(loc="upper left", frameon=False, fontsize=11)
fig.savefig(os.path.join(outdir, "fig-002.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# 그림 3: 실수 s 에 대한 zeta(s)
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
ax.axvspan(1, 4, color=GREEN, alpha=0.08)
ax.text(2.5, 3.85, "급수 $1 + \\frac{1}{2^s} + \\frac{1}{3^s} + \\cdots$ 가\n합이 되는 범위 ($s > 1$)", ha="center", va="top", fontsize=11, color=GREEN)
for lo, hi, lab in [(-4, 0.97, "해석적 연속으로 이어 붙인 부분"), (1.03, 4, "급수의 합")]:
    s = np.linspace(lo, hi, 600)
    z = np.array([float(mp.zeta(v)) for v in s])
    ax.plot(s, z, color=BLUE if hi < 1 else BLACK, lw=2.6, label=lab)
ax.axvline(1, color=RED, ls=":", lw=1.2)
ax.text(1.05, -1.75, "s = 1 에서 무한대", fontsize=10, color=RED, ha="left")
ax.plot(-1, -1 / 12, "o", color=RED, ms=8, zorder=6)
ax.annotate(r"$\zeta(-1) = -\frac{1}{12}$", (-1, -1 / 12), textcoords="offset points", xytext=(0, 18),
            ha="center", va="bottom", fontsize=13, color=RED)
ax.plot(2, math.pi ** 2 / 6, "o", color=PURPLE, ms=8, zorder=6)
ax.annotate(r"$\zeta(2) = \frac{\pi^2}{6}$", (2, math.pi ** 2 / 6), textcoords="offset points", xytext=(10, 6),
            ha="left", va="bottom", fontsize=13, color=PURPLE)
ax.plot(0, -0.5, "o", color=ORANGE, ms=7, zorder=6)
ax.annotate(r"$\zeta(0) = -\frac{1}{2}$", (0, -0.5), textcoords="offset points", xytext=(-8, -10),
            ha="right", va="top", fontsize=12, color=ORANGE)
ax.axhline(0, color=GRAY, lw=1)
ax.axvline(0, color=GRAY, lw=1)
ax.set_xlim(-4, 4)
ax.set_ylim(-2, 4)
ax.set_xlabel("s", fontsize=11, color="#333333")
style(ax, r"실수 $s$ 에 대한 제타 함수 $\zeta(s)$")
ax.legend(loc="upper left", frameon=False, fontsize=11)
fig.savefig(os.path.join(outdir, "fig-003.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)
