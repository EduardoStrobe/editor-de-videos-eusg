# Transcreve vídeos com tempo por palavra (faster-whisper small) na GPU (cuda float16), com janelas opcionais.
# Uso: python -I transcrever_gpu.py <pasta_saida> <video> [janelas "a-b,a-b" em segundos] [--cpu]
import json, os, subprocess, sys, time, wave
import numpy as np
from faster_whisper import WhisperModel

def _acha(nome):
    # ffmpeg: variável FFMPEG_DIR, senão C:/ffmpeg/bin, senão o que estiver no PATH
    import shutil
    d = os.environ.get("FFMPEG_DIR") or "C:/ffmpeg/bin"
    p = os.path.join(d, nome)
    return p if os.path.exists(p) or os.path.exists(p + ".exe") else (shutil.which(nome) or nome)
FF = _acha("ffmpeg")
PROMPT = ("Aula da Escola de Ultrassom. Termos: ultrassom, ultrassonografia, USG, USGTV, transvaginal, TI-RADS, ACR TI-RADS, "
          "TR3, TR4, TR5, nódulo, tireoide, punção, PAAF, Bethesda, cisto, ecogenicidade, hipoecoico, isoecoico, margens, "
          "focos ecogênicos, butonologia, ganho, TGC, profundidade, zoom, foco, transdutor, Doppler, endometriose, "
          "ligamento uterossacro, fórnice, saco gestacional, beta-HCG, laudo.")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
cpu = "--cpu" in sys.argv
out_dir, vid = args[0], args[1]
jan = None
if len(args) > 2:
    jan = [float(x) for p in args[2].split(",") for x in p.split("-")]
os.makedirs(out_dir, exist_ok=True)
m = WhisperModel("small", device="cpu" if cpu else "cuda", compute_type="int8" if cpu else "float16", cpu_threads=int(os.environ.get("THREADS", "10")))
nome = os.path.splitext(os.path.basename(vid))[0].strip()
wav = os.path.join(out_dir, nome + ".16k.wav")
if not os.path.exists(wav):
    subprocess.run([FF, "-y", "-v", "error", "-i", vid, "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", wav], check=True)
dst = os.path.join(out_dir, nome + ".json")
w_ = wave.open(wav, "rb")
audio = np.frombuffer(w_.readframes(w_.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
t0 = time.time()
kw = dict(language="pt", word_timestamps=True, beam_size=1 if "--rapido" in sys.argv else 5, initial_prompt=PROMPT)
if jan:
    kw["clip_timestamps"] = jan
else:
    kw["vad_filter"] = True
segs, info = m.transcribe(audio, **kw)
res = []
with open(os.path.join(out_dir, nome + ".txt"), "w", encoding="utf-8") as ft:
    for s in segs:
        res.append({"start": s.start, "end": s.end, "text": s.text.strip(),
                    "words": [{"w": w.word, "s": w.start, "e": w.end} for w in (s.words or [])]})
        ft.write(f"[{s.start:8.2f} - {s.end:8.2f}] {s.text.strip()}\n")
        ft.flush()
json.dump(res, open(dst + ".tmp", "w", encoding="utf-8"), ensure_ascii=False)
os.replace(dst + ".tmp", dst)
print("ok", nome, len(res), f"{time.time()-t0:.0f}s", flush=True)
