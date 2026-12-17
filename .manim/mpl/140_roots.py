"""140 n차 방정식의 근과 복소평면 — 그림 1~6 (matplotlib)
사용: python 140_roots.py <출력 폴더>
"""
import sys, os, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "cm"

outdir = sys.argv[1]
os.makedirs(outdir, exist_ok=True)
ORANGE, GREEN, BLUE, PURPLE, BLACK, RED, GRAY = "#e8710a", "#1e8e3e", "#1a73e8", "#8e44c8", "#1a1a1a", "#d93025", "#808080"
TXT = "#333333"


def style(ax):
    ax.grid(True, color="#e6e6e6", lw=0.8)
    for s in ax.spines.values():
        s.set_color("#dddddd")
    ax.tick_params(colors=TXT, labelsize=10, length=0)
    ax.axhline(0, color="#555555", lw=1.2, zorder=1)
    ax.axvline(0, color="#555555", lw=1.2, zorder=1)


def plane(ax, R=2.5, ticks=True):
    style(ax)
    ax.set_xlim(-R, R)
    ax.set_ylim(-R, R)
    ax.set_aspect("equal")
    n = int(R)
    ax.set_xticks(range(-n, n + 1))
    ax.set_yticks(range(-n, n + 1))
    ax.set_yticklabels([("" if k == 0 else (r"$i$" if k == 1 else (r"$-i$" if k == -1 else rf"${k}i$"))) for k in range(-n, n + 1)])
    if not ticks:
        ax.set_xticklabels([])
        ax.set_yticklabels([])
    ax.set_xlabel("실수축", fontsize=10, color=GRAY)
    ax.set_ylabel("허수축", fontsize=10, color=GRAY)


def two(title):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 5.2), dpi=150, gridspec_kw={"width_ratios": [1.15, 1]})
    fig.suptitle(title, fontsize=14, fontweight="bold", x=0.02, ha="left", color=TXT)
    return fig, a1, a2


def save(fig, n):
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, f"fig-{n:03d}.png"), bbox_inches="tight", facecolor="white")
    plt.close(fig)


def case(n, title, fn, xr, yr, real, cpx, eq, labels=()):
    fig, a1, a2 = two(title)
    xs = np.linspace(*xr, 800)
    ys = fn(xs)
    ys[(ys > yr[1] + 1) | (ys < yr[0] - 1)] = np.nan
    style(a1)
    a1.plot(xs, ys, color=BLUE, lw=2.2)
    a1.plot(real, [0] * len(real), "o", color=RED, ms=8, zorder=5)
    a1.set_xlim(*xr)
    a1.set_ylim(*yr)
    a1.set_title(eq, fontsize=12, color=BLUE)
    plane(a2)
    a2.plot(real, [0] * len(real), "o", color=RED, ms=9, zorder=5)
    for a, b in cpx:
        a2.plot(a, b, "o", color=BLUE, ms=9, zorder=5)
    for a, b, s, ha in labels:
        a2.annotate(s, (a, b), textcoords="offset points", xytext=(10 if ha == "left" else -10, 0),
                    ha=ha, va="center", fontsize=12, color=BLUE)
    a2.set_title("복소평면 위의 근", fontsize=12, color=TXT)
    return fig, a1, a2


# 그림 1: 실근만
fig, a1, a2 = case(1, "실근만 있는 경우 — 근 4개가 모두 실수축 위",
                   lambda x: (x + 2) * (x + 1) * (x - 1) * (x - 2), (-2.6, 2.6), (-3, 8),
                   [-2, -1, 1, 2], [], r"$f(x)=(x+2)(x+1)(x-1)(x-2)$")
save(fig, 1)

# 그림 2: 실근 + 허근
h = r"\frac{1}{2}"
fig, a1, a2 = case(2, "실근 2개 + 허근 2개 — 허근은 그래프에 보이지 않음",
                   lambda x: (x + 2) * (x + 1) * ((x - 1) ** 2 + 0.25), (-2.6, 2.2), (-1, 8),
                   [-2, -1], [(1, 0.5), (1, -0.5)], r"$f(x)=(x+2)(x+1)\{(x-1)^2+\frac{1}{4}\}$",
                   [(1, 0.5, rf"$1+{h}i$", "left"), (1, -0.5, rf"$1-{h}i$", "left")])
