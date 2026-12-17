import sys, os, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle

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

# 그림 1: e^{-x^2} 아래 넓이
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
x = np.linspace(-3.5, 3.5, 600)
y = np.exp(-x**2)
ax.fill_between(x, y, color=BLUE, alpha=0.18, lw=0)
ax.plot(x, y, color=BLACK, lw=2.6, label=r"$y = e^{-x^2}$")
ax.text(0, 0.35, "칠한 넓이 전체\n" + r"$=\sqrt{\pi} \approx 1.7725$", ha="center", va="center", fontsize=14, color=BLUE)
ax.annotate("x = 0 에서 높이 1", (0, 1), textcoords="offset points", xytext=(18, -4), fontsize=11, color="#333333")
ax.plot(0, 1, "o", color=BLACK, ms=6, zorder=5)
ax.annotate("양쪽 끝으로 갈수록\n빠르게 0 에 붙음", (2.2, math.exp(-2.2**2)), textcoords="offset points", xytext=(10, 40),
            fontsize=11, color="#333333", arrowprops=dict(arrowstyle="->", color=GRAY))
ax.axhline(0, color=GRAY, lw=1)
ax.set_xlim(-3.5, 3.5); ax.set_ylim(-0.05, 1.15)
style(ax, "종 모양 곡선 e^(−x²) 와 그 아래 넓이")
ax.set_title(r"종 모양 곡선 $e^{-x^2}$ 와 그 아래 넓이", fontsize=14, fontweight="bold", loc="left", color="#333333", pad=12)
ax.legend(loc="upper left", frameon=False, fontsize=12)
fig.savefig(os.path.join(outdir, "fig-001.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# 그림 2: 언덕 z = e^{-(x^2+y^2)} — 3D 와 등고선
fig = plt.figure(figsize=(11, 5.4), dpi=150)
ax1 = fig.add_subplot(1, 2, 1, projection="3d")
g = np.linspace(-2.2, 2.2, 120)
X, Y = np.meshgrid(g, g)
Z = np.exp(-(X**2 + Y**2))
ax1.plot_surface(X, Y, Z, cmap="Blues", rstride=2, cstride=2, linewidth=0, antialiased=True, alpha=0.95, vmin=-0.3, vmax=1.1)
ax1.set_xlabel("x", fontsize=11); ax1.set_ylabel("y", fontsize=11)
ax1.set_xticks([-2, 0, 2]); ax1.set_yticks([-2, 0, 2]); ax1.set_zticks([0, 0.5, 1])
ax1.view_init(elev=28, azim=-55)
ax1.set_title(r"언덕 — 높이 $z = e^{-(x^2+y^2)}$", fontsize=14, fontweight="bold", loc="left", color="#333333")
ax2 = fig.add_subplot(1, 2, 2)
lv = [0.1, 0.3, 0.5, 0.7, 0.9]
cs = ax2.contour(X, Y, Z, levels=lv, colors=[BLUE], linewidths=1.6)
ax2.clabel(cs, fmt=lambda v: f"높이 {v:.1f}", fontsize=9, inline=True)
ax2.axhline(0, color=GRAY, lw=1); ax2.axvline(0, color=GRAY, lw=1)
ax2.set_aspect("equal"); ax2.set_xlim(-2.2, 2.2); ax2.set_ylim(-2.2, 2.2)
style(ax2, "위에서 본 등고선 — 모두 원")
ax2.set_xlabel("x", fontsize=11); ax2.set_ylabel("y", fontsize=11)
fig.tight_layout(w_pad=3)
fig.savefig(os.path.join(outdir, "fig-002.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# 그림 3: 고리로 자르기
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
for r in np.arange(0.25, 2.01, 0.25):
    ax.add_patch(Circle((0, 0), r, fill=False, color="#bbbbbb", lw=1))
r0, dr = 1.25, 0.25
ax.add_patch(Wedge((0, 0), r0 + dr, 0, 360, width=dr, color=ORANGE, alpha=0.55, lw=0))
ax.plot([0, r0 * math.cos(math.radians(130))], [0, r0 * math.sin(math.radians(130))], color=BLUE, lw=2)
ax.text(-0.55, 0.30, r"$r$", fontsize=15, color=BLUE)
ax.plot(0, 0, "o", color=BLACK, ms=5)
# dr 표시
ax.annotate("", xy=(r0 + dr + 0.02, 0), xytext=(r0 - 0.02, 0), arrowprops=dict(arrowstyle="<->", color=BLACK, lw=1.6, shrinkA=0, shrinkB=0))
ax.text(r0 + dr / 2, 0.1, r"$dr$", fontsize=14, color=BLACK, ha="center", va="bottom")
ax.annotate(r"두께 $dr$", (r0 + dr + 0.03, 0.03), xytext=(2.25, 1.1),
            fontsize=13, color=BLACK, arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))
ax.annotate(r"둘레 $2\pi r$", ((r0 + dr / 2) * math.cos(math.radians(-60)), (r0 + dr / 2) * math.sin(math.radians(-60))),
            xytext=(2.25, -1.2), fontsize=13, color=ORANGE, arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))
ax.text(2.25, -0.15, "고리 바닥 넓이\n" + r"$\approx 2\pi r \times dr$", fontsize=13, color="#333333", va="center")
ax.set_aspect("equal"); ax.set_xlim(-2.2, 3.9); ax.set_ylim(-2.15, 2.15); ax.axis("off")
ax.set_title("언덕을 위에서 보고 얇은 고리로 자르기", fontsize=14, fontweight="bold", loc="left", color="#333333", pad=12)
fig.savefig(os.path.join(outdir, "fig-003.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# 그림 4: e^{-x^2} 와 e^{-x^2/2}
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
x = np.linspace(-4.5, 4.5, 800)
ax.fill_between(x, np.exp(-x**2 / 2), color=GREEN, alpha=0.15, lw=0)
ax.fill_between(x, np.exp(-x**2), color=BLUE, alpha=0.22, lw=0)
ax.plot(x, np.exp(-x**2), color=BLUE, lw=2.2, label=r"$e^{-x^2}$  넓이 $\sqrt{\pi} \approx 1.7725$")
ax.plot(x, np.exp(-x**2 / 2), color=GREEN, lw=2.2, label=r"$e^{-t^2/2}$  넓이 $\sqrt{2\pi} \approx 2.5066$")
for xv in (0.5, 1.0):
    y0 = math.exp(-xv**2)
    ax.annotate("", xy=(xv * math.sqrt(2), y0), xytext=(xv, y0), arrowprops=dict(arrowstyle="->", color=GRAY, lw=1.3))
ax.text(1.6, 0.62, r"가로로 $\sqrt{2}$ 배 늘이기", fontsize=12, color="#333333")
ax.axhline(0, color=GRAY, lw=1)
ax.set_xlim(-4.5, 4.5); ax.set_ylim(-0.05, 1.15)
style(ax, r"가로로 $\sqrt{2}$ 배 늘이면 넓이도 $\sqrt{2}$ 배")
ax.legend(loc="upper left", frameon=False, fontsize=12)
fig.savefig(os.path.join(outdir, "fig-004.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)
