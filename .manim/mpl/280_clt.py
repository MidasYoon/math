"""280 중심극한정리 — 그림 1~6 (matplotlib, mplstyle)
사용: python 280_clt.py <출력 폴더>
"""
import sys, os, math
from mplstyle import *
import numpy as np

outdir = sys.argv[1]
FIGSIZE = (9.3, 5.4)


def out(n):
    return os.path.join(outdir, f"fig-{n:03d}.png")


def clean(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def normal(z):
    return np.exp(-z ** 2 / 2) / math.sqrt(2 * math.pi)


def conv_power(base, n):
    p = np.array([1.0])
    for _ in range(n):
        p = np.convolve(p, base)
    return p


ZTICKS = [-3, -2, -1, 0, 1, 2, 3]
NORMAL_KW = dict(color=C_BLACK, lw=2.0, ls="--")

# 그림 1: 주사위 n 개 — 합은 퍼지고, 평균은 모이고, 표준화하면 그대로
die = np.ones(6) / 6
MU, VAR = 3.5, 35 / 12
fig, axes = plt.subplots(1, 3, figsize=(10.5, 4.6))
cols = {1: C_BLUE, 4: C_ORANGE, 16: C_GREEN}
for n, c in cols.items():
    p = conv_power(die, n)
    s = np.arange(n, 6 * n + 1)
    lab = rf"$n = {n}$"
    axes[0].plot(s, p, "o-", color=c, ms=3, lw=1.3, label=lab)
    m = s / n
    axes[1].plot(m, p * n, "o-", color=c, ms=3, lw=1.3, label=lab)  # 밀도 = 확률 / 간격(1/n)
    sd = math.sqrt(n * VAR)
    z = (s - n * MU) / sd
    axes[2].plot(z, p * sd, "o-", color=c, ms=3, lw=1.3, label=lab)  # 밀도 = 확률 / 간격(1/sd)
zz = np.linspace(-3.5, 3.5, 300)
axes[2].plot(zz, normal(zz), **NORMAL_KW, label=r"정규분포")
title(axes[0], r"합 $X_1 + \cdots + X_n$")
title(axes[1], r"평균 $\bar X$")
title(axes[2], r"표준화한 $Z$")
axes[0].set_xlim(0, 80)
axes[0].set_xticks([0, 20, 40, 60, 80], [rf"${v}$" for v in (0, 20, 40, 60, 80)])
axes[0].set_yticks([0, 0.05, 0.1, 0.15], [r"$0$", r"$0.05$", r"$0.1$", r"$0.15$"])
axes[0].set_ylim(0, 0.19)
axes[1].set_xlim(0.5, 6.5)
axes[1].set_xticks(range(1, 7), [rf"${v}$" for v in range(1, 7)])
axes[1].set_ylim(0, 1.05)
axes[1].set_yticks([0, 0.5, 1], [r"$0$", r"$0.5$", r"$1$"])
axes[2].set_xlim(-3.5, 3.5)
axes[2].set_xticks(ZTICKS, [rf"${v}$" for v in ZTICKS])
axes[2].set_ylim(0, 0.52)
axes[2].set_yticks([0, 0.2, 0.4], [r"$0$", r"$0.2$", r"$0.4$"])
for ax in axes:
    ax.grid(True, color=C_GRID, lw=0.8)
    ax.set_axisbelow(True)
    clean(ax)
axes[0].legend(loc="upper right", fontsize=11, frameon=False)
axes[2].legend(loc="upper right", fontsize=10, frameon=False)
fig.tight_layout()
save(fig, out(1))


# 그림 2: 상자(균등분포)를 거듭 컨볼루션 — 표준화한 밀도 (어윈–홀 분포)
def irwin_hall_pdf(x, n):
    x = np.asarray(x, float)
    y = np.zeros_like(x)
    for k in range(n + 1):
        y += (-1) ** k * math.comb(n, k) * np.where(x > k, (x - k), 0.0) ** (n - 1)
    y /= math.factorial(n - 1)
    y[(x < 0) | (x > n)] = 0
    return y


fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"상자 모양을 거듭 컨볼루션하면 (표준화)")
z = np.linspace(-3.5, 3.5, 2001)
for n, c, lab in [(1, C_BLUE, r"$n = 1$ 상자"), (2, C_ORANGE, r"$n = 2$ 텐트"), (3, C_GREEN, r"$n = 3$")]:
    sd = math.sqrt(n / 12)
    x = n / 2 + z * sd
    if n == 1:
        y = np.where((x >= 0) & (x <= 1), 1.0, 0.0) * sd
    else:
        y = irwin_hall_pdf(x, n) * sd
    ax.plot(z, y, color=c, lw=2.5, label=lab)
