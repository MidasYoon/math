"""수학 산책 시리즈 공통 Manim 스타일.

사용:  from mstyle import *
렌더:  render.py <scene 파일> <출력 폴더>   (장면 클래스 이름 Fig001, Fig002 … → fig-001.png …)
"""
import os
from manim import *

# MiKTeX (사용자 설치) 를 PATH 에 추가
_MIKTEX = os.path.expandvars(r"%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64")
if os.path.isdir(_MIKTEX) and _MIKTEX not in os.environ["PATH"]:
    os.environ["PATH"] = _MIKTEX + os.pathsep + os.environ["PATH"]

# ── 화면: 기존 matplotlib 그림과 같은 가로세로비 9.3 : 5.4, 흰 배경 ──
config.background_color = WHITE
config.pixel_width = 1860
config.pixel_height = 1080
config.frame_height = 8.0
config.frame_width = 8.0 * 1860 / 1080

# ── 색 (기존 그림과 같은 팔레트, 본문이 색 이름으로 그림을 설명함) ──
C_ORANGE = "#e8710a"
C_GREEN = "#1e8e3e"
C_BLUE = "#1a73e8"
C_PURPLE = "#8e44c8"
C_BLACK = "#1a1a1a"
C_RED = "#d93025"
C_GRAY = "#808080"
C_TEXT = "#333333"
C_GRID = "#e6e6e6"
C_AXIS = "#555555"

# 글꼴: 한글은 HY신명조(굵게는 HY견명조), 숫자·수식은 LaTeX 기본(Computer Modern).
# 모든 글자를 xelatex + kotex 로 조판해서 한글과 수식의 기준선이 맞음.
TEX = TexTemplate(tex_compiler="xelatex", output_format=".xdv")
TEX.add_to_preamble(
    r"\usepackage{amsmath}\usepackage{kotex}"
    r"\setmainhangulfont{H2MJSM.TTF}[Path=C:/Windows/Fonts/, BoldFont=H2MJRE.TTF]"
)


def T(text, size=30, color=C_TEXT, bold=False, **kw):
    """한글 글자. 숫자·식은 $...$ 로 감싸면 LaTeX 수식으로 조판됨. 예: T("매일 $2.7146$")"""
    body = r"\textbf{\boldmath " + text + "}" if bold else text
    return Tex(body, font_size=size, color=color, tex_template=TEX, **kw)


def M(tex, size=36, color=C_TEXT, **kw):
    """수식."""
    return MathTex(tex, font_size=size, color=color, tex_template=TEX, **kw)


def title(text):
    """왼쪽 위 굵은 제목."""
    t = T(text, size=40, bold=True)
    t.to_corner(UL, buff=0.35)
    return t


def _fmt(v, d):
    return f"${v:.{d}f}$"


def make_axes(x_range, y_range, x_length=None, y_length=None, x_numbers=True, y_numbers=True,
              grid=True, x_label=None, y_label=None, tip=False, x_decimals=0, y_decimals=0, **kw):
    """연한 격자가 깔린 축. 눈금 숫자는 본문과 같은 한글 글꼴로 직접 붙임."""
    fw, fh = config.frame_width, config.frame_height
    x_length = x_length or fw - 1.9
    y_length = y_length or fh - (2.9 if x_label else 2.0)
    ax = Axes(
        x_range=x_range, y_range=y_range, x_length=x_length, y_length=y_length, tips=tip,
        axis_config={"color": C_AXIS, "stroke_width": 2, "include_ticks": True, "tick_size": 0.06},
        **kw,
    )
    ax.move_to(RIGHT * 0.35 + DOWN * (0.3 if x_label else 0.4))
    group = VGroup()
    xs = np.arange(x_range[0], x_range[1] + 1e-9, x_range[2])
    ys = np.arange(y_range[0], y_range[1] + 1e-9, y_range[2])
    if grid:
        g = VGroup()
        for x in xs:
            g.add(Line(ax.c2p(x, y_range[0]), ax.c2p(x, y_range[1]), color=C_GRID, stroke_width=1.5))
        for y in ys:
            g.add(Line(ax.c2p(x_range[0], y), ax.c2p(x_range[1], y), color=C_GRID, stroke_width=1.5))
        group.add(g)
    group.add(ax)
    # 눈금 숫자는 그림 틀의 아래·왼쪽 가장자리에 (곡선·점과 겹치지 않게)
    y0, x0 = y_range[0], x_range[0]
    crosses = False
    if x_numbers:
        for x in xs:
            if crosses and abs(x) < 1e-9:
                continue
            group.add(T(_fmt(x, x_decimals), size=28).next_to(ax.c2p(x, y0), DOWN, buff=0.15))
    if y_numbers:
        for y in ys:
            if crosses and abs(y) < 1e-9:
                continue
            group.add(T(_fmt(y, y_decimals), size=28).next_to(ax.c2p(x0, y), LEFT, buff=0.15))
    if x_label:
        group.add(T(x_label, size=30).next_to(ax.c2p((x_range[0] + x_range[1]) / 2, y_range[0]), DOWN, buff=0.6))
    if y_label:
        group.add(T(y_label, size=30).rotate(PI / 2).next_to(ax.c2p(x_range[0], (y_range[0] + y_range[1]) / 2), LEFT, buff=0.85))
    return ax, group


def legend(items, size=26, line_len=0.6):
    """items: [(색, 라벨 문자열 또는 Mobject, 선 굵기, 점선 여부)]"""
    rows = VGroup()
    for it in items:
        color, label = it[0], it[1]
        width = it[2] if len(it) > 2 else 5
        dashed = it[3] if len(it) > 3 else False
        ln = Line(ORIGIN, RIGHT * line_len, color=color, stroke_width=width)
        if dashed:
            ln = DashedLine(ORIGIN, RIGHT * line_len, color=color, stroke_width=width, dash_length=0.08)
        lab = label if isinstance(label, Mobject) else T(label, size=size + 4)
        rows.add(VGroup(ln, lab).arrange(RIGHT, buff=0.2))
    rows.arrange(DOWN, aligned_edge=LEFT, buff=0.18)
    return rows


def dot(point, color=C_BLACK, r=0.07):
    return Dot(point, radius=r, color=color)
