"""matplotlib 공통 스타일 — 모든 글자를 lualatex + kotex 로 조판 (Manim mstyle.py 와 같은 글꼴).

xelatex 가 아니라 lualatex 인 이유: MiKTeX 25.12 에서 xelatex 의 PDF 변환(dvipdfmx)이 그림에 따라 비정상 종료됨.

한글: HY신명조(굵게는 HY견명조), 숫자·수식: LaTeX 기본(Computer Modern).
사용:  from mplstyle import *   (pyplot 을 불러오기 전에 이 파일을 먼저 import)
글자 안 특수문자 %, &, #, _ 는 LaTeX 라서 \\% 처럼 이스케이프해야 함. 숫자는 "$2.7146$" 처럼 $...$ 로 감쌈.
"""
import os
import matplotlib

matplotlib.use("pgf")
import matplotlib.pyplot as plt
from PIL import Image

# MiKTeX (사용자 설치) 를 PATH 에 추가
_MIKTEX = os.path.expandvars(r"%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64")
if os.path.isdir(_MIKTEX) and _MIKTEX not in os.environ["PATH"]:
    os.environ["PATH"] = _MIKTEX + os.pathsep + os.environ["PATH"]

plt.rcParams.update({
    "pgf.texsystem": "lualatex",  # xelatex 는 dvipdfmx 가 가끔 죽음
    "pgf.rcfonts": False,
    "pgf.preamble": (
        r"\usepackage{amsmath}\usepackage{kotex}"
        r"\setmainhangulfont{H2MJSM.TTF}[Path=C:/Windows/Fonts/, BoldFont=H2MJRE.TTF]"
    ),
    "font.family": "serif",
    "axes.formatter.use_mathtext": True,  # 눈금 숫자도 $...$ 수식으로
})

# ── 색 (Manim mstyle.py 와 같은 팔레트, 본문이 색 이름으로 그림을 설명함) ──
C_ORANGE = "#e8710a"
C_GREEN = "#1e8e3e"
C_BLUE = "#1a73e8"
C_PURPLE = "#8e44c8"
C_BLACK = "#1a1a1a"
C_RED = "#d93025"
C_GRAY = "#808080"
C_TEXT = "#333333"
C_GRID = "#e6e6e6"


def title(ax, text):
    """왼쪽 위 굵은 제목 (HY견명조)."""
    ax.set_title(r"\boldmath " + text, fontsize=14, fontweight="bold", loc="left", color=C_TEXT, pad=12)


def save(fig, path, dpi=200):
    """흰 배경으로 저장. 확장자가 .jpg 면 PNG 로 렌더한 뒤 JPG 로 바꿈 (pgf 백엔드는 JPG 를 직접 못 씀)."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    root, ext = os.path.splitext(path)
    if ext.lower() in (".jpg", ".jpeg"):
        tmp = root + ".tmp.png"
        fig.savefig(tmp, dpi=dpi, bbox_inches="tight", facecolor="white")
        Image.open(tmp).convert("RGB").save(path, quality=95)
        os.remove(tmp)
    else:
        fig.savefig(path, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
