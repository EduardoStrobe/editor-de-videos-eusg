# Folha de comparação de dois cortes do mesmo trecho: 4 momentos de cada (anterior em cima, novo embaixo) + números.
# Uso: python -P comparar.py <anterior.mp4> <novo.mp4> <saida.jpg> "<rótulo>"
# Fonte dos textos: variável FONTE (caminho de um .ttf), senão C:/Windows/Fonts/segoeuib.ttf, senão a fonte padrão do Pillow.
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

# saída em UTF-8 mesmo quando vai por pipe (no Windows o padrão é cp1252)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def _acha(nome):
    # ffmpeg/ffprobe: pasta da variável FFMPEG_DIR, senão C:/ffmpeg/bin, senão o que estiver no PATH
    import shutil
    for d in (os.environ.get("FFMPEG_DIR"), "C:/ffmpeg/bin"):
        if d:
            p = os.path.join(d, nome)
            if os.path.exists(p) or os.path.exists(p + ".exe"):
                return p
    return shutil.which(nome) or nome
FF = _acha("ffmpeg")
FP = _acha("ffprobe")
if len(sys.argv) < 5:
    print('uso: python -P comparar.py <anterior.mp4> <novo.mp4> <saida.jpg> "<rótulo>"', file=sys.stderr)
    sys.exit(2)
ed, ag, saida, rotulo = sys.argv[1:5]
W, H = 300, 533  # 9:16


def fonte(tam):
    for p in (os.environ.get("FONTE"), "C:/Windows/Fonts/segoeuib.ttf"):
        if p and os.path.exists(p):
            return ImageFont.truetype(p, tam)
    try:
        return ImageFont.load_default(size=tam)
    except TypeError:  # Pillow < 10.1 não aceita tamanho
        return ImageFont.load_default()


def dur(p):
    return float(json.loads(subprocess.run([FP, "-v", "error", "-show_entries", "format=duration", "-of", "json", p],
                                           capture_output=True, text=True, encoding="utf-8", errors="replace").stdout)["format"]["duration"])


def loud(p):
    r = subprocess.run([FF, "-v", "info", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r)
    pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)
    return float(i[-1]) if i else None, float(pk[-1]) if pk else None


def pausas(p):
    r = subprocess.run([FF, "-v", "info", "-i", p, "-af", "silencedetect=n=-35dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    ds = [float(x) for x in re.findall(r"silence_duration: ([\d.]+)", r)]
    return len(ds), sum(ds)


def quadro(p, t):
    r = subprocess.run([FF, "-v", "error", "-ss", f"{t:.2f}", "-i", p, "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "image2pipe",
                        "-vcodec", "png", "-"], capture_output=True)
    from io import BytesIO
    return Image.open(BytesIO(r.stdout)).convert("RGB")


fr = [0.04, 0.35, 0.65, 0.93]
de, da = dur(ed), dur(ag)
f_tit = fonte(30)
f_txt = fonte(22)
topo = 60
lab = 230
folha = Image.new("RGB", (lab + 4 * W + 5 * 10, topo + 2 * H + 3 * 10), (18, 18, 24))
d = ImageDraw.Draw(folha)
d.text((16, 14), rotulo, font=f_tit, fill=(255, 255, 255))
for lin, (p, nome, du) in enumerate([(ed, "ANTERIOR", de), (ag, "NOVO", da)]):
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
