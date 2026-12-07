#!/bin/bash
# Renderiza uma leva de cortes, um por vez, e confere cada um (duração/volume na folha de comparação, se houver um corte
# antigo do mesmo trecho para comparar).
# Uso (Git Bash), de dentro da pasta do projeto (a que tem motion/, planos/, ferramentas/):
#   bash ferramentas/lote.sh "entregas/<mes>/leva 1" out-b1 out-b2 out-b3
# Variáveis opcionais:
#   PY=caminho/do/python   (padrão: python)
#   REMONTAR=1             remonta a base (python -P scripts/montar_base.py) antes de renderizar; se falhar, pula o corte
#   REF=pasta              pasta com o corte antigo do mesmo trecho salvo como <id>.mp4, para a folha de comparação
set -o pipefail
if [ $# -lt 2 ]; then
  echo "uso: bash ferramentas/lote.sh \"entregas/<mes>/leva 1\" <id> [<id> ...]"
  exit 2
fi
RAIZ="$(pwd)"
PY="${PY:-python}"
# caminho relativo vale a partir da pasta do projeto (o lote roda de dentro de motion/)
abs() { case "$1" in /*|[A-Za-z]:*) printf '%s' "$1" ;; *) printf '%s' "$RAIZ/$1" ;; esac; }
ENT="$(abs "$1")"; shift
[ -n "$REF" ] && REF="$(abs "$REF")"
cd "$RAIZ/motion" || { echo "rode de dentro da pasta do projeto (falta motion/)"; exit 1; }
mkdir -p "$ENT" "$ENT/comparativo"
for c in "$@"; do
  if [ "$REMONTAR" = "1" ]; then
    echo "[base] $c $(date +%H:%M:%S)"
    log="$("$PY" -P scripts/montar_base.py "../planos/$c.json" 2>&1)"; st=$?
    # resumo do montar_base: "<id>: N pedaços, ...", base.mp4, cam.mp4 e câmera
    printf '%s\n' "$log" | { grep -aE ": [0-9]+ peda|base\.mp4|cam\.mp4|mera:" || true; }
    if [ $st -ne 0 ]; then
      printf '%s\n' "$log" | tail -8
      echo "FALHOU base $c"
      continue
    fi
  fi
  saida="$ENT/$c.mp4"
  echo "[render] $c $(date +%H:%M:%S)"
  if ! node scripts/render.mjs "$c" "$saida" 2>&1 | { grep -vE "^\s*$|Rendered [0-9]+/|Encoded [0-9]+/" || true; } | tail -2; then
    echo "FALHOU render $c"
    continue
  fi
  if [ ! -f "$saida" ]; then echo "FALHOU render $c"; continue; fi
  if [ -n "$REF" ] && [ -f "$REF/$c.mp4" ]; then
    "$PY" -P ../ferramentas/comparar.py "$REF/$c.mp4" "$saida" "$ENT/comparativo/$c.jpg" "$c — anterior (cima) × novo (baixo)" 2>&1 | tail -1
  fi
done
echo "[fim] $(date +%H:%M:%S)"