a1.annotate("닿지 못하고 다시 올라감", (0.92, 1.43), xytext=(1.0, 0.4), ha="center", fontsize=10, color=GRAY,
            arrowprops=dict(arrowstyle="->", color=GRAY))
save(fig, 2)

# 그림 3: 허근만
fig, a1, a2 = case(3, "허근만 있는 경우 — 그래프가 x 축과 만나지 않음",
                   lambda x: ((x + 1) ** 2 + 1) * ((x - 1) ** 2 + 0.25), (-2.6, 2.6), (-1, 8),
                   [], [(-1, 1), (-1, -1), (1, 0.5), (1, -0.5)], r"$f(x)=\{(x+1)^2+1\}\{(x-1)^2+\frac{1}{4}\}$",
                   [(-1, 1, r"$-1+i$", "right"), (-1, -1, r"$-1-i$", "right"),
                    (1, 0.5, rf"$1+{h}i$", "left"), (1, -0.5, rf"$1-{h}i$", "left")])
save(fig, 3)

# 그림 4: 뒤집은 포물선
fig, a1, a2 = two("뒤집은 포물선의 근 -1, 3 에서 허근 1 ± 2i 읽기")
style(a1)
xs = np.linspace(-2, 4, 400)
a1.axhline(4, color=GRAY, ls="--", lw=1.3)
a1.plot(xs, (xs - 1) ** 2 + 4, color=BLUE, lw=2.2, label=r"$y=(x-1)^2+4$")
a1.plot(xs, 4 - (xs - 1) ** 2, color=ORANGE, lw=2.2, label=r"$y=4-(x-1)^2$")
a1.plot([1], [4], "o", color=BLACK, ms=6, zorder=5)
a1.annotate(r"$(1,\,4)$", (1, 4), xytext=(6, 6), textcoords="offset points", fontsize=11)
a1.text(3.9, 4.2, r"$y=4$", color=GRAY, ha="right", fontsize=11)
a1.plot([-1, 3], [0, 0], "o", color=RED, ms=8, zorder=5)
for x0, x1 in [(-1, 1), (1, 3)]:
    a1.annotate("", (x1, -0.55), (x0, -0.55), arrowprops=dict(arrowstyle="<->", color=GREEN, lw=1.6))
    a1.text((x0 + x1) / 2, -0.45, "2", color=GREEN, ha="center", va="bottom", fontsize=12)
a1.plot([1, 1], [-0.9, 4], color=GRAY, ls=":", lw=1.2)
a1.set_xlim(-2, 4)
a1.set_ylim(-1, 9)
a1.legend(loc="upper center", frameon=True, fontsize=11)
a1.set_title("그래프", fontsize=12, color=TXT)
plane(a2, R=3.4)
a2.plot([-1, 3], [0, 0], color=GREEN, lw=2.5)
a2.plot([1, 1], [-2, 2], color=GREEN, lw=2.5)
th = np.linspace(math.pi, math.pi / 2, 60)
a2.plot(1 + 2 * np.cos(th), 2 * np.sin(th), color=GRAY, ls="--", lw=1.3)
th = np.linspace(0, -math.pi / 2, 60)
a2.plot(1 + 2 * np.cos(th), 2 * np.sin(th), color=GRAY, ls="--", lw=1.3)
a2.text(-1.2, 1.9, "90° 회전", color=GRAY, fontsize=11, ha="center")
a2.plot([-1, 3], [0, 0], "o", color=RED, ms=9, zorder=5)
a2.plot([1], [0], "o", color=BLACK, ms=5, zorder=5)
a2.plot([1, 1], [2, -2], "o", color=BLUE, ms=9, zorder=5)
a2.text(1.25, 2, r"$1+2i$", color=BLUE, va="center", fontsize=12)
a2.text(1.25, -2, r"$1-2i$", color=BLUE, va="center", fontsize=12)
a2.set_title("복소평면", fontsize=12, color=TXT)
save(fig, 4)

