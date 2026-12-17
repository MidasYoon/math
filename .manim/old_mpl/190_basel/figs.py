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
def style(ax, title):
    ax.grid(True, color="#e6e6e6", lw=0.8)
    for s in ax.spines.values(): s.set_color("#dddddd")
    ax.tick_params(colors="#333333", labelsize=11, length=0)
    ax.set_title(title, fontsize=14, fontweight="bold", loc="left", color="#333333", pad=12)
T = math.pi**2/6

# fig 1
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
N = 100000
ps = np.cumsum(1.0/np.arange(1, N+1)**2)
ns = np.unique(np.logspace(0, 5, 500).astype(int))
ax.plot(ns, ps[ns-1], color=BLUE, lw=2, label=r"부분합 $1 + 1/4 + 1/9 + \cdots + 1/N^2$")
ax.axhline(T, color=RED, ls="--", lw=1.6, label=r"$\pi^2/6 = 1.64493\cdots$")
for n, off in [(1,(10,2)),(10,(8,-6)),(100,(0,-14)),(1000,(0,-14)),(10000,(0,-14))]:
    v = ps[n-1]
    ax.plot(n, v, "o", color=BLUE, ms=7, zorder=5)
    ax.annotate(f"{v:.4f}", (n, v), textcoords="offset points", xytext=off,
                ha="left" if off[0] else "center", va="top", fontsize=10, color="#333333")
ax.set_xscale("log"); ax.set_xlim(0.7, 1.5e5); ax.set_ylim(0.95, 1.72)
ax.set_xticks([1,10,100,1e3,1e4,1e5]); ax.set_xticklabels(["1","10","100","1천","1만","10만"]); ax.minorticks_off()
ax.set_xlabel("더한 항의 개수 N", fontsize=11, color="#333333"); ax.set_ylabel("부분합", fontsize=11, color="#333333")
style(ax, "제곱의 역수를 더해 갈수록 π²/6 에 다가가는 부분합")
ax.legend(loc="lower right", frameon=False, fontsize=11)
fig.savefig(os.path.join(outdir, "fig-001.png"), bbox_inches="tight", facecolor="white"); plt.close(fig)

# fig 2
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
x = np.linspace(-13, 13, 2000)
ax.axhline(0, color=GRAY, lw=1); ax.axvline(0, color=GRAY, lw=1)
for K, c in [(1, ORANGE), (2, GREEN), (5, BLUE), (20, PURPLE)]:
    p = np.ones_like(x)
    for k in range(1, K+1): p *= 1 - x**2/(k*k*math.pi**2)
    ax.plot(x, p, color=c, lw=1.6, ls="--", label=f"괄호 {K}개")
ax.plot(x, np.sinc(x/math.pi), color=BLACK, lw=2.6, label=r"$\sin x\,/\,x$", zorder=4)
for k in (-4,-3,-2,-1,1,2,3,4):
    ax.plot(k*math.pi, 0, "o", color=RED, ms=6, zorder=6)
ax.set_xlim(-13, 13); ax.set_ylim(-0.6, 1.25)
ax.set_xticks([k*math.pi for k in range(-4,5)])
ax.set_xticklabels([r"$-4\pi$", r"$-3\pi$", r"$-2\pi$", r"$-\pi$", "0", r"$\pi$", r"$2\pi$", r"$3\pi$", r"$4\pi$"])
style(ax, "sin x / x 와 무한곱을 몇 개까지 곱한 근사")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.09), ncol=5, frameon=False, fontsize=10.5, handlelength=1.8, columnspacing=1.2)
fig.savefig(os.path.join(outdir, "fig-002.png"), bbox_inches="tight", facecolor="white"); plt.close(fig)

# fig 3 wallis
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
K = 10000
k = np.arange(1, K+1)
w = np.cumprod((2*k)**2/((2*k-1.0)*(2*k+1.0)))
ks = np.unique(np.logspace(0, 4, 400).astype(int))
ax.plot(ks, w[ks-1], color=GREEN, lw=2, label="월리스 곱을 k 번째 묶음까지 곱한 값")
ax.axhline(math.pi/2, color=RED, ls="--", lw=1.6, label=r"$\pi/2 = 1.5708\cdots$")
for n, off in [(1,(10,2)),(10,(0,-14)),(100,(0,-14)),(1000,(0,-14))]:
    v = w[n-1]; ax.plot(n, v, "o", color=GREEN, ms=7, zorder=5)
    ax.annotate(f"{v:.4f}", (n, v), textcoords="offset points", xytext=off, ha="left" if off[0] else "center", va="top", fontsize=10, color="#333333")
ax.set_xscale("log"); ax.set_xlim(0.7, 1.5e4); ax.set_ylim(1.28, 1.62)
ax.set_xticks([1,10,100,1e3,1e4]); ax.set_xticklabels(["1","10","100","1천","1만"]); ax.minorticks_off()
ax.set_xlabel("곱한 묶음의 개수 k", fontsize=11, color="#333333")
style(ax, "월리스 곱이 π/2 에 다가가는 모습")
ax.legend(loc="lower right", frameon=False, fontsize=11)
fig.savefig(os.path.join(outdir, "fig-003.png"), bbox_inches="tight", facecolor="white"); plt.close(fig)
