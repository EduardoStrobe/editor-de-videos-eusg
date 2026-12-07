# Mede os cortes do editor da Escola de Ultrassom: técnica, áudio, ritmo de cortes e folha de quadros.
# Uso: python -I medir_referencias.py <pasta cortes-youtube>
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw

def _acha(nome):
    # ffmpeg: variável FFMPEG_DIR, senão C:/ffmpeg/bin, senão o que estiver no PATH
    import shutil
    d = os.environ.get("FFMPEG_DIR") or "C:/ffmpeg/bin"
    p = os.path.join(d, nome)
    return p if os.path.exists(p) or os.path.exists(p + ".exe") else (shutil.which(nome) or nome)
FF = _acha("ffmpeg")
FP = _acha("ffprobe")
base = sys.argv[1]
ref = os.path.join(base, "referencias")
out = os.path.join(base, "estudo", "medidas")
os.makedirs(out, exist_ok=True)
man = json.load(open(os.path.join(ref, "manifesto.json"), encoding="utf-8"))


def run(args):
    return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")


def probe(p):
    r = run([FP, "-v", "error", "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,bit_rate,sample_rate,channels:format=duration,bit_rate", "-of", "json", p])
    return json.loads(r.stdout)


def loud(p):
    r = run([FF, "-hide_banner", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"])
    t = r.stderr
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", t)
    LRA = re.findall(r"LRA:\s+([\d.]+) LU", t)
    pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", t)
    return {"lufs": float(I[-1]) if I else None, "lra": float(LRA[-1]) if LRA else None, "pico_dbtp": float(pk[-1]) if pk else None}


def cenas(p):
    r = run([FF, "-hide_banner", "-nostats", "-i", p, "-vf", "scale=270:-2,select='gt(scene,0.18)',showinfo", "-an", "-f", "null", "-"])
    ts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", r.stderr)]
    return ts


def silencios(p):
    r = run([FF, "-hide_banner", "-nostats", "-i", p, "-af", "silencedetect=n=-35dB:d=0.25", "-vn", "-f", "null", "-"])
    ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    dur = [float(x) for x in re.findall(r"silence_duration: ([\d.]+)", r.stderr)]
    return list(zip(ini, dur))


def folha(p, dur, destino, n=12):
    tiles = []
    for i in range(n):
        t = min(dur - 0.2, dur * (i + 0.5) / n)
        tmp = destino + f".{i}.jpg"
        run([FF, "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", p, "-frames:v", "1", "-vf", "scale=270:480", tmp])
        if os.path.exists(tmp):
            im = Image.open(tmp).convert("RGB")
            d = ImageDraw.Draw(im)
            d.rectangle([0, 0, 70, 18], fill=(0, 0, 0))
            d.text((4, 3), f"{t:5.1f}s", fill=(255, 255, 0))
            tiles.append(im)
            os.remove(tmp)
    cols = 6
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 270, rows * 480), (20, 20, 20))
    for i, im in enumerate(tiles):
        sheet.paste(im, ((i % cols) * 270, (i // cols) * 480))
    sheet.save(destino, quality=82)


def quadros_cheios(p, dur, destino_base):
    # três quadros em resolução cheia (início, meio, últimos 20 s) para ler fonte, legenda e CTA
    outs = []
    for nome, t in [("inicio", 1.0), ("meio", dur / 2), ("fim", max(0.5, dur - 12))]:
        d = f"{destino_base}_{nome}.jpg"
        run([FF, "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", p, "-frames:v", "1", "-vf", "scale=540:960", d])
        outs.append(d)
    return outs


res = []
for o in man:
    if o.get("duplicado"):
        continue
    p = os.path.join(ref, o["local"])
    if not os.path.exists(p):
        print("falta", p)
        continue
    slug = re.sub(r"[^a-z0-9]+", "-", (o["mes"] + "-" + o["titulo"]).lower()).strip("-")
    pr = probe(p)
    dur = float(pr["format"]["duration"])
    v = next(s for s in pr["streams"] if s["codec_type"] == "video")
    a = next((s for s in pr["streams"] if s["codec_type"] == "audio"), {})
    sc = cenas(p)
    si = silencios(p)
    folha(p, dur, os.path.join(out, slug + "_folha.jpg"))
    cheios = quadros_cheios(p, dur, os.path.join(out, slug))
    item = {
        "slug": slug, "mes": o["mes"], "lote": o["sub"], "titulo": o["titulo"], "arquivo": p.replace("\\", "/"),
        "duracao_s": round(dur, 2), "largura": v.get("width"), "altura": v.get("height"), "fps": v.get("r_frame_rate"),
        "video_codec": v.get("codec_name"), "video_kbps": round(int(v.get("bit_rate", 0)) / 1000),
        "audio": {"codec": a.get("codec_name"), "hz": a.get("sample_rate"), "canais": a.get("channels")},
        **loud(p),
        "trocas_de_plano": len(sc), "trocas_por_min": round(len(sc) / (dur / 60), 1), "tempos_trocas": [round(x, 2) for x in sc[:80]],
        "silencios_025s": len(si), "silencio_total_s": round(sum(d for _, d in si), 2), "maior_silencio_s": round(max([d for _, d in si] or [0]), 2),
        "folha": os.path.join(out, slug + "_folha.jpg").replace("\\", "/"),
        "quadros_cheios": [c.replace("\\", "/") for c in cheios],
    }
    res.append(item)
    print(slug, item["duracao_s"], item["largura"], item["altura"], item["lufs"], item["trocas_por_min"], flush=True)

json.dump(res, open(os.path.join(out, "medidas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(res))
