import sys, os, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Wedge, Arc
from fractions import Fraction as F

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "dejavusans"
outdir = sys.argv[1]
os.makedirs(outdir, exist_ok=True)
ORANGE, GREEN, BLUE, PURPLE, BLACK, RED, GRAY = "#e8710a", "#1e8e3e", "#1a73e8", "#8e44c8", "#1a1a1a", "#d93025", "#808080"

def style(ax, title):
    ax.grid(True, color="#e6e6e6", lw=0.8)
    for s in ax.spines.values():
        s.set_color("#dddddd")
    ax.tick_params(colors="#333333", labelsize=11, length=0)
    ax.set_title(title, fontsize=14, fontweight="bold", loc="left", color="#333333", pad=12)

# ---------- 그림 1: 안쪽·바깥 정6각형, 정12각형
fig, axes = plt.subplots(1, 2, figsize=(9.3, 5.4), dpi=150)
t = np.linspace(0, 2*np.pi, 400)
for ax, n, inner, outer in [(axes[0], 6, 3.0000000, 3.4641016), (axes[1], 12, 3.1058285, 3.2153903)]:
    ax.set_aspect("equal"); ax.axis("off")
    ang = np.pi/2 + 2*np.pi*np.arange(n)/n
    R = 1/math.cos(math.pi/n)
    ax.add_patch(Polygon(np.c_[R*np.cos(ang + np.pi/n), R*np.sin(ang + np.pi/n)], closed=True, fill=False, ec=BLUE, lw=2))
    ax.add_patch(Polygon(np.c_[np.cos(ang), np.sin(ang)], closed=True, fill=False, ec=GREEN, lw=2))
    ax.plot(np.cos(t), np.sin(t), color=BLACK, lw=1.8)
    ax.plot([-1, 1], [0, 0], color=GRAY, lw=1, ls=":")
    ax.set_xlim(-1.25, 1.25); ax.set_ylim(-1.75, 1.25)
    ax.text(0, -1.33, f"정{n}각형", ha="center", fontsize=13, fontweight="bold", color="#333333")
    ax.text(0, -1.52, f"안쪽 둘레/지름 = {inner:.4f}", ha="center", fontsize=11, color=GREEN)
    ax.text(0, -1.70, f"바깥 둘레/지름 = {outer:.4f}", ha="center", fontsize=11, color=BLUE)