ax.plot(z, normal(z), **NORMAL_KW, label=r"표준정규분포 $\frac{1}{\sqrt{2\pi}}e^{-z^2/2}$")
ax.set_xlim(-3.5, 3.5)
ax.set_ylim(0, 0.52)
ax.set_xticks(ZTICKS, [rf"${v}$" for v in ZTICKS])
ax.set_yticks([0, 0.1, 0.2, 0.3, 0.4], [r"$0$", r"$0.1$", r"$0.2$", r"$0.3$", r"$0.4$"])
ax.set_xlabel(r"$z$", fontsize=13)
ax.grid(True, color=C_GRID, lw=0.8)
ax.legend(loc="upper right", fontsize=12, frameon=False)
clean(ax)
save(fig, out(2))

# 그림 3: 지수분포(한쪽으로 치우침)를 거듭 컨볼루션 — 감마분포, 표준화
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"한쪽으로 치우친 지수분포에서 출발해도 (표준화)")
z = np.linspace(-3.5, 3.5, 2001)
for n, c in [(1, C_BLUE), (2, C_ORANGE), (5, C_GREEN), (30, C_PURPLE)]:
    sd = math.sqrt(n)
    x = n + z * sd
    y = np.where(x > 0, np.exp((n - 1) * np.log(np.where(x > 0, x, 1)) - x - math.lgamma(n)), 0.0) * sd
    if n == 1:
        y = np.where(x >= 0, np.exp(-np.where(x >= 0, x, 0)), 0.0) * sd
    ax.plot(z, y, color=c, lw=2.3, label=rf"$n = {n}$")
ax.plot(z, normal(z), **NORMAL_KW, label=r"표준정규분포")
ax.set_xlim(-3.5, 3.5)
ax.set_ylim(0, 1.05)
ax.set_xticks(ZTICKS, [rf"${v}$" for v in ZTICKS])
ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0], [r"$0$", r"$0.2$", r"$0.4$", r"$0.6$", r"$0.8$", r"$1$"])
ax.set_xlabel(r"$z$", fontsize=13)
ax.grid(True, color=C_GRID, lw=0.8)
ax.legend(loc="upper right", fontsize=12, frameon=False)
clean(ax)
save(fig, out(3))

# 그림 4: 이항분포 B(n, 0.1) 을 표준화 — 막대 넓이 = 확률
p = 0.1
fig, axes = plt.subplots(1, 3, figsize=(10.5, 4.6), sharey=True)
for ax, n, c in zip(axes, (10, 30, 100), (C_BLUE, C_ORANGE, C_GREEN)):
    k = np.arange(n + 1)
    pk = np.array([math.comb(n, int(i)) * p ** i * (1 - p) ** (n - i) for i in k])
    sd = math.sqrt(n * p * (1 - p))
    zk = (k - n * p) / sd
    w = 1 / sd
    keep = (zk > -4) & (zk < 4.2)
    ax.bar(zk[keep], pk[keep] / w, width=w * 0.9, color=c, alpha=0.85)
    zz = np.linspace(-3.5, 3.5, 300)
    ax.plot(zz, normal(zz), **NORMAL_KW)
    title(ax, rf"$B({n},\ 0.1)$")
    ax.set_xlim(-3.5, 3.5)
    ax.set_xticks(ZTICKS, [rf"${v}$" for v in ZTICKS])
    ax.set_xlabel(r"$z = \frac{X - np}{\sqrt{np(1-p)}}$", fontsize=12)
    ax.grid(True, axis="y", color=C_GRID, lw=0.8)
    ax.set_axisbelow(True)
    clean(ax)
axes[0].set_ylim(0, 0.52)
axes[0].set_yticks([0, 0.1, 0.2, 0.3, 0.4, 0.5], [r"$0$", r"$0.1$", r"$0.2$", r"$0.3$", r"$0.4$", r"$0.5$"])
axes[2].plot([], [], **NORMAL_KW, label=r"정규분포")
axes[2].legend(loc="upper right", fontsize=11, frameon=False)
fig.tight_layout()
save(fig, out(4))


