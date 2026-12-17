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
E = math.e


def style(ax, title):
    ax.grid(True, color="#e6e6e6", lw=0.8)
    for s in ax.spines.values():
        s.set_color("#dddddd")
    ax.tick_params(colors="#333333", labelsize=11, length=0)
    ax.set_title(title, fontsize=14, fontweight="bold", loc="left", color="#333333", pad=12)


# 그림 1: (1+1/n)^n 이 e 로 다가감
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
ns = np.unique(np.logspace(0, 7.6, 400).astype(int))
ax.plot(ns, (1 + 1 / ns) ** ns, color=BLUE, lw=2, label=r"$(1 + 1/n)^n$")
ax.axhline(E, color=RED, ls="--", lw=1.6, label=r"$e = 2.71828\cdots$")
marks = [(1, "1년에 한 번", 2.0, (10, 2)), (2, "반년마다", 2.25, (10, 2)), (4, "분기마다", 2.4414, (10, 2)),
         (12, "매달", 2.6130, (10, -2)), (365, "매일", 2.7146, (0, -14)), (8760, "매시간", 2.71813, (0, -14))]
for n, name, v, off in marks:
    ax.plot(n, v, "o", color=BLUE, ms=7, zorder=5)
    ax.annotate(f"{name}  {v:.4f}", (n, v), textcoords="offset points", xytext=off,
                ha="left" if off[0] else "center", va="top", fontsize=10, color="#333333")
ax.set_xscale("log")
ax.set_xlim(0.7, 4e7)
ax.set_ylim(1.85, 2.85)
ax.set_xticks([1, 10, 100, 1e3, 1e4, 1e5, 1e6, 1e7])
ax.set_xticklabels(["1", "10", "100", "1천", "1만", "10만", "100만", "1000만"])
ax.minorticks_off()
ax.set_xlabel("1년에 이자를 붙이는 횟수 n", fontsize=11, color="#333333")
ax.set_ylabel("1년 뒤 잔고 (원)", fontsize=11, color="#333333")
style(ax, "이자를 자주 붙일수록 e 에 다가가는 잔고")
ax.legend(loc="lower right", frameon=False, fontsize=11)
fig.savefig(os.path.join(outdir, "fig-001.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# 그림 2: 1년 동안의 잔고 계단
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
for n, c, name in [(1, ORANGE, "1년에 한 번 (n = 1)"), (12, GREEN, "매달 (n = 12)"), (52, BLUE, "매주 (n = 52)")]:
    ts = np.linspace(0, 1, n + 1)
    vals = (1 + 1 / n) ** np.arange(n + 1)
    ax.step(np.append(ts, 1.0), np.append(vals, vals[-1]), where="post", color=c, lw=1.8,
            label=f"{name} → {vals[-1]:.4f}")
t = np.linspace(0, 1, 300)
ax.plot(t, np.exp(t), color=BLACK, lw=2.6, label=r"연속 복리 $e^t$ → 2.7183")
ax.axhline(E, color=RED, ls="--", lw=1.2)
ax.text(0.02, E + 0.03, r"$e$", color=RED, fontsize=13)
ax.set_xlim(0, 1.02)
ax.set_ylim(0.9, 2.95)
ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
ax.set_xticklabels(["1월 1일", "3개월", "6개월", "9개월", "1년"])
ax.set_ylabel("잔고 (원)", fontsize=11, color="#333333")
style(ax, "원금 1원, 연 이율 100% — 1년 동안의 잔고")
ax.legend(loc="upper left", bbox_to_anchor=(0.0, 0.84), frameon=False, fontsize=11)
fig.savefig(os.path.join(outdir, "fig-002.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# 그림 3: 2^x, e^x, 3^x 와 x=0 에서의 접선
fig, ax = plt.subplots(figsize=(9.3, 5.4), dpi=150)
x = np.linspace(-1.5, 1.5, 300)
for a, c, name in [(2, GREEN, r"$2^x$"), (E, BLACK, r"$e^x$"), (3, PURPLE, r"$3^x$")]:
    k = math.log(a)
    lw = 2.6 if a == E else 1.8
    ax.plot(x, a ** x, color=c, lw=lw, label=f"{name}   (기울기 {k:.3f})" if a != E else f"{name}   (기울기 1)")
    xt = np.linspace(-1.2, 1.2, 10)
    ax.plot(xt, 1 + k * xt, color=c, lw=1.2, ls="--")
ax.plot(0, 1, "o", color=BLACK, ms=7, zorder=5)
ax.annotate("(0, 1)", (0, 1), textcoords="offset points", xytext=(-10, 8), ha="right", fontsize=11, color="#333333")
ax.axhline(0, color=GRAY, lw=1)
ax.axvline(0, color=GRAY, lw=1)
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-0.4, 3.6)
style(ax, "x = 0 에서의 접선 기울기 (점선) — 딱 1이 되는 밑이 e")
ax.legend(loc="upper left", frameon=False, fontsize=11)
fig.savefig(os.path.join(outdir, "fig-003.png"), bbox_inches="tight", facecolor="white")
plt.close(fig)