# 그림 5: 실근에서 그은 접선
fig, a1, a2 = two("실근 (-1, 0) 에서 그은 접선 — 접점 x = 1, 기울기 4 = 2²")
style(a1)
xs = np.linspace(-2, 3, 400)
ys = (xs + 1) * ((xs - 1) ** 2 + 4)
ys[ys > 23] = np.nan
a1.plot(xs, 4 * (xs + 1), color=ORANGE, lw=1.8, label=r"접선 $y=4(x+1)$")
a1.plot(xs, ys, color=BLUE, lw=2.2, label=r"$y=(x+1)\{(x-1)^2+4\}$")
a1.plot([1, 1], [0, 8], color=GREEN, ls="--", lw=1.3)
a1.plot([-1], [0], "o", color=RED, ms=8, zorder=5)
a1.plot([1], [8], "o", color=GREEN, ms=8, zorder=5)
a1.annotate(r"$(1,\,8)$", (1, 8), xytext=(8, -14), textcoords="offset points", color=GREEN, fontsize=12)
a1.annotate(r"$(-1,\,0)$", (-1, 0), xytext=(-50, 8), textcoords="offset points", color=RED, fontsize=12)
a1.set_xlim(-2, 3)
a1.set_ylim(-6, 22)
a1.legend(loc="upper left", fontsize=10)
a1.set_title("그래프", fontsize=12, color=TXT)
plane(a2)
a2.plot([-1], [0], "o", color=RED, ms=9, zorder=5)
a2.plot([1, 1], [2, -2], "o", color=BLUE, ms=9, zorder=5)
a2.text(1.2, 2, r"$1+2i$", color=BLUE, va="center", fontsize=12)
a2.text(1.2, -2, r"$1-2i$", color=BLUE, va="center", fontsize=12)
a2.text(-1, 0.25, r"$-1$", color=RED, ha="center", fontsize=12)
a2.set_title("복소평면", fontsize=12, color=TXT)
save(fig, 5)

# 그림 6: z^n = 1
fig, axs = plt.subplots(1, 2, figsize=(10.5, 5.4), dpi=150)
fig.suptitle("$z^n = 1$ 의 근은 단위원 위 정 n 각형의 꼭짓점", fontsize=14, fontweight="bold", x=0.02, ha="left", color=TXT)
for ax, n in zip(axs, [5, 6]):
    plane(ax, R=1.5, ticks=False)
    t = np.linspace(0, 2 * math.pi, 300)
    ax.plot(np.cos(t), np.sin(t), color=GRAY, lw=1.3)
    k = np.arange(n + 1)
    px, py = np.cos(2 * math.pi * k / n), np.sin(2 * math.pi * k / n)
    ax.plot(px, py, color=BLUE, lw=2)
    for x, y in zip(px[:-1], py[:-1]):
        ax.plot(x, y, "o", color=RED if abs(y) < 1e-9 else BLUE, ms=9, zorder=5)
    a = np.linspace(0, 2 * math.pi / n, 40)
    ax.plot(0.3 * np.cos(a), 0.3 * np.sin(a), color=GREEN, lw=1.5)
    ax.plot([0, px[1]], [0, py[1]], color=GREEN, lw=1.3)
    ax.text(0.45 * math.cos(math.pi / n), 0.45 * math.sin(math.pi / n), rf"$\frac{{2\pi}}{{{n}}}$", color=GREEN, fontsize=13,
            ha="center", va="center")
    ax.text(1.08, -0.15, "$1$", color=RED, fontsize=13)
    if n == 6:
        ax.text(-1.08, -0.15, "$-1$", color=RED, fontsize=13, ha="right")
    ax.set_title(rf"$z^{n} = 1$  (근 {n}개)", fontsize=12, color=TXT)
save(fig, 6)

