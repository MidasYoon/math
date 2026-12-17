import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Arc

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "dejavusans"

out = sys.argv[1]

ORANGE, GREEN, BLUE, PURPLE, BLACK, GRAY = "#e8710a", "#1e8e3e", "#1a73e8", "#8e44c8", "#1a1a1a", "#808080"

fig, ax = plt.subplots(figsize=(7.2, 7.2), dpi=150)
ax.set_aspect("equal")
ax.set_xlim(-1.65, 1.65)
ax.set_ylim(-1.55, 1.65)
ax.axis("off")

# 축
ax.annotate("", xy=(1.55, 0), xytext=(-1.55, 0), arrowprops=dict(arrowstyle="->", color=GRAY, lw=1.2))
ax.annotate("", xy=(0, 1.5), xytext=(0, -1.45), arrowprops=dict(arrowstyle="->", color=GRAY, lw=1.2))
ax.text(1.57, -0.04, "실수축", ha="left", va="top", fontsize=11, color=GRAY)
ax.text(0.05, 1.52, "허수축", ha="left", va="bottom", fontsize=11, color=GRAY)

# 단위원
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=BLACK, lw=2.2)

# 반 바퀴(0 → π) 강조
t2 = np.linspace(0.02, np.pi - 0.02, 200)
ax.plot(1.13 * np.cos(t2), 1.13 * np.sin(t2), color=ORANGE, lw=1.6, ls="--")
ax.add_patch(FancyArrowPatch((1.13 * np.cos(np.pi - 0.15), 1.13 * np.sin(np.pi - 0.15)),
                             (1.13 * np.cos(np.pi - 0.02), 1.13 * np.sin(np.pi - 0.02)),
                             arrowstyle="-|>", mutation_scale=14, color=ORANGE, lw=1.6))
ax.text(-0.82, 1.05, r"반 바퀴 ($\theta=\pi$)", color=ORANGE, fontsize=11, ha="right")

# 일반 각 θ 의 점
th = np.pi / 3
px, py = np.cos(th), np.sin(th)
ax.plot([0, px], [0, py], color=BLUE, lw=2)
ax.plot([px, px], [0, py], color=BLUE, lw=1.2, ls=":")
ax.plot([0, px], [py, py], color=BLUE, lw=1.2, ls=":")
ax.add_patch(Arc((0, 0), 0.5, 0.5, theta1=0, theta2=np.degrees(th), color=BLUE, lw=1.5))
ax.text(0.30, 0.13, r"$\theta$", color=BLUE, fontsize=14)
ax.text(0.20, 0.47, "1", color=BLUE, fontsize=12, ha="right")
ax.plot(px, py, "o", color=BLUE, ms=8, zorder=5)
ax.text(px + 0.06, py + 0.05, r"$e^{i\theta}=(\cos\theta,\ \sin\theta)$", color=BLUE, fontsize=12, ha="left")
ax.text(px, -0.06, r"$\cos\theta$", color=BLUE, fontsize=11, ha="center", va="top")
ax.text(px + 0.04, py / 2, r"$\sin\theta$", color=BLUE, fontsize=11, ha="left", va="center")

# 네 기준점
pts = [
    (1, 0, r"$\theta=0$" + "\n" + r"$e^{i0}=1$", (0.08, -0.08), "left", "top", BLACK),
    (0, 1, r"$\theta=\frac{\pi}{2}$" + "\n" + r"$e^{i\pi/2}=i$", (-0.07, -0.07), "right", "top", GREEN),
    (-1, 0, r"$\theta=\pi$" + "\n" + r"$e^{i\pi}=-1$", (-0.08, -0.08), "right", "top", ORANGE),
    (0, -1, r"$\theta=\frac{3\pi}{2}$:  $e^{i3\pi/2}=-i$", (0.06, -0.06), "left", "top", PURPLE),
]
for x, y, label, (dx, dy), ha, va, c in pts:
    ax.plot(x, y, "o", color=c, ms=8, zorder=5)
    ax.text(x + dx, y + dy, label, color=c, fontsize=11.5, ha=ha, va=va)

# 시계 반대 방향 화살표
t3 = np.linspace(np.radians(-60), np.radians(-20), 50)
ax.plot(0.82 * np.cos(t3), 0.82 * np.sin(t3), color=GRAY, lw=1.4)
ax.add_patch(FancyArrowPatch((0.82 * np.cos(np.radians(-24)), 0.82 * np.sin(np.radians(-24))),
                             (0.82 * np.cos(np.radians(-14)), 0.82 * np.sin(np.radians(-14))),
                             arrowstyle="-|>", mutation_scale=12, color=GRAY))
ax.text(0.3, -0.30, r"$\theta$ 가 커지면" + "\n시계 반대 방향", color=GRAY, fontsize=10, ha="center", va="top")

ax.set_title(r"복소평면의 단위원 위를 도는 $e^{i\theta}$", fontsize=14, fontweight="bold", loc="left", color="#333333")
fig.savefig(out, bbox_inches="tight", facecolor="white")
