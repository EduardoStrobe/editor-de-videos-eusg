#!/bin/bash
# Renderiza uma leva de cortes, um por vez, e confere cada um (duração/volume na folha de comparação, se houver o corte
# antigo do editor para comparar).
# Uso (Git Bash), de dentro da pasta do projeto (a que tem motion/, planos/, ferramentas/):
#   bash ferramentas/lote.sh "entregas/<mes>/leva 1" out-b1 out-b2 out-b3
# Variáveis opcionais:
#   PY=caminho/do/python   (padrão: python)
#   REMONTAR=1             remonta a base (python scripts/montar_base.py) antes de renderizar
#   REF=pasta              pasta com o corte antigo do editor salvo como <id>.mp4, para a folha de comparação
RAIZ="$(pwd)"
PY="${PY:-python}"
ENT="$RAIZ/$1"; shift
mkdir -p "$ENT" "$ENT/comparativo"
cd "$RAIZ/motion" || { echo "rode de dentro da pasta do projeto (falta motion/)"; exit 1; }
for c in "$@"; do
  if [ "$REMONTAR" = "1" ]; then
    echo "[base] $c $(date +%H:%M:%S)"
    "$PY" -I scripts/montar_base.py "../planos/$c.json" 2>&1 | grep -aE "^out-|base.mp4|cam.mp4|mera:|Traceback|Error"
  fi
  saida="$ENT/$c.mp4"
  echo "[render] $c $(date +%H:%M:%S)"
  node scripts/render.mjs "$c" "$saida" 2>&1 | grep -vE "^\s*$|Rendered [0-9]+/|Encoded [0-9]+/" | tail -2
  if [ ! -f "$saida" ]; then echo "FALHOU render $c"; continue; fi
  if [ -n "$REF" ] && [ -f "$REF/$c.mp4" ]; then
    "$PY" -I ../ferramentas/comparar.py "$REF/$c.mp4" "$saida" "$ENT/comparativo/$c.jpg" "$c — editor (cima) × agente (baixo)" 2>&1 | tail -1
  fi
done
echo "[fim] $(date +%H:%M:%S)"
