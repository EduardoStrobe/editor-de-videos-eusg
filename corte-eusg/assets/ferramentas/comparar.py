# Folha de comparação editor × agente: 4 momentos de cada corte (editor em cima, agente embaixo) + números.
# Uso: python -I comparar.py <editor.mp4> <agente.mp4> <saida.jpg> "<rótulo>"
import json, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

import os
def _acha(nome):
    # ffmpeg: variável FFMPEG_DIR, senão C:/ffmpeg/bin, senão o que estiver no PATH
    import shutil
    d = os.environ.get("FFMPEG_DIR") or "C:/ffmpeg/bin"
    p = os.path.join(d, nome)
    return p if os.path.exists(p) or os.path.exists(p + ".exe") else (shutil.which(nome) or nome)
FF = _acha("ffmpeg")
FP = _acha("ffprobe")
ed, ag, saida, rotulo = sys.argv[1:5]
W, H = 300, 533  # 9:16
FONTE = "C:/Windows/Fonts/segoeuib.ttf"


def dur(p):
    return float(json.loads(subprocess.run([FP, "-v", "error", "-show_entries", "format=duration", "-of", "json", p],
                                           capture_output=True, text=True).stdout)["format"]["duration"])


def loud(p):
    r = subprocess.run([FF, "-v", "info", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r)
    pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)
    return float(i[-1]) if i else None, float(pk[-1]) if pk else None


def pausas(p):
    r = subprocess.run([FF, "-v", "info", "-i", p, "-af", "silencedetect=n=-35dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
    ds = [float(x) for x in re.findall(r"silence_duration: ([\d.]+)", r)]
    return len(ds), sum(ds)


def quadro(p, t):
    r = subprocess.run([FF, "-v", "error", "-ss", f"{t:.2f}", "-i", p, "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "image2pipe",
                        "-vcodec", "png", "-"], capture_output=True)
    from io import BytesIO
    return Image.open(BytesIO(r.stdout)).convert("RGB")


fr = [0.04, 0.35, 0.65, 0.93]
de, da = dur(ed), dur(ag)
f_tit = ImageFont.truetype(FONTE, 30)
f_txt = ImageFont.truetype(FONTE, 22)
topo = 60
lab = 230
folha = Image.new("RGB", (lab + 4 * W + 5 * 10, topo + 2 * H + 3 * 10), (18, 18, 24))
d = ImageDraw.Draw(folha)
d.text((16, 14), rotulo, font=f_tit, fill=(255, 255, 255))
for lin, (p, nome, du) in enumerate([(ed, "EDITOR", de), (ag, "AGENTE", da)]):
    y = topo + 10 + lin * (H + 10)
    li, pk = loud(p)
    n, tot = pausas(p)
    txt = [nome, f"{du:.1f} s", f"{li:.1f} LUFS" if li is not None else "", f"pico {pk:.1f} dB" if pk is not None else "",
           f"pausas ≥0,25 s: {n}", f"({tot:.1f} s parado)"]
    for i, t in enumerate(txt):
        d.text((16, y + 10 + i * 34), t, font=f_tit if i == 0 else f_txt, fill=(255, 214, 10) if i == 0 else (230, 230, 230))
    for j, f in enumerate(fr):
        folha.paste(quadro(p, du * f), (lab + 10 + j * (W + 10), y))
folha.save(saida, quality=85)
print("ok", saida)
