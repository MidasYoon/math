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
G = np.vectorize(math.gamma)


def style(ax, title):
    ax.grid(True, color="#e6e6e6", lw=0.8)
    for s in ax.spines.values():
        s.set_color("#dddddd")
    ax.tick_params(colors="#333333", labelsize=11, length=0)
    ax.set_title(title, fontsize=14, fontweight="bold", loc="left", color="#333333", pad=12)


# 그림 1: 점 (n, n!) 과 그 사이를 지나는 곡선들
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
x = np.linspace(-0.3, 4.15, 600)
ax.plot(x, G(x + 1), color=BLACK, lw=2.6, label=r"감마 함수로 이은 곡선  $x! = \Gamma(x+1)$")
ax.plot(x, G(x + 1) + 1.2 * np.sin(np.pi * x) ** 2 * np.sin(2 * np.pi * x) * 1.6, color=ORANGE, lw=1.6, ls="--",
        label="같은 점을 지나는 다른 곡선 (규칙 ①② 를 어김)")
for n in range(5):
    v = math.factorial(n)
    ax.plot(n, v, "o", color=BLUE, ms=9, zorder=5)
    ax.annotate(f"{n}! = {v}", (n, v), textcoords="offset points", xytext=(-12, 8), ha="right", fontsize=11, color=BLUE)
h = math.sqrt(math.pi) / 2
ax.plot(0.5, h, "o", color=RED, ms=8, zorder=6)
ax.annotate(r"$(1/2)!\approx 0.886$", (0.5, h), textcoords="offset points", xytext=(-6, -24), ha="right", fontsize=11, color=RED)
ax.axhline(0, color=GRAY, lw=1)
ax.set_xlim(-0.4, 4.3)
ax.set_ylim(-2.2, 27)
ax.set_xlabel("x", fontsize=11, color="#333333")
style(ax, "점 (n, n!) 들을 매끄럽게 잇는 곡선 찾기")
ax.legend(loc="upper left", frameon=False, fontsize=11)
fig.savefig(os.path.join(outdir, "fig-001.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# 그림 2: 감마 함수 전체 모양
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
eps = 1e-3
segs = [(-4.5, -4), (-4, -3), (-3, -2), (-2, -1), (-1, 0), (0, 5)]
for i, (a, b) in enumerate(segs):
    xs = np.linspace(a + eps, b - eps if b != 5 else b, 1500)
    ax.plot(xs, G(xs), color=BLACK if a >= 0 else BLUE, lw=2.4,
            label=(r"$\Gamma(x)$  ($x > 0$)" if a == 0 else (r"$\Gamma(x)$  ($x < 0$)" if a == -1 else None)))
for k in range(0, 5):
    ax.axvline(-k, color=GRAY, ls=":", lw=1.4)
for n in range(1, 5):
    v = math.gamma(n)
    ax.plot(n, v, "o", color=ORANGE, ms=8, zorder=5)
    off, ha = {1: ((-6, -18), "right"), 2: ((6, -18), "left"), 3: ((8, -18), "left"), 4: ((-12, -4), "right")}[n]
    ax.annotate(f"Γ({n}) = {n-1}! = {v:.0f}", (n, v), textcoords="offset points", xytext=off,
                fontsize=10.5, color=ORANGE, ha=ha)
ax.plot(0.5, math.sqrt(math.pi), "o", color=RED, ms=7, zorder=5)
ax.annotate(r"$\Gamma(1/2)=\sqrt{\pi}$", (0.5, math.sqrt(math.pi)), textcoords="offset points", xytext=(8, 6), fontsize=11, color=RED)
ax.axhline(0, color=GRAY, lw=1)
ax.set_xlim(-4.5, 5)
ax.set_ylim(-6, 8)
ax.set_xticks(range(-4, 6))
ax.set_xlabel("x", fontsize=11, color="#333333")
style(ax, "감마 함수의 그래프 — 0, -1, -2, … 에서 무한대로 튄다")
ax.legend(loc="lower right", frameon=False, fontsize=11)
fig.savefig(os.path.join(outdir, "fig-002.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# 그림 3: t^n e^{-t} 와 종 모양 근사 (n=10)
n = 10
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
t = np.linspace(0, 30, 1000)
f = t ** n * np.exp(-t)
peak = n ** n * math.exp(-n)
bell = peak * np.exp(-(t - n) ** 2 / (2 * n))
ax.fill_between(t, f / 1e5, color=BLACK, alpha=0.08)
ax.plot(t, f / 1e5, color=BLACK, lw=2.6, label=r"$t^{10}e^{-t}$   (넓이 $= 10! = 3{,}628{,}800$)")
ax.plot(t, bell / 1e5, color=BLUE, lw=1.8, ls="--", label=r"종 모양 근사   (넓이 $\approx 3{,}598{,}696$)")
ax.axvline(n, color=RED, ls="--", lw=1.2)
ax.text(n + 0.3, peak / 1e5 * 1.03, r"꼭대기 $t = n = 10$", color=RED, fontsize=11)
ax.set_xlim(0, 30)
ax.set_ylim(0, peak / 1e5 * 1.15)
ax.set_xlabel("t", fontsize=11, color="#333333")
ax.set_ylabel("높이 (단위: 10만)", fontsize=11, color="#333333")
style(ax, r"10! 을 넓이로 가진 산 — 종 모양으로 근사하면 스털링 공식")
ax.legend(loc="upper right", frameon=False, fontsize=11)
fig.savefig(os.path.join(outdir, "fig-003.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)
