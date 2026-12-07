# editor-de-videos

Skills do [Claude Code](https://claude.com/claude-code) para edição de vídeo.

## corte-eusg — cortes verticais da Escola de Ultrassom

Transforma os vídeos longos do YouTube da Escola de Ultrassom (Dr. Augusto Teixeira) em cortes verticais 1080×1920 para Reels e Shorts. Ela segue o briefing mensal do time:

- legenda amarela com contorno preto, palavra a palavra;
- cortes de respiro (pausas acima de 0,3 s saem);
- headline fixa no topo;
- zoom leve nos momentos de impacto;
- "Siga para ver mais" piscando nos últimos 30 s;
- áudio em −14 LUFS.

O que ela faz sozinha:

- transcreve com tempo por palavra (faster-whisper) e corrige os termos técnicos com um dicionário;
- monta a base tirando respiros, erros e repetições;
- recorta o exame do slide automaticamente e aproxima a imagem de que o professor está falando;
- escolhe o tamanho da câmera pela qualidade do vídeo: grande (tela dividida) quando a webcam do bruto tem resolução, pequena quando não tem;
- renderiza em Remotion.

### Instalar

1. Baixe o repositório (botão **Code → Download ZIP**, ou `git clone`).
2. Copie a pasta `corte-eusg` para `C:\Users\<você>\.claude\skills\corte-eusg` (no Mac/Linux: `~/.claude/skills/corte-eusg`).
3. Abra o Claude Code e peça "cortes da escola de ultrassom" ou use `/corte-eusg`. Na primeira vez ele monta o projeto: copia o motor, as fontes e roda o `npm install`, seguindo o `SKILL.md`.

### Precisa ter na máquina

- **Node.js 20+**
- **ffmpeg**: em `C:\ffmpeg\bin`, na variável `FFMPEG_DIR` ou no PATH
- **Python 3.12** com `numpy` e `faster-whisper`: `pip install numpy faster-whisper`. O modelo `small` baixa na primeira transcrição.
- **Fontes**: Segoe UI Bold, Segoe UI Semibold e Arial Black. Elas são da Microsoft e por isso **não vêm no repositório**; o `SKILL.md` diz quais arquivos copiar de `C:\Windows\Fonts`. Fora do Windows, troque as fontes em `assets/motor/src/estilo.ts`.

### O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `corte-eusg/SKILL.md` | instruções da skill: regras do briefing, layout, fluxo de produção, conferência |
| `corte-eusg/assets/motor` | projeto Remotion (composição, legenda, enquadramento) e o montador `scripts/montar_base.py` |
| `corte-eusg/assets/ferramentas` | transcrição, comparação com o corte antigo, medição de referências, lote de render |
| `corte-eusg/referencias` | padrão visual e editorial (análise de 50 cortes anteriores), dicionários de correção, planos de exemplo de um mês |

### Observações

- **Remotion** é gratuito para pessoas físicas e empresas de até 3 pessoas. Acima disso, precisa de licença da empresa: veja [remotion.dev/license](https://remotion.dev/license).
- Os brutos e os vídeos gerados não entram no repositório (`.gitignore`).
- Conteúdo médico: a conferência da skill é por quadros e medidas. Vale uma revisão humana do texto da legenda antes de postar.
