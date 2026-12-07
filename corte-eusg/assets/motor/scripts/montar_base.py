# Monta a base de um corte da EUSG a partir do bruto + transcrição + plano.
# Uso: python -P scripts/montar_base.py <plano.json> [--so-dados]
#
# plano.json ("id" só com letras sem acento, números e hífen: vira o id da composição no Remotion):
# { "id": "out-a1", "bruto": "../brutos/X.mp4", "transcricao": "../transcricoes/X.json",
#   "headline": ["linha 1", "linha *2*"],
#   "takes": [{"de": "00:00:40", "ate": "00:03:31", "vel": 1.1}],
#   "remover": [["00:01:10.2", "00:01:14.8"]],          # erros, repetições, devaneios (tempo do bruto)
#   "respiro": 0.30,                                      # pausa máxima mantida (s)
#   "modo": "tela" | "pessoa",
#   "palco": {"x":..,"y":..,"w":..,"h":..}, "cam": {...},  # caixas no bruto 1920×1080
#   "texto_queimado": {"y0": 700, "y1": 900},             # só no modo pessoa: faixa onde o bruto escreve texto
#   "enfases": [{"em": "00:02:01.5", "tipo": "zoom", "dur": 1.2}],
#   "correcoes": {"tirads": "TI-RADS"},                   # troca de palavra na legenda (minúsculas, sem pontuação)
#   "siga": true }
import json, os, re, subprocess, sys
import numpy as np

# saída em UTF-8 mesmo quando vai por pipe (no Windows o padrão é cp1252 e acento/nome de arquivo quebram o print)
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
FPS = 30
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)  # motion/

args_pos = [a for a in sys.argv[1:] if not a.startswith("--")]
if not args_pos:
    print("uso: python -P scripts/montar_base.py <plano.json> [--so-dados]", file=sys.stderr)
    sys.exit(2)
plano_path = args_pos[0]
so_dados = "--so-dados" in sys.argv
P = json.load(open(plano_path, encoding="utf-8"))
# o id vira o id da composição no Remotion, que só aceita letras, números e hífen; um id inválido derruba a Studio e o
# render de TODOS os cortes (todos ficam no mesmo src/cortes.ts)
if not isinstance(P.get("id"), str) or not re.fullmatch(r"[A-Za-z0-9-]+", P["id"]):
    print(f"erro: id {json.dumps(P.get('id'), ensure_ascii=False)} inválido no plano {plano_path}. "
          "Use só letras sem acento, números e hífen (ex.: out-a1).", file=sys.stderr)
    sys.exit(1)
base_dir = os.path.dirname(os.path.abspath(plano_path))
rel = lambda p: p if os.path.isabs(p) else os.path.normpath(os.path.join(base_dir, p))


def seg(t):
    if isinstance(t, (int, float)):
        return float(t)
    p = [float(x) for x in t.split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]


bruto = rel(P["bruto"])
W_ = [dict(w=w["w"].strip(), s=w["s"], e=w["e"]) for s in json.load(open(rel(P["transcricao"]), encoding="utf-8")) for w in s["words"]]
remover = [(seg(a), seg(b)) for a, b in P.get("remover", [])]
respiro = float(P.get("respiro", 0.30))
PAD = 0.09

# 1. Intervalos mantidos por take: palavras dentro do take, menos as removidas; pausas > respiro viram corte.
pedacos = []  # (ini_bruto, fim_bruto, vel)
for tk in P["takes"]:
    a, b, vel = seg(tk["de"]), seg(tk["ate"]), float(tk.get("vel", 1.0))
    # palavra entra se começa dentro do take (tolerância só no fim da palavra, não para a próxima frase)
    ws = [w for w in W_ if w["s"] >= a - 0.15 and w["s"] < b and w["e"] <= b + 0.4]
    ws = [w for w in ws if not any(r0 - 0.02 <= w["s"] and w["e"] <= r1 + 0.02 for r0, r1 in remover)]
    if not ws:
        continue
    ini = ws[0]["s"] - PAD
    for i in range(1, len(ws)):
        gap = ws[i]["s"] - ws[i - 1]["e"]
        removido_entre = any(ws[i - 1]["e"] <= r0 and r1 <= ws[i]["s"] + 0.02 for r0, r1 in remover)
        if gap > respiro or removido_entre:
            pedacos.append((max(0, ini), ws[i - 1]["e"] + PAD, vel))
            ini = ws[i]["s"] - PAD
    fim = ws[-1]["e"] + PAD + 0.12
    prox = [w["s"] for w in W_ if w["s"] > ws[-1]["s"] + 0.01]
    if prox:  # a sobra do fim não pode pegar o começo da palavra seguinte
        fim = max(ws[-1]["e"], min(fim, min(prox) - 0.03))
    pedacos.append((max(0, ini), fim, vel))

