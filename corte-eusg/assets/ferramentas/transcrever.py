# Transcreve vídeos com tempo por palavra (faster-whisper small), com janelas opcionais.
# Roda na CPU (int8) por padrão. --gpu usa CUDA (float16) e só funciona com placa NVIDIA + cuBLAS 12 e cuDNN 9 instalados.
# Uso: python -P transcrever.py <pasta_saida> <video> [janelas "a-b,a-b" em segundos] [--gpu] [--rapido]
#   --rapido  beam 1 (mais rápido, um pouco menos preciso); sem ele, beam 5
#   --cpu     aceito só por compatibilidade (a CPU já é o padrão)
#   THREADS   variável opcional: threads da CPU (padrão: todos os núcleos lógicos)
import json, os, subprocess, sys, time, wave
import numpy as np
from faster_whisper import WhisperModel

# saída em UTF-8 mesmo quando vai por pipe (no Windows o padrão é cp1252 e nome de arquivo com "｜" quebra o print)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def _acha(nome):
    # ffmpeg: pasta da variável FFMPEG_DIR, senão C:/ffmpeg/bin, senão o que estiver no PATH
    import shutil
    for d in (os.environ.get("FFMPEG_DIR"), "C:/ffmpeg/bin"):
        if d:
            p = os.path.join(d, nome)
            if os.path.exists(p) or os.path.exists(p + ".exe"):
                return p
    return shutil.which(nome) or nome
FF = _acha("ffmpeg")
PROMPT = ("Aula da Escola de Ultrassom. Termos: ultrassom, ultrassonografia, USG, USGTV, transvaginal, TI-RADS, ACR TI-RADS, "
          "TR3, TR4, TR5, nódulo, tireoide, punção, PAAF, Bethesda, cisto, ecogenicidade, hipoecoico, isoecoico, margens, "
          "focos ecogênicos, butonologia, ganho, TGC, profundidade, zoom, foco, transdutor, Doppler, endometriose, "
          "ligamento uterossacro, fórnice, saco gestacional, beta-HCG, laudo.")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
if len(args) < 2:
    print('uso: python -P transcrever.py <pasta_saida> <video> [janelas "a-b,a-b"] [--gpu] [--rapido]', file=sys.stderr)
    sys.exit(2)
gpu = "--gpu" in sys.argv
threads = int(os.environ.get("THREADS") or os.cpu_count() or 4)
out_dir, vid = args[0], args[1]
jan = None
if len(args) > 2:
    jan = [float(x) for p in args[2].split(",") for x in p.split("-")]
os.makedirs(out_dir, exist_ok=True)


def falha_gpu(e):
    print(f"erro: a transcrição na GPU falhou ({e}).\n"
          "O --gpu precisa de placa NVIDIA com cuBLAS 12 e cuDNN 9 instalados (o pip não instala). "
          "Rode de novo sem --gpu para transcrever na CPU.", file=sys.stderr)
    sys.exit(1)


try:
    m = WhisperModel("small", device="cuda" if gpu else "cpu", compute_type="float16" if gpu else "int8", cpu_threads=threads)
except (RuntimeError, OSError, ValueError) as e:
    if gpu:
        falha_gpu(e)
    raise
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
res = []
try:
    # os segmentos saem de um gerador: o erro de DLL da GPU (cublas64_12.dll, cudnn) aparece aqui, no primeiro segmento
    segs, info = m.transcribe(audio, **kw)
    with open(os.path.join(out_dir, nome + ".txt"), "w", encoding="utf-8") as ft:
        for s in segs:
            res.append({"start": s.start, "end": s.end, "text": s.text.strip(),
                        "words": [{"w": w.word, "s": w.start, "e": w.end} for w in (s.words or [])]})
            ft.write(f"[{s.start:8.2f} - {s.end:8.2f}] {s.text.strip()}\n")
            ft.flush()
except (RuntimeError, OSError) as e:
    if gpu:
        falha_gpu(e)
    raise
json.dump(res, open(dst + ".tmp", "w", encoding="utf-8"), ensure_ascii=False)
os.replace(dst + ".tmp", dst)
print("ok", nome, len(res), f"{time.time()-t0:.0f}s", flush=True)