fig.suptitle("원 안팎의 정다각형으로 π 를 위아래에서 끼우기", x=0.08, ha="left", fontsize=14, fontweight="bold", color="#333333")
axes[0].text(0.03, 0.07, "지름", fontsize=10, color=GRAY, ha="center")
fig.savefig(os.path.join(outdir, "fig-001.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# ---------- 그림 2: 변의 수를 두 배로 — 피타고라스
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
ax.set_aspect("equal"); ax.axis("off")
half = math.radians(40)   # 반각 (보기 좋게 과장)
O = np.array([0, 0.0])
A = np.array([math.sin(-half), math.cos(half)]); B = np.array([math.sin(half), math.cos(half)])
C = np.array([0, 1.0]); H = np.array([0, math.cos(half)])
tt = np.linspace(np.pi/2 - 1.0, np.pi/2 + 1.0, 200)
ax.plot(np.cos(tt), np.sin(tt), color=BLACK, lw=2)
ax.plot([O[0], A[0]], [O[1], A[1]], color=GRAY, lw=1.4)
ax.plot([O[0], B[0]], [O[1], B[1]], color=GRAY, lw=1.4)
ax.plot([O[0], C[0]], [O[1], C[1]], color=GRAY, lw=1.4, ls="--")
ax.plot([A[0], B[0]], [A[1], B[1]], color=GREEN, lw=2.6)
ax.plot([A[0], C[0]], [A[1], C[1]], color=ORANGE, lw=2.6)
ax.plot([C[0], B[0]], [C[1], B[1]], color=ORANGE, lw=2.6, alpha=0.35)
for P, name, off in [(O, "O", (0, -0.07)), (A, "A", (-0.06, 0)), (B, "B", (0.06, 0)), (C, "C", (0, 0.06)), (H, "H", (0.06, -0.05))]:
    ax.plot(*P, "o", color=BLACK, ms=5, zorder=5)
    ax.text(P[0]+off[0], P[1]+off[1], name, fontsize=13, ha="center", va="center", color=BLACK)
ax.plot([H[0], H[0]+0.04, H[0]+0.04], [H[1]+0.04, H[1]+0.04, H[1]], color=BLACK, lw=1)
ax.text(0.22, H[1]-0.06, r"$\overline{AB} = s$" + "  (원래 변)", color=GREEN, fontsize=12, ha="left", va="top")
ax.text(-0.36, 0.92, r"$\overline{AC} = s'$" + "  (새 변)", color=ORANGE, fontsize=12, ha="right")
ax.text(-0.43, 0.33, "반지름 1", color=GRAY, fontsize=11, ha="center", va="center", rotation=-50)
ax.text(0.03, 0.38, r"$\overline{OH} = \sqrt{1 - (s/2)^2}$", color="#333333", fontsize=12, ha="left")
ax.text(0.04, 0.84, r"$\overline{HC} = 1 - \overline{OH}$", color="#333333", fontsize=11, ha="left", va="center")
ax.set_xlim(-1.15, 1.15); ax.set_ylim(-0.12, 1.12)
ax.set_title("변 AB 를 둘로 쪼개 변 AC 로 — 피타고라스 정리 두 번", fontsize=14, fontweight="bold", loc="left", color="#333333")
fig.savefig(os.path.join(outdir, "fig-002.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# ---------- 그림 3: 뉴턴의 넓이
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
ax.set_aspect("equal")
P = (0.5, math.sqrt(3)/2)
ax.add_patch(Wedge((0, 0), 1, 60, 90, fc=ORANGE, alpha=0.35, ec="none"))
ax.add_patch(Polygon([(0, 0), (0.5, 0), P], closed=True, fc=BLUE, alpha=0.35, ec="none"))
x = np.linspace(-1, 1, 400)
ax.plot(x, np.sqrt(1 - x**2), color=BLACK, lw=2.4, label=r"$y = \sqrt{1 - x^2}$ (반지름 1 인 반원)")
ax.plot([0, P[0]], [0, P[1]], color=GRAY, lw=1.2)
ax.plot([0.5, 0.5], [0, P[1]], color=GRAY, lw=1.2, ls="--")
ax.plot(*P, "o", color=BLACK, ms=6, zorder=5)
ax.text(P[0]+0.04, P[1]+0.03, r"$\left(\frac{1}{2},\ \frac{\sqrt{3}}{2}\right)$", fontsize=13, color=BLACK)
ax.add_patch(Arc((0, 0), 0.36, 0.36, theta1=60, theta2=90, color=ORANGE, lw=1.5))
ax.text(0.03, 0.22, r"$30°$", color=ORANGE, fontsize=11)
ax.text(0.13, 0.72, "부채꼴\n" + r"$\frac{\pi}{12}$", color=ORANGE, fontsize=13, ha="center", va="center", fontweight="bold")
ax.text(0.33, 0.17, "삼각형\n" + r"$\frac{\sqrt{3}}{8}$", color=BLUE, fontsize=13, ha="center", va="center", fontweight="bold")
ax.axhline(0, color=GRAY, lw=1); ax.axvline(0, color=GRAY, lw=1)
ax.set_xlim(-1.08, 1.08); ax.set_ylim(-0.08, 1.12)
ax.set_xticks([-1, -0.5, 0, 0.5, 1]); ax.set_xticklabels(["-1", "-1/2", "0", "1/2", "1"])
ax.set_yticks([0, 0.5, 1])
style(ax, "0 부터 1/2 까지 반원 아래 넓이 = 부채꼴 + 삼각형")
ax.legend(loc="upper left", frameon=False, fontsize=11)
fig.savefig(os.path.join(outdir, "fig-003.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# ---------- 그림 4: 세 방법 비교
def binom_half(k):
    c = F(1)
    for j in range(k): c *= (F(1, 2) - j)
    for j in range(1, k + 1): c /= j
    return c
from decimal import Decimal as D, getcontext
getcontext().prec = 60
PI = D("3.14159265358979323846264338327950288419716939937510582097494459")
s3 = D(3).sqrt()
N = list(range(1, 31))
leib, newt, mach = [], [], []
Sl, Sn = F(0), F(0)
def todec(f): return D(f.numerator) / D(f.denominator)
def atan_part(x, n): return sum(((-1)**k * x**(2*k+1) / (2*k+1) for k in range(n)), F(0))
for n in N:
    k = n - 1
    Sl += F((-1)**k, 2*k+1)
    Sn += binom_half(k) * (-1)**k * F(1, 2**(2*k+1) * (2*k+1))
    leib.append(float(abs(4*todec(Sl) - PI)))
    newt.append(float(abs(12*(todec(Sn) - s3/8) - PI)))
    mach.append(float(abs(4*todec(4*atan_part(F(1, 5), n) - atan_part(F(1, 239), n)) - PI)))
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
ax.plot(N, leib, "o-", color=ORANGE, lw=1.8, ms=4, label=r"라이프니츠  $\pi = 4\,(1 - \frac{1}{3} + \frac{1}{5} - \cdots)$")
ax.plot(N, newt, "o-", color=GREEN, lw=1.8, ms=4, label="뉴턴  (반원 넓이의 이항 급수)")
ax.plot(N, mach, "o-", color=BLUE, lw=1.8, ms=4, label=r"마친  $\pi = 16\,\arctan\,\frac{1}{5} - 4\,\arctan\,\frac{1}{239}$")
ax.set_yscale("log")
ax.set_xlim(0, 31); ax.set_ylim(1e-46, 10)
ticks = [1, 1e-5, 1e-10, 1e-15, 1e-20, 1e-25, 1e-30, 1e-35, 1e-40, 1e-45]
ax.set_yticks(ticks)
ax.set_yticklabels(["1"] + [rf"$10^{{-{e}}}$" for e in range(5, 46, 5)])
ax.minorticks_off()
ax.set_xlabel("사용한 항의 수 (마친은 두 arctan 급수에 각각 이만큼)", fontsize=11, color="#333333")
ax.set_ylabel("π 와의 오차", fontsize=11, color="#333333")
style(ax, "같은 항 수로 얼마나 정확해질까 — 세 급수 비교")
ax.legend(loc="lower left", frameon=False, fontsize=11)
fig.savefig(os.path.join(outdir, "fig-004.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)
print(leib[-1], newt[-1], mach[-1])