# junta pedaços que se encostam
junt = []
for p in pedacos:
    if junt and junt[-1][0] <= p[0] and p[0] - junt[-1][1] < 0.02 and p[2] == junt[-1][2]:
        junt[-1] = (junt[-1][0], max(junt[-1][1], p[1]), p[2])
    else:
        junt.append(p)
pedacos = junt
# 1b. Pausas medidas no áudio: o whisper põe a borda da palavra dentro do silêncio, então sobram pausas de 0,3–0,5 s
# dentro dos pedaços. Todo silêncio (< -38 dB) maior que `pausa_audio` vira corte, deixando FOLGA de cada lado.
LIM = float(P.get("pausa_audio", 0.30))
FOLGA = 0.06


def silencios(a, b):
    r = subprocess.run([FF, "-v", "info", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", bruto, "-vn", "-af",
                        f"silencedetect=n=-38dB:d={LIM}", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    ini = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r)]
    fim = [float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", r)]
    return [(a + x, a + y) for x, y in zip(ini, fim)]


if LIM > 0:
    sil = sorted(x for tk in P["takes"] for x in silencios(seg(tk["de"]) - 0.5, seg(tk["ate"]) + 0.5))
    novos = []
    for a, b, v in pedacos:
        cur = a
        for s0, s1 in sil:
            if s1 <= cur or s0 >= b:
                continue
            c0, c1 = max(s0 + FOLGA, cur), min(s1 - FOLGA, b)
            if c1 - c0 > 0.08:
                if c0 - cur > 0.05:
                    novos.append((cur, c0, v))
                cur = c1
        if b - cur > 0.05:
            novos.append((cur, b, v))
    print(f"pausas no áudio: {len(sil)} silêncios > {LIM}s; pedaços {len(pedacos)} -> {len(novos)}")
    pedacos = novos
    # corrige a borda das palavras que o whisper esticou para dentro do silêncio (senão a legenda some no corte)
    for w in W_:
        for s0, s1 in sil:
            if s1 <= w["s"] or s0 >= w["e"]:
                continue
            if s0 <= w["s"] and s1 >= w["e"]:
                continue  # palavra inteira "no silêncio" (fala baixa): deixa como está
            if s0 > w["s"] and s1 >= w["e"]:
                w["e"] = s0 + FOLGA
            elif s0 <= w["s"] and s1 < w["e"]:
                w["s"] = s1 - FOLGA
            elif (s0 - w["s"]) >= (w["e"] - s1):
                w["e"] = s0 + FOLGA
            else:
                w["s"] = s1 - FOLGA

# alinha cada pedaço à grade de quadros (1/30 s): vídeo e áudio passam a ter exatamente o mesmo comprimento
# em cada pedaço, sem descolar ao longo de dezenas de cortes de respiro
import math
grade = []
for a, b, v in pedacos:
    a2, b2 = math.floor(a * FPS) / FPS, math.ceil(b * FPS) / FPS
    seguido = bool(grade) and a2 >= grade[-1][0]  # mesmo sentido (gancho fora de ordem não se funde)
    if seguido and a2 <= grade[-1][1] + 1e-6 and v == grade[-1][2]:
        grade[-1] = (grade[-1][0], max(grade[-1][1], b2), v)
    else:
        grade.append((max(a2, grade[-1][1]) if seguido else a2, b2, v))
pedacos = [p for p in grade if p[1] - p[0] >= 2 / FPS]

# 2. Linha do tempo de saída
mapa = []  # (ini_bruto, fim_bruto, vel, ini_saida)
t = 0.0
for a, b, v in pedacos:
    mapa.append((a, b, v, t))
    t += (b - a) / v
dur = t


def para_saida(x):
    for a, b, v, o in mapa:
        if a - 1e-3 <= x <= b + 1e-3:
            return o + (x - a) / v
    return None


norm = lambda s: re.sub(r"[^\wà-úç-]", "", s.lower())
# correções: chave = 1 ou mais palavras do whisper (minúsculas, sem pontuação), valor = texto certo (1 ou mais palavras)
corr = [(k.lower().split(), v.split()) for k, v in P.get("correcoes", {}).items()]
corr.sort(key=lambda kv: -len(kv[0]))  # frases mais longas primeiro
palavras = []
# por pedaço (um trecho do bruto que aparece duas vezes, como gancho e no contexto, ganha legenda nas duas)
for pa, pb, v, o in mapa:
    for w in W_:
        mid = (w["s"] + w["e"]) / 2
        if pa <= mid <= pb:
            s2 = o + (max(w["s"], pa) - pa) / v
            e2 = o + (min(w["e"], pb) - pa) / v
            palavras.append(dict(w=w["w"], s=round(s2, 3), e=round(e2, 3)))
palavras.sort(key=lambda p: p["s"])
i, saida = 0, []
while i < len(palavras):
    for chave, novo in corr:
        n = len(chave)
        if [norm(p["w"]) for p in palavras[i:i + n]] == chave:
            pont = re.findall(r"[.,;:!?…]+$", palavras[i + n - 1]["w"])
            s0, e0 = palavras[i]["s"], palavras[i + n - 1]["e"]
            passo = (e0 - s0) / len(novo)
            for j, nw in enumerate(novo):
                saida.append(dict(w=nw + (pont[0] if pont and j == len(novo) - 1 else ""), s=round(s0 + j * passo, 3), e=round(s0 + (j + 1) * passo, 3)))
            i += n
            break
    else:
        saida.append(palavras[i]); i += 1
palavras = saida
# token só de % ou pontuação ("50" "%") gruda na palavra anterior
junta = []
for p in palavras:
    if junta and (re.fullmatch(r"[%.,;:!?…]+", p["w"].strip()) or (re.fullmatch(r"[.,]\d+%?[.,;:!?…]*", p["w"].strip()) and re.search(r"\d$", junta[-1]["w"].strip()))):
        junta[-1] = dict(junta[-1], w=junta[-1]["w"].strip() + p["w"].strip(), e=p["e"])
    else:
        junta.append(p)
palavras = junta

# 3. Enquadramentos
modo = P.get("modo", "tela")
enqs = []
if modo == "pessoa" and P.get("texto_queimado"):
    y0, y1 = P["texto_queimado"]["y0"], P["texto_queimado"]["y1"]
    pc = P["palco"]
    marc = []  # (t_saida, tem_texto)
    for a, b, v, o in mapa:
        r = subprocess.run([FF, "-v", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", bruto, "-vf", "fps=4,scale=480:270,format=rgb24",
                            "-f", "rawvideo", "-"], capture_output=True)
        fr = np.frombuffer(r.stdout, dtype=np.uint8)
        n = len(fr) // (480 * 270 * 3)
        fr = fr[: n * 480 * 270 * 3].reshape(n, 270, 480, 3).astype(np.int16)
        xa, xb = int(pc["x"] / 4), int((pc["x"] + pc["w"]) / 4)
        for i in range(n):
            banda = fr[i, int(y0 / 4):int(y1 / 4)]
            fora = np.concatenate([banda[:, : max(0, xa)], banda[:, xb:]], axis=1)
            R, G, B = fora[..., 0], fora[..., 1], fora[..., 2]
            texto = ((R > 215) & (G > 215) & (B > 215)) | ((R > 200) & (G > 185) & (B < 110))  # letra branca ou amarela (pele não passa)
            marc.append((o + (i / 4) / v, int(texto.sum()) > 30))
    # intervalos com texto, com histerese
    spans, cur = [], None
    for tt, tem in marc:
        if tem and cur is None:
            cur = [tt, tt]
        elif tem:
            cur[1] = tt
        elif cur is not None and tt - cur[1] > 0.6:
            spans.append(cur); cur = None
    if cur:
        spans.append(cur)
    spans = [(max(0, a - 0.3), b + 0.5) for a, b in spans if b - a >= 0.4]
    cursor = 0
    full = {"x": 0, "y": 0, "w": 1920, "h": 1080}
    for a, b in spans:
        fa, fb = int(a * FPS), int(b * FPS)
        if fa > cursor:
            enqs.append(dict(de=cursor, ate=fa, modo="pessoa", palco=pc))
        enqs.append(dict(de=max(cursor, fa), ate=fb, modo="cheio", palco=full))
        cursor = fb
    enqs.append(dict(de=cursor, ate=int(dur * FPS) + 1, modo="pessoa", palco=pc))
    enqs = [e for e in enqs if e["ate"] > e["de"]]
elif modo == "tela" and P.get("auto"):
    # Recorte automático por slide: caixa do conteúdo claro (fora da webcam, do logo e da barra de nome),
    # com a proporção do palco; troca de caixa só quando o slide muda.
    AS = 1080 / 820
    excl = P.get("excluir", [])  # caixas do bruto a ignorar (webcam, logo, nome)
    amostras = []
    for a, b, v, o in mapa:
        r = subprocess.run([FF, "-v", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", bruto, "-vf", "fps=2,scale=480:270,format=gray",
                            "-f", "rawvideo", "-"], capture_output=True)
        fr = np.frombuffer(r.stdout, dtype=np.uint8)
        n = len(fr) // (480 * 270)
        fr = fr[: n * 480 * 270].reshape(n, 270, 480).copy()
        for i in range(n):
            m = fr[i] > 38
            for c in excl:
                m[int(c["y"] / 4):int((c["y"] + c["h"]) / 4) + 1, int(c["x"] / 4):int((c["x"] + c["w"]) / 4) + 1] = False
            cols = np.where(m.sum(axis=0) >= 3)[0]
            rows = np.where(m.sum(axis=1) >= 3)[0]
            if len(cols) < 4 or len(rows) < 4:
                amostras.append((o + (i / 2) / v, None)); continue
            x0, x1, y0, y1 = cols[0] * 4, (cols[-1] + 1) * 4, rows[0] * 4, (rows[-1] + 1) * 4
            amostras.append((o + (i / 2) / v, (x0, y0, x1, y1)))

    def ajusta(bb):
        # caixa do conteúdo + margem; o palco mostra a caixa inteira (contain), então não precisa forçar proporção.
        # Caixa muito pequena é aumentada até ~1/3 da largura do bruto para não ampliar demais.
        bx0, by0, bx1, by1 = bb
        mg = 30
        x0, y0, x1, y1 = max(0, bx0 - mg), max(0, by0 - mg), min(1920, bx1 + mg), min(1080, by1 + mg)
        # a margem não pode invadir as áreas excluídas (webcam, logo, nome): recua até a borda delas
        for c in excl:
            cx0, cy0, cx1, cy1 = c["x"], c["y"], c["x"] + c["w"], c["y"] + c["h"]
            if cx1 <= x0 or cx0 >= x1 or cy1 <= y0 or cy0 >= y1:
                continue
            if cy1 <= by0 + 2: y0 = max(y0, cy1)
            elif cy0 >= by1 - 2: y1 = min(y1, cy0)
            elif cx1 <= bx0 + 2: x0 = max(x0, cx1)
            elif cx0 >= bx1 - 2: x1 = min(x1, cx0)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        w, h = max(x1 - x0, 640), max(y1 - y0, 360)
        x = min(max(0, cx - w / 2), 1920 - w)
        y = min(max(0, cy - h / 2), 1080 - h)
        return dict(x=round(x), y=round(y), w=round(w), h=round(h))

    def iou(a, b):
        ix = max(0, min(a[2], b[2]) - max(a[0], b[0])); iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
        i = ix * iy
        u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i
        return i / u if u else 0

    blocos = []  # [t_ini, bbox_uniao]
    pend = 0
    for tt, bb in amostras:
        if bb is None:
            continue
        if not blocos:
            blocos.append([0.0, list(bb)]); continue
        cur = blocos[-1][1]
        uni = [min(cur[0], bb[0]), min(cur[1], bb[1]), max(cur[2], bb[2]), max(cur[3], bb[3])]
        area = lambda q: max(1, (q[2] - q[0]) * (q[3] - q[1]))
        # amostra muito diferente, ou que aumentaria a caixa em mais de 15% de uma vez (transição de slide, fade): pendente
        if iou(cur, bb) < 0.72 or area(uni) > 1.15 * area(cur):
            pend += 1
            if pend >= 2:  # o slide mudou de fato (duas amostras seguidas)
                blocos.append([max(0.0, tt - 0.5), list(bb)]); pend = 0
        else:
            pend = 0
            cur[:] = uni
    if not blocos:
        blocos = [[0.0, [0, 0, 1920, 1080]]]
    for i, (t0, bb) in enumerate(blocos):
        t1 = blocos[i + 1][0] if i + 1 < len(blocos) else dur + 1
        e = dict(de=int(t0 * FPS), ate=int(t1 * FPS) if i + 1 < len(blocos) else int(dur * FPS) + 1, modo="tela", palco=ajusta(bb))
        if P.get("cam"):
            e["cam"] = P["cam"]
        enqs.append(e)
    enqs = [e for e in enqs if e["ate"] > e["de"]]
else:
    e = dict(de=0, ate=int(dur * FPS) + 1, modo=modo, palco=P["palco"])
    if P.get("cam"):
        e["cam"] = P["cam"]
    enqs.append(e)

# Foco manual: {"de": t_bruto, "ate": t_bruto, "palco": caixa} troca a caixa do palco nesse trecho (ex.: aproximar a imagem
# do meio de um slide com três imagens quando o professor fala dela). Vale para os modos tela e pessoa.
def saida_de(a, b):
    ivs = []
    for pa, pb, v, o in mapa:
        x0, x1 = max(a, pa), min(b, pb)
        if x1 > x0:
            ivs.append((o + (x0 - pa) / v, o + (x1 - pa) / v))
    return ivs
for fo in P.get("foco", []):
    for t0, t1 in saida_de(seg(fo["de"]), seg(fo["ate"])):
        f0, f1 = int(round(t0 * FPS)), int(round(t1 * FPS))
        novos = []
        for e in enqs:
            if e["ate"] <= f0 or e["de"] >= f1:
                novos.append(e); continue
            if e["de"] < f0:
                novos.append(dict(e, ate=f0))
            novos.append(dict(e, de=max(e["de"], f0), ate=min(e["ate"], f1), palco=fo["palco"]))
            if e["ate"] > f1:
                novos.append(dict(e, de=f1))
        enqs = novos
enqs.sort(key=lambda e: e["de"])
# funde vizinhos iguais (evita deslize sem motivo)
fund = []
for e in enqs:
    if fund and fund[-1]["modo"] == e["modo"] and fund[-1]["palco"] == e["palco"] and fund[-1]["ate"] == e["de"]:
        fund[-1] = dict(fund[-1], ate=e["ate"])
    elif e["ate"] > e["de"]:
        fund.append(e)
enqs = fund

enf = []
for x in P.get("enfases", []):
    s2 = para_saida(seg(x["em"]))
    if s2 is not None:
        enf.append(dict(f=int(s2 * FPS), tipo=x["tipo"], dur=int(float(x.get("dur", 1.0)) * FPS)))

# Tamanho da câmera no modo tela (decidido por corte): "grande" = tela dividida (professor na largura toda,
# 1080x790 embaixo do exame) só quando a webcam do bruto tem resolução para isso; senão "pequena" (bloco 380x214 embaixo
# da legenda). Medida: quanto a webcam precisa ser ampliada para encher o bloco grande. Acima de CAM_ESCALA_MAX (2,5x) a
# imagem fica mole (num teste, 288x162 ampliado 4,9x ficou mole). O plano força com "cam_tamanho": "grande"|"pequena".
CAM_ESCALA_MAX = float(P.get("cam_escala_max", 2.5))
CAM_BLOCOS = {"grande": (1080, 790), "pequena": (380, 214)}
CAM_FILTROS = {
    # vencedor de um teste cego de 8 variantes para ampliação grande
    "grande": "hqdn3d=1:1:3:3,scale={W}:{H}:flags=lanczos+accurate_rnd+full_chroma_int:param0=5,cas=0.7",
    # ampliação pequena (~1,3x): nitidez mais leve
    "pequena": "hqdn3d=1:1:3:3,scale={W}:{H}:flags=lanczos+accurate_rnd+full_chroma_int,cas=0.35",
}
cam_tamanho = None
if modo == "tela" and P.get("cam"):
    _c = P["cam"]
    _A = CAM_BLOCOS["grande"][0] / CAM_BLOCOS["grande"][1]
    escala_grande = CAM_BLOCOS["grande"][1] / _c["h"] if _c["w"] / _c["h"] > _A else CAM_BLOCOS["grande"][0] / _c["w"]
    pedido = P.get("cam_tamanho", "auto")
    if pedido in CAM_BLOCOS:
        cam_tamanho = pedido
        motivo = "pedido no plano"
    else:
        cam_tamanho = "grande" if escala_grande <= CAM_ESCALA_MAX else "pequena"
        motivo = f"webcam {_c['w']}x{_c['h']} precisaria de {escala_grande:.1f}x para o bloco grande (limite {CAM_ESCALA_MAX:.1f}x)"
    print(f"câmera: {cam_tamanho} ({motivo})")

out_dir = os.path.join(RAIZ, "public", P["id"])
os.makedirs(out_dir, exist_ok=True)
dados = dict(id=P["id"], fps=FPS, duracao=int(round(dur * FPS)), video="base.mp4", headline=P["headline"], enquadramentos=enqs,
             palavras=palavras, enfases=enf, siga=({"de": max(0, int((dur - 30) * FPS))} if P.get("siga", True) else None),
             nomeProfessor=P.get("professor"),
             # áreas do bruto pintadas de preto no palco do modo tela (logo, nome, barra do PowerPoint, título do slide);
             # a webcam não entra, ela aparece no bloco próprio. Plano pode trocar com "mascarar".
             mascaras=P.get("mascarar", [c for c in P.get("excluir", []) if not (c["x"] >= 1500 and c["y"] < 60)]) if modo == "tela" else [],
             # câmera da tela dividida: vídeo próprio já recortado e ampliado (lanczos + nitidez) no tamanho do bloco
             camVideo=("cam.mp4" if cam_tamanho else None), camLayout=cam_tamanho)
json.dump(dados, open(os.path.join(out_dir, "corte.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(dict(pedacos=mapa, duracao=dur), open(os.path.join(out_dir, "mapa.json"), "w"), indent=1)

# registra todos os cortes para o Remotion
ids = sorted(d for d in os.listdir(os.path.join(RAIZ, "public")) if os.path.exists(os.path.join(RAIZ, "public", d, "corte.json")))
with open(os.path.join(RAIZ, "src", "cortes.ts"), "w", encoding="utf-8") as f:
    f.write('import type { Corte } from "./tipos";\n')
    for i, d in enumerate(ids):
        f.write(f'import c{i} from "../public/{d}/corte.json";\n')
    f.write("export const CORTES: Corte[] = [" + ", ".join(f"c{i} as unknown as Corte" for i in range(len(ids))) + "];\n")

print(f"{P['id']}: {len(mapa)} pedaços, {dur:.1f}s, {len(palavras)} palavras, {len(enqs)} enquadramentos")
# 3b. Câmera da tela dividida (modo tela): a webcam é recortada DO BRUTO (não do base.mp4, que já é uma 2ª/3ª compressão)
# seguindo exatamente os mesmos grupos/quadros do vídeo-base, guardada sem perda no tamanho nativo e só então ampliada
# para o bloco (ZONA.cam do estilo.ts = cam_saida). Filtro de ampliação escolhido num teste cego de 8 variantes.
CAM_SAIDA = list(P.get("cam_saida", CAM_BLOCOS[cam_tamanho] if cam_tamanho else [380, 214]))
CAM_FILTRO = P.get("cam_filtro", CAM_FILTROS[cam_tamanho] if cam_tamanho else CAM_FILTROS["pequena"])
CAM_VERSAO = 2


def grupos_de(mp):
    gs = []
    for a, b, v, o in mp:
        if gs and gs[-1][0] == v and a >= gs[-1][1][-1][1] - 1e-6:
            gs[-1][1].append((a, b))
        else:
            gs.append((v, [(a, b)]))
    return gs


def cadeia_video(ivs, ss0, v):
    eps = 0.25 / FPS
    expr = "+".join(f"between(t,{a - ss0 - eps:.4f},{b - ss0 - eps:.4f})" for a, b in ivs)
    return expr, f"fps={FPS},select='{expr}',setpts=N/{FPS}/TB,setpts=PTS/{v},fps={FPS},scale=1920:1080"


def gera_cam():
    if not cam_tamanho:
        return
    dst = os.path.join(out_dir, "cam.mp4")
    meta = os.path.join(out_dir, "cam.json")
    c = P["cam"]
    W2, H2 = CAM_SAIDA
    A = W2 / H2
    x, y, w, h = c["x"], c["y"], c["w"], c["h"]
    if w / h > A:  # caixa mais larga que o bloco: corta dos lados, centrado no rosto ("cam_centro_x" no bruto) ou no meio
        nw = h * A
        cx = float(P.get("cam_centro_x", x + w / 2))
        x = min(max(cx - nw / 2, x), x + w - nw); w = nw
    else:  # mais alta: corta embaixo e em cima por igual
        nh = w / A; y += (h - nh) / 2; h = nh
    x, y, w, h = int(round(x)), int(round(y)), int(round(w)), int(round(h))
    amplia = CAM_FILTRO.replace("{W}", str(W2)).replace("{H}", str(H2))
    chave = dict(v=CAM_VERSAO, crop=[x, y, w, h], saida=CAM_SAIDA, filtro=amplia, mapa=mapa, bruto=os.path.getmtime(bruto))
    chave = json.loads(json.dumps(chave))  # tuplas -> listas, para comparar com o que foi salvo
    if os.path.exists(dst) and os.path.exists(meta) and json.load(open(meta)) == chave:
        print("cam.mp4 já está em dia"); return
    tmp_dir = os.path.join(out_dir, "_tmp")
    os.makedirs(tmp_dir, exist_ok=True)
    partes = []
    for gi, (v, ivs) in enumerate(grupos_de(mapa)):
        ss0 = max(0, math.floor(ivs[0][0]) - 2)
        t_fim = ivs[-1][1] + 1
        _, cad = cadeia_video(ivs, ss0, v)
        # 4:4:4 para recortar em qualquer px; sem perda (ffv1) até a ampliação
        vf = f"{cad},format=yuv444p,crop={w}:{h}:{x}:{y}"
        pd = os.path.join(tmp_dir, f"cam{gi:02d}.mkv")
        r = subprocess.run([FF, "-y", "-v", "error", "-ss", str(ss0), "-t", f"{t_fim - ss0:.3f}", "-i", bruto, "-an", "-vf", vf,
                            "-c:v", "ffv1", pd], capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode:
            print(r.stderr[-1500:]); sys.exit(1)
        partes.append(pd)
    ent = []
    for d in partes:
        ent += ["-i", d]
    fc = "".join(f"[{i}:v]" for i in range(len(partes))) + f"concat=n={len(partes)}:v=1:a=0[c];[c]{amplia},format=yuv420p[o]"
    r = subprocess.run([FF, "-y", "-v", "error", *ent, "-filter_complex", fc, "-map", "[o]", "-c:v", "libx264", "-preset", "slow",
                        "-crf", "12", "-tune", "film", "-g", "30", "-movflags", "+faststart", dst], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        print(r.stderr[-1500:]); sys.exit(1)
    for d in partes:
        os.remove(d)
    n = subprocess.run([FP, "-v", "error", "-count_packets", "-select_streams", "v:0",
                        "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", dst], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout.strip()
    json.dump(chave, open(meta, "w"))
    print(f"cam.mp4 ok (bruto {w}x{h} em {x},{y} -> {W2}x{H2}, {n} quadros, esperado {int(round(dur * FPS))})")


if so_dados:
    gera_cam()
    sys.exit(0)

# 4. Vídeo-base. Pedaços agrupados em ordem de saída (novo grupo quando muda a velocidade ou o pedaço volta no tempo,
# como num gancho tirado do meio). Cada grupo vira um intermediário próprio (leitura do bruto a partir do grupo, -ss na
# entrada), com vídeo normalizado a 30 qps e áudio em blocos de 1600 amostras (1/30 s a 48 kHz): select e aselect pegam o
# mesmo número de quadros em cada pedaço, então áudio e imagem não descolam. Depois os grupos são emendados e o volume vai
# a -14 LUFS.
grupos = []
for a, b, v, o in mapa:
    if grupos and grupos[-1][0] == v and a >= grupos[-1][1][-1][1] - 1e-6:
        grupos[-1][1].append((a, b))
    else:
        grupos.append((v, [(a, b)]))
EPS = 0.25 / FPS
tmp_dir = os.path.join(out_dir, "_tmp")
os.makedirs(tmp_dir, exist_ok=True)
inter = []
for gi, (v, ivs) in enumerate(grupos):
    ss0 = max(0, math.floor(ivs[0][0]) - 2)
    t_fim = ivs[-1][1] + 1
    expr = "+".join(f"between(t,{a - ss0 - EPS:.4f},{b - ss0 - EPS:.4f})" for a, b in ivs)
    tempo = f",atempo={v}" if abs(v - 1) > 1e-3 else ""
    fc = (f"[0:v]fps={FPS},select='{expr}',setpts=N/{FPS}/TB,setpts=PTS/{v},fps={FPS},scale=1920:1080,format=yuv420p[v];"
          f"[0:a]aresample=48000,asetnsamples=n={48000 // FPS}:p=0,aselect='{expr}',asetpts=N/SR/TB{tempo},aresample=48000[a]")
    dst = os.path.join(tmp_dir, f"g{gi:02d}.mkv")
    r = subprocess.run([FF, "-y", "-v", "error", "-ss", str(ss0), "-t", f"{t_fim - ss0:.3f}", "-i", bruto, "-filter_complex", fc,
                        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-g", "30",
                        "-c:a", "pcm_s16le", dst], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        print(r.stderr[-2000:]); sys.exit(1)
    inter.append(dst)
ent = []
for d in inter:
    ent += ["-i", d]
fc = "".join(f"[{i}:v][{i}:a]" for i in range(len(inter))) + f"concat=n={len(inter)}:v=1:a=1[vc][ac];[ac]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]"
tmp = os.path.join(out_dir, "base.mp4")
r = subprocess.run([FF, "-y", "-v", "error", *ent, "-filter_complex", fc, "-map", "[vc]", "-map", "[ao]", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "17", "-g", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", tmp], capture_output=True, text=True, encoding="utf-8", errors="replace")
if r.returncode:
    print(r.stderr[-2000:]); sys.exit(1)
for d in inter:
    os.remove(d)
pr = subprocess.run([FP, "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "csv=p=0", tmp],
                    capture_output=True, text=True, encoding="utf-8", errors="replace").stdout.split()
print("base.mp4 ok", pr, f"esperado {dur:.3f}s", f"{len(grupos)} grupo(s)")
gera_cam()
