"""장면 파일의 Fig001, Fig002 … 클래스를 정지 PNG 로 렌더해 출력 폴더에 fig-001.png … 로 저장.

사용: .venv/Scripts/python render.py scenes/050_e.py <출력 폴더> [Fig002 ...]
"""
import importlib.util, os, re, shutil, subprocess, sys, tempfile

here = os.path.dirname(os.path.abspath(__file__))
scene_file, outdir = sys.argv[1], sys.argv[2]
only = sys.argv[3:]
src = open(scene_file, encoding="utf-8").read()
names = only or re.findall(r"^class (Fig\d{3})\(", src, re.M)
manim = os.path.join(here, ".venv", "Scripts", "manim.exe")
os.makedirs(outdir, exist_ok=True)
env = dict(os.environ, PYTHONPATH=here)
for name in names:
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([manim, "-s", "--format", "png", "--media_dir", tmp, "-v", "WARNING",
                        scene_file, name], check=True, env=env)
        pngs = [os.path.join(r, f) for r, _, fs in os.walk(tmp) for f in fs if f.endswith(".png")]
        dst = os.path.join(outdir, "fig-" + name[3:] + ".png")
        shutil.copy(max(pngs, key=os.path.getmtime), dst)
        print("saved", dst)