# 그림 7: 근의 삼각형, 무게중심, f' 의 근 = 슈타이너 내접 타원의 초점
fig, ax = plt.subplots(figsize=(9.3, 5.6), dpi=150)
fig.suptitle("세 근의 삼각형 안에 있는 무게중심과 $f'$ 의 근 (내접 타원의 초점)", fontsize=14, fontweight="bold",
             x=0.02, ha="left", color=TXT)
plane(ax, R=2.5)
z = np.array([-1 + 0j, 1 + 2j, 1 - 2j])
G = z.mean()
tri = np.append(z, z[0])
ax.fill(tri.real, tri.imag, color=BLUE, alpha=0.08)
ax.plot(tri.real, tri.imag, color=BLUE, lw=1.8)
t = np.linspace(0, 2 * math.pi, 300)
ell = G + (z[0] - G) / 2 * np.cos(t) + (z[2] - z[1]) / (2 * math.sqrt(3)) * np.sin(t)
ax.plot(ell.real, ell.imag, color=PURPLE, lw=2, label="내접 타원 (세 변의 중점에서 접함)")
mids = [(z[i] + z[(i + 1) % 3]) / 2 for i in range(3)]
ax.plot([m.real for m in mids], [m.imag for m in mids], "o", color=PURPLE, ms=5, zorder=5)
crit = np.roots([3, -2, 3])
ax.plot(crit.real, crit.imag, "*", color=GREEN, ms=15, zorder=6, label=r"$f'(x)=0$ 의 근 = 타원의 초점")
ax.plot([G.real], [G.imag], "o", color=ORANGE, ms=9, zorder=6, label=r"무게중심 $\frac{1}{3}$ (변곡점)")
ax.plot([-1], [0], "o", color=RED, ms=9, zorder=5)
ax.plot([1, 1], [2, -2], "o", color=BLUE, ms=9, zorder=5)
ax.text(-1.1, 0.2, r"$-1$", color=RED, ha="right", fontsize=13)
ax.text(1.15, 2, r"$1+2i$", color=BLUE, va="center", fontsize=13)
ax.text(1.15, -2, r"$1-2i$", color=BLUE, va="center", fontsize=13)
ax.text(1.15, 0.94, r"$\frac{1+2\sqrt{2}\,i}{3}$", color=GREEN, va="center", fontsize=13)
ax.text(1.15, -0.94, r"$\frac{1-2\sqrt{2}\,i}{3}$", color=GREEN, va="center", fontsize=13)
ax.legend(loc="center left", bbox_to_anchor=(1.02, 0.5), frameon=False, fontsize=11)
save(fig, 7)

# 그림 8: x^3 - 3x + c 에서 c 를 0 → 4 로 키울 때 근의 움직임
fig, a1, a2 = two("상수항을 키우면 두 실근이 만나 위아래로 갈라짐 ($x^3 - 3x + c$)")
style(a1)
xs = np.linspace(-2.6, 2.6, 400)
for c, col in [(0, BLUE), (2, GREEN), (3, ORANGE)]:
    a1.plot(xs, xs ** 3 - 3 * xs + c, color=col, lw=2, label=f"$c = {c}$")
a1.plot([1], [0], "o", color=GREEN, ms=8, zorder=5)
a1.set_xlim(-2.6, 2.6)
a1.set_ylim(-4, 7)
a1.legend(loc="upper left", fontsize=11)
a1.set_title("그래프 $y = x^3 - 3x + c$", fontsize=12, color=TXT)
plane(a2, R=2.5)
cs = np.linspace(0, 4, 400)
R = np.array([np.sort_complex(np.roots([1, 0, -3, c])) for c in cs])
for k in range(3):
    a2.plot(R[:, k].real, R[:, k].imag, ".", color=GRAY, ms=1.5)
for c, col in [(0, BLUE), (2, GREEN), (3, ORANGE)]:
    r = np.roots([1, 0, -3, c])
    a2.plot(r.real, r.imag, "o", color=col, ms=9, zorder=5)
a2.annotate("중근 $1$", (1, 0), xytext=(1.3, 0.5), fontsize=11, color=GREEN, arrowprops=dict(arrowstyle="->", color=GREEN))
a2.set_title("근이 움직이는 길 ($c$: $0 \\to 4$)", fontsize=12, color=TXT)
save(fig, 8)