# 그림 5: 바늘 1000 번 던지기를 1만 번 — 걸린 비율의 분포 (π 를 쓰지 않고 방향을 뽑음, 260 과 같은 방법)
def needles(rng, m):
    res = np.empty(m, bool)
    filled = 0
    while filled < m:
        k = int((m - filled) * 1.35) + 100
        u, v = rng.random(k), rng.random(k)
        r2 = u * u + v * v
        ok = (r2 > 0) & (r2 <= 1)
        v, r2 = v[ok], r2[ok]
        x = rng.random(len(v)) / 2
        h = x <= 0.5 * v / np.sqrt(r2)
        take = min(len(h), m - filled)
        res[filled:filled + take] = h[:take]
        filled += take
    return res


P = 2 / math.pi
NT, NE = 1000, 10000
rng = np.random.default_rng(2026)
ph = needles(rng, NT * NE).reshape(NE, NT).sum(axis=1) / NT
SD = math.sqrt(P * (1 - P) / NT)
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"바늘 $1000$ 번의 걸린 비율 (실험 $1$ 만 번)")
edges = (np.arange(575, 702, 3) - 0.5) / NT
ax.hist(ph, bins=edges, density=True, color=C_BLUE, alpha=0.55, edgecolor="white", lw=0.5, label=r"실험 결과")
xx = np.linspace(0.575, 0.70, 400)
ax.plot(xx, normal((xx - P) / SD) / SD, **NORMAL_KW, label=r"정규분포 (평균 $2/\pi$, 표준편차 $\sigma \approx 0.0152$)")
ax.axvline(P, color=C_RED, lw=1.8, ls="--", label=r"$2/\pi \approx 0.6366$")
for sgn in (-1, 1):
    ax.axvline(P + sgn * 2 * SD, color=C_GREEN, lw=2, label=r"$2/\pi \pm 2\sigma$" if sgn > 0 else None)
ax.set_xlim(0.575, 0.70)
ax.set_ylim(0, 28)
ax.set_xticks([0.58, 0.6, 0.62, 0.64, 0.66, 0.68, 0.7], [rf"${v}$" for v in ("0.58", "0.60", "0.62", "0.64", "0.66", "0.68", "0.70")])
ax.set_yticks([])
ax.set_xlabel(r"걸린 비율 $\frac{k}{1000}$", fontsize=13)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, fontsize=11, frameon=False)
clean(ax)
ax.spines["left"].set_visible(False)
save(fig, out(5))

# 그림 6: 푸리에 쪽에서 — 균등분포(분산 1) 의 φ(k/√n)^n 이 e^{-k²/2} 로
fig, ax = plt.subplots(figsize=FIGSIZE)
title(ax, r"푸리에 쪽에서 본 $n$ 개의 합 (표준화)")
k = np.linspace(-7, 7, 2001)
for n, c in [(1, C_BLUE), (2, C_ORANGE), (3, C_GREEN)]:
    a = math.sqrt(3) * k / math.sqrt(n)
    phi = np.where(np.abs(a) < 1e-12, 1.0, np.sin(a) / np.where(np.abs(a) < 1e-12, 1, a))
    ax.plot(k, phi ** n, color=c, lw=2.3, label=rf"$n = {n}$ : $\left(\varphi\!\left(\frac{{k}}{{\sqrt{{{n}}}}}\right)\right)^{{{n}}}$" if n > 1 else r"$n = 1$ : $\varphi(k) = \frac{\sin\sqrt{3}k}{\sqrt{3}k}$")
ax.plot(k, np.exp(-k ** 2 / 2), **NORMAL_KW, label=r"$e^{-k^2/2}$")
ax.axhline(0, color=C_BLACK, lw=0.8)
ax.set_xlim(-7, 7)
ax.set_ylim(-0.3, 1.25)
ax.set_xticks(range(-6, 7, 2), [rf"${v}$" for v in range(-6, 7, 2)])
ax.set_yticks([0, 0.5, 1], [r"$0$", r"$0.5$", r"$1$"])
ax.set_xlabel(r"파동의 빠르기 $k$", fontsize=13)
ax.grid(True, color=C_GRID, lw=0.8)
ax.legend(loc="upper right", fontsize=11, frameon=False)
clean(ax)
save(fig, out(6))