# ── 8절: 모든 경우를 한 그림으로 ──
from matplotlib.colors import hsv_to_rgb
from matplotlib.lines import Line2D

CASES = [
    ("실근만", np.poly([-2, -1, 1, 2])),
    ("실근 + 허근", np.poly([-2, -1, 1 + 0.5j, 1 - 0.5j]).real),
    ("허근만", np.poly([-1 + 1j, -1 - 1j, 1 + 0.5j, 1 - 0.5j]).real),
]
RR = 2.6
gx = np.linspace(-RR, RR, 701)
gy = np.linspace(-RR, RR, 700)  # 짝수 개라 y = 0 을 지나지 않음
X, Y = np.meshgrid(gx, gy)
Z = X + 1j * Y


def roots_split(p):
    r = np.roots(p)
    real = [z.real for z in r if abs(z.imag) < 1e-9]
    cpx = [z for z in r if abs(z.imag) >= 1e-9]
    return real, cpx


def crit_real(p):
    return [z.real for z in np.roots(np.polyder(p)) if abs(z.imag) < 1e-9]


# 그림 9: Re f = 0 (보라), Im f = 0 (주황) 지도
fig, axs = plt.subplots(1, 3, figsize=(13, 5.0), dpi=150)
fig.suptitle("근 = 보라 곡선($\\mathrm{Re}\\,f=0$)과 주황 곡선($\\mathrm{Im}\\,f=0$)이 만나는 점 — 4차식의 세 경우",
             fontsize=14, fontweight="bold", x=0.01, ha="left", color=TXT)
for ax, (name, p) in zip(axs, CASES):
    W = np.polyval(p, Z)
    ax.contour(X, Y, W.imag, [0], colors=ORANGE, linewidths=2.2)
    ax.contour(X, Y, W.real, [0], colors=PURPLE, linewidths=2.2)
    ax.set_xlim(-RR, RR)
    ax.set_ylim(-RR, RR)
    ax.set_aspect("equal")
    ax.grid(True, color="#eeeeee", lw=0.8)
    for s in ax.spines.values():
        s.set_color("#dddddd")
    ax.tick_params(colors=TXT, labelsize=9, length=0)
    ax.set_yticks([-2, -1, 0, 1, 2])
    ax.set_yticklabels([r"$-2i$", r"$-i$", "0", r"$i$", r"$2i$"])
    real, cpx = roots_split(p)
    for c in crit_real(p):
        ax.plot(c, 0, "o", color=BLACK, ms=5, zorder=6)
    ax.plot(real, [0] * len(real), "o", color=RED, ms=10, zorder=7)
    ax.plot([z.real for z in cpx], [z.imag for z in cpx], "o", color=BLUE, ms=10, zorder=7)
    ax.set_title(name, fontsize=13, color=TXT)
handles = [Line2D([], [], color=PURPLE, lw=2.2, label=r"$\mathrm{Re}\,f(z)=0$"),
           Line2D([], [], color=ORANGE, lw=2.2, label=r"$\mathrm{Im}\,f(z)=0$ (실수축 전체 포함)"),
           Line2D([], [], color=RED, marker="o", ls="", ms=9, label="실근"),
           Line2D([], [], color=BLUE, marker="o", ls="", ms=9, label="허근"),
           Line2D([], [], color=BLACK, marker="o", ls="", ms=5, label="실수 그래프의 극값 위치")]
fig.legend(handles=handles, loc="lower center", ncol=5, frameon=False, fontsize=11, bbox_to_anchor=(0.5, -0.06))
fig.tight_layout()
save(fig, 9)

# 그림 11: 색칠 그림 (편각 → 색)
fig, axs = plt.subplots(1, 3, figsize=(13, 4.9), dpi=150)
fig.suptitle("색이 모두 모이는 점이 근 — 근 주위를 돌면 색이 한 바퀴 돎", fontsize=14, fontweight="bold",
             x=0.01, ha="left", color=TXT)
for ax, (name, p) in zip(axs, CASES):
    W = np.polyval(p, Z)
    H = (np.angle(W) / (2 * math.pi)) % 1.0
    L = np.log(np.abs(W) + 1e-12)
    V = 0.78 + 0.22 * (L - np.floor(L))  # 크기 등고 줄무늬
    rgb = hsv_to_rgb(np.dstack([H, np.full_like(H, 0.75), V]))
    ax.imshow(rgb, extent=[-RR, RR, -RR, RR], origin="lower")
    ax.axhline(0, color="white", lw=1)
    ax.axvline(0, color="white", lw=1)
    real, cpx = roots_split(p)
    ax.plot(real, [0] * len(real), "o", mfc="none", mec=BLACK, ms=12, mew=1.8)
    ax.plot([z.real for z in cpx], [z.imag for z in cpx], "o", mfc="none", mec=BLACK, ms=12, mew=1.8)
    ax.set_yticks([-2, -1, 0, 1, 2])
    ax.set_yticklabels([r"$-2i$", r"$-i$", "0", r"$i$", r"$2i$"])
    ax.tick_params(colors=TXT, labelsize=9, length=0)
    ax.set_title(name, fontsize=13, color=TXT)
fig.tight_layout()
save(fig, 11)

# 그림 10: 극솟값에서 세로로 뻗은 주황 갈래 위의 f 값 = 뒤집힌 그래프
p = CASES[1][1]
x0 = max(crit_real(p))  # x ≈ 0.9 의 극솟값
ys = np.linspace(0, 1.1, 400)
xs_b, vals = [], []
x = x0
for yv in ys:
    if yv > 0:
        for _ in range(30):  # Im f(x + iy) = 0 을 x 에 대해 뉴턴법
            g = np.polyval(p, x + 1j * yv).imag
            dg = np.polyval(np.polyder(p), x + 1j * yv).imag
            x -= g / dg
    xs_b.append(x)
    vals.append(np.polyval(p, x + 1j * yv).real)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.8), dpi=150, gridspec_kw={"width_ratios": [1.3, 1]})
fig.suptitle("실수 그래프의 극솟값에서 꺾여 나간 갈래 위에서는 그래프가 뒤집혀 $0$ 에 닿음",
             fontsize=14, fontweight="bold", x=0.01, ha="left", color=TXT)
style(a1)
xr = np.linspace(-2.6, 2.0, 400)
a1.plot(xr, np.polyval(p, xr), color=BLUE, lw=2.2)
a1.plot([-2, -1], [0, 0], "o", color=RED, ms=9, zorder=5)
a1.plot([x0], [np.polyval(p, x0)], "o", color=BLACK, ms=7, zorder=5)
a1.annotate(f"극솟값 $x \\approx {x0:.2f}$\n$x$ 축에 닿지 못함", (x0, np.polyval(p, x0)), xytext=(-1.2, 5),
            fontsize=11, color=TXT, arrowprops=dict(arrowstyle="->", color=GRAY))
a1.set_xlim(-2.6, 2.0)
a1.set_ylim(-1, 8)
a1.set_title("실수축 위: $y = f(x)$", fontsize=12, color=TXT)
style(a2)
a2.plot(ys, vals, color=ORANGE, lw=2.4)
a2.plot([0], [vals[0]], "o", color=BLACK, ms=7, zorder=5)
yb = 0.5
a2.plot([yb], [0], "o", color=BLUE, ms=10, zorder=6)
a2.annotate("허근 $1 + \\frac{1}{2}i$ 에 도착", (yb, 0), xytext=(0.55, 0.9), fontsize=11, color=BLUE,
            arrowprops=dict(arrowstyle="->", color=BLUE))
a2.set_xlim(0, 1.1)
a2.set_ylim(-2, 2)
a2.set_xlabel("극솟값에서 위로 올라간 높이 (허수부)", fontsize=11, color=TXT)
a2.set_title("주황 갈래 위: $f$ 의 값 (실수)", fontsize=12, color=TXT)
fig.tight_layout()
save(fig, 10)
print("x0", x0, "branch end x", xs_b[np.argmin(np.abs(ys - 0.5))])
